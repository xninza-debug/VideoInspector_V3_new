"""Shared, ordered, atomic segment assembly for HLS and DASH.

This module only concatenates already-downloaded, manifest-ordered resources.
It does not fetch keys, decrypt protected media, or bypass access controls.
"""
from pathlib import Path


def assemble_ordered_segments(paths, output, chunk_size=1024 * 1024, cancel_check=None):
    paths = [Path(p) for p in paths]
    output = Path(output)
    if not paths:
        raise RuntimeError("No segment files supplied for assembly")
    checks = []
    for index, path in enumerate(paths, 1):
        if not path.is_file():
            raise RuntimeError(f"Segment {index} is missing: {path.name}")
        size = path.stat().st_size
        if size <= 0:
            raise RuntimeError(f"Segment {index} is empty: {path.name}")
        checks.append({"index": index, "name": path.name, "bytes": size})

    output.parent.mkdir(parents=True, exist_ok=True)
    partial = output.with_suffix(output.suffix + ".part")
    total = 0
    try:
        with partial.open("wb") as dst:
            for path in paths:
                with path.open("rb") as src:
                    while True:
                        if callable(cancel_check):
                            cancel_check()
                        block = src.read(chunk_size)
                        if not block:
                            break
                        dst.write(block)
                        total += len(block)
        if total <= 0:
            raise RuntimeError("Assembled output is empty")
        expected = sum(item["bytes"] for item in checks)
        if total != expected:
            raise RuntimeError(f"Assembly byte-count mismatch: {total}/{expected}")
        partial.replace(output)
    except Exception:
        partial.unlink(missing_ok=True)
        raise
    return {"output_path": str(output), "bytes": total,
            "input_count": len(paths), "input_bytes": expected,
            "ordered_inputs": checks, "atomic_replace": True}
