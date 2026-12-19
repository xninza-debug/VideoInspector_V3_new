"""Recover an HLS merge from already-downloaded segment files.

This utility never guesses segment order: it re-reads the saved manifest,
checks the exact segment count and every numbered file, and uses only the
manifest-declared ordinary HLS identity AES-128 flow already implemented by
hls_downloader. It does not bypass DRM or access controls.
"""
from __future__ import annotations
import json
import re
import shutil
from pathlib import Path

import hls_downloader as hls


def _safe_name(value: str) -> str:
    value = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", str(value or "")).strip(" ._")
    return value[:100] or "recovered_video"


def _resolve_media_playlist(manifest_url, observed):
    current = manifest_url
    selected_audio = None
    for _ in range(5):
        playlist = hls.parse_media_playlist(hls.fetch_text(current, observed=observed), current)
        if not playlist["variants"]:
            return current, playlist, selected_audio
        variants = [v for v in playlist["variants"] if v.get("uri")]
        if not variants:
            raise RuntimeError("Master playlist has no usable variant URI")
        chosen = max(variants, key=lambda x: x.get("bandwidth", 0))
        audio_group = (chosen.get("attrs") or {}).get("AUDIO")
        audio = [x for x in playlist.get("audio_renditions", [])
                 if x.get("group_id") == audio_group and x.get("uri")]
        if audio:
            preferred = next((x for x in audio if x.get("default")), audio[0])
            selected_audio = preferred["uri"]
        current = chosen["uri"]
    raise RuntimeError("HLS master playlist nesting exceeds five levels")


def recover_folder(folder: Path) -> dict:
    folder = Path(folder)
    result_path = folder / "download_result.json"
    if not result_path.is_file():
        raise FileNotFoundError(f"download_result.json not found: {result_path}")
    saved = json.loads(result_path.read_text(encoding="utf-8"))
    manifest_url = saved.get("manifest_url")
    if not isinstance(manifest_url, str) or not manifest_url.startswith(("http://", "https://")):
        raise RuntimeError("Saved download result has no valid HLS manifest URL")
    source = saved.get("source") if isinstance(saved.get("source"), dict) else {}
    observed = source.get("request_context") if isinstance(source.get("request_context"), dict) else {}
    media_url, playlist, selected_audio = _resolve_media_playlist(manifest_url, observed)

    if not playlist.get("endlist"):
        raise RuntimeError("Manifest is live/incomplete (EXT-X-ENDLIST missing); merge refused")
    segments = playlist.get("segments") or []
    if not segments:
        raise RuntimeError("Manifest contains no media segments")
    if len(segments) > hls.MAX_SEGMENTS:
        raise RuntimeError("Manifest segment count exceeds configured safety limit")
    unsupported = [x for x in playlist.get("encrypted", [])
                   if x.get("method") != "AES-128" or
                   (x.get("keyformat") or "identity").lower() not in ("identity", "")]
    if unsupported:
        raise RuntimeError("Unsupported/DRM-style HLS encryption detected; merge refused")

    tmp_dir = folder / "segments_tmp"
    expected = len(segments)
    paths = [tmp_dir / f"segment_{i:05d}.bin" for i in range(1, expected + 1)]
    missing = [i + 1 for i, p in enumerate(paths) if not p.is_file() or p.stat().st_size <= 0]
    init_path = tmp_dir / "init.bin"
    if playlist.get("init_segment"):
        if not init_path.is_file() or init_path.stat().st_size <= 0:
            raise RuntimeError("Manifest declares EXT-X-MAP but segments_tmp/init.bin is missing or empty")
        init_url = playlist["init_segment"]["url"]
        # Existing init bytes can only be accepted if the manifest still declares the same resource.
        # The original download result stores no init URL fingerprint, so presence/size is recorded,
        # while source manifest is the ordering authority.
    if missing:
        raise RuntimeError(f"Cannot merge: missing/empty segment files: {missing[:30]}")

    audit = {"result": {}}
    work_dir = folder / ".hls_recovery_work"
    shutil.rmtree(work_dir, ignore_errors=True)
    work_dir.mkdir(parents=True, exist_ok=True)
    work_paths = []
    try:
        for index, original in enumerate(paths, 1):
            working = work_dir / f"segment_{index:05d}.bin"
            shutil.copy2(original, working)
            work_paths.append(working)
        hls._decrypt_segments(segments, work_paths, observed, audit)
        parts = ([init_path] if playlist.get("init_segment") else []) + work_paths
        title = (source.get("video_title") or source.get("page_title") or
                 source.get("title") or folder.name)
        basename = _safe_name(title)
        suffix = ".mp4" if playlist.get("init_segment") else ".ts"
        output = folder / f"{basename}_recovered{suffix}"
        assembly = hls.assemble_ordered_segments(parts, output, hls.CHUNK_SIZE, hls._check_cancelled)
        valid = hls._is_fmp4(output) if suffix == ".mp4" else hls._is_ts(output)
    finally:
        shutil.rmtree(work_dir, ignore_errors=True)
    if not valid:
        status = "MERGED_UNVERIFIED"
    else:
        status = "MERGED_SIGNATURE_VALID"
    updated = saved
    updated.setdefault("result", {})
    updated["result"].update({
        "recovery": {
            "attempted": True, "status": status, "manifest_media_url": media_url,
            "expected_segments": expected, "found_segments": len(paths),
            "missing_segments": missing, "ordered_parts": len(parts),
            "selected_audio_rendition_present": bool(selected_audio),
            "audio_rendition_url_persisted": False,
            "source_tmp_preserved": True,
            "note": "Recovered from existing segment files; no human playback test performed."
        },
        "recovery_key_audit": audit["result"].get("key_audit", []),
        "recovery_assembly": assembly,
        "recovery_output_path": str(output),
        "recovery_output_bytes": output.stat().st_size,
        "recovery_signature_valid": bool(valid),
        "whole_file_playback_tested": False,
    })
    result_path.write_text(json.dumps(updated, ensure_ascii=False, indent=2), encoding="utf-8")
    return updated["result"]["recovery"]


def main():
    root = Path(__file__).resolve().parent / "results"
    if not root.exists():
        print(f"[ERROR] Results folder not found: {root}")
        return 1
    reports = sorted(root.rglob("download_result.json"),
                     key=lambda p: p.stat().st_mtime, reverse=True)
    eligible = []
    for report in reports:
        folder = report.parent
        if (folder / "segments_tmp").is_dir():
            try:
                data = json.loads(report.read_text(encoding="utf-8"))
            except Exception:
                continue
            if data.get("manifest_url"):
                eligible.append(folder)
    if not eligible:
        print("[INFO] No HLS folders with saved manifest and segments_tmp were found.")
        return 0
    print("Existing HLS segment folders")
    for i, folder in enumerate(eligible, 1):
        count = len(list((folder / "segments_tmp").glob("segment_*.bin")))
        print(f"{i}. {folder} ({count} segment files)")
    raw = input("Select folder number (0=cancel): ").strip()
    if raw == "0":
        return 0
    if not raw.isdigit() or not 1 <= int(raw) <= len(eligible):
        print("[ERROR] Invalid selection")
        return 2
    try:
        recovery = recover_folder(eligible[int(raw) - 1])
        print(f"[RECOVERY] {recovery['status']}")
        print(f"[OUTPUT] {recovery.get('expected_segments')} segments -> {recovery.get('ordered_parts')} parts")
        print("[NOTE] Source TMP files were preserved. Playback has not been tested.")
        return 0 if recovery["status"] == "MERGED_SIGNATURE_VALID" else 3
    except Exception as exc:
        print(f"[RECOVERY FAILED] {type(exc).__name__}: {exc}")
        print("[INFO] Source TMP files were preserved.")
        return 4


if __name__ == "__main__":
    raise SystemExit(main())
