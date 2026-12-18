"""Offline HLS/DASH manifest parsing for downloader-oriented analysis.

Parses only manifest text already captured by the browser observer. It does not
fetch URLs, download media segments, decrypt content, or bypass DRM/access controls.
"""
from urllib.parse import urljoin, urlsplit, urlunsplit
import hashlib
import xml.etree.ElementTree as ET


def _attrs(text):
    """Parse HLS attribute lists, respecting commas inside quoted values."""
    out, token, quoted, parts = {}, "", False, []
    for ch in text or "":
        if ch == '"':
            quoted = not quoted
        if ch == "," and not quoted:
            parts.append(token); token = ""
        else:
            token += ch
    if token:
        parts.append(token)
    for part in parts:
        if "=" in part:
            key, value = part.split("=", 1)
            out[key.strip()] = value.strip().strip('"')
    return out


def _int(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _hls_range(value, previous_end=None):
    if not value:
        return None
    try:
        length_text, sep, offset_text = value.partition("@")
        length = int(length_text)
        offset = int(offset_text) if sep else previous_end
        return {"length": length, "offset": offset,
                "end": offset + length - 1 if offset is not None and length > 0 else None,
                "explicit_offset": bool(sep)}
    except (TypeError, ValueError):
        return {"raw": value, "valid": False}


def parse_hls(text, manifest_url):
    lines = [line.strip() for line in (text or "").replace("\r", "").split("\n") if line.strip()]
    if not lines or lines[0] != "#EXTM3U":
        return {"status": "INVALID", "format": "HLS", "manifest_url": manifest_url,
                "error": "Missing #EXTM3U"}

    result = {
        "status": "PARSED", "format": "HLS", "manifest_url": manifest_url,
        "playlist_type": "MEDIA", "variants": [], "renditions": [], "segments": [],
        "media_sequence": 0, "target_duration_seconds": None, "init_segment": None,
        "keys": [], "endlist": False, "independent_segments": False,
        "playlist_version": None, "playlist_type_tag": None,
        "total_duration_seconds": 0.0, "discontinuity_count": 0,
    }
    pending_variant = None
    pending_duration = None
    pending_title = None
    pending_range = None
    previous_range_end = None
    previous_range_url = None
    last_discontinuity = False

    for line in lines[1:]:
        if line.startswith("#EXT-X-STREAM-INF:"):
            pending_variant = _attrs(line.split(":", 1)[1]); continue
        if line.startswith("#EXT-X-I-FRAME-STREAM-INF:"):
            attrs = _attrs(line.split(":", 1)[1])
            result["variants"].append({"url": urljoin(manifest_url, attrs["URI"]) if attrs.get("URI") else None,
                "iframe_only": True, "bandwidth": _int(attrs.get("BANDWIDTH")),
                "width": _int(attrs.get("RESOLUTION", "").split("x")[0]),
                "height": _int(attrs.get("RESOLUTION", "").split("x")[-1]) if "x" in attrs.get("RESOLUTION", "") else None,
                "codecs": attrs.get("CODECS")})
            result["playlist_type"] = "MASTER"; continue
        if line.startswith("#EXT-X-MEDIA:"):
            attrs = _attrs(line.split(":", 1)[1])
            result["renditions"].append({"type": attrs.get("TYPE"), "group_id": attrs.get("GROUP-ID"),
                "name": attrs.get("NAME"), "language": attrs.get("LANGUAGE"),
                "uri": urljoin(manifest_url, attrs["URI"]) if attrs.get("URI") else None,
                "default": attrs.get("DEFAULT") == "YES", "autoselect": attrs.get("AUTOSELECT") == "YES",
                "channels": attrs.get("CHANNELS"), "characteristics": attrs.get("CHARACTERISTICS")})
            continue
        if line.startswith("#EXT-X-VERSION:"):
            result["playlist_version"] = _int(line.split(":", 1)[1])
        elif line.startswith("#EXT-X-PLAYLIST-TYPE:"):
            result["playlist_type_tag"] = line.split(":", 1)[1]
        elif line.startswith("#EXT-X-MEDIA-SEQUENCE:"):
            result["media_sequence"] = _int(line.split(":", 1)[1]) or 0
        elif line.startswith("#EXT-X-TARGETDURATION:"):
            result["target_duration_seconds"] = _float(line.split(":", 1)[1])
        elif line == "#EXT-X-ENDLIST":
            result["endlist"] = True
        elif line == "#EXT-X-INDEPENDENT-SEGMENTS":
            result["independent_segments"] = True
        elif line == "#EXT-X-DISCONTINUITY":
            result["discontinuity_count"] += 1; last_discontinuity = True
        elif line.startswith("#EXT-X-MAP:"):
            attrs = _attrs(line.split(":", 1)[1])
            result["init_segment"] = {"url": urljoin(manifest_url, attrs["URI"]) if attrs.get("URI") else None,
                "byte_range": _hls_range(attrs.get("BYTERANGE"))}
        elif line.startswith("#EXT-X-KEY:") or line.startswith("#EXT-X-SESSION-KEY:"):
            attrs = _attrs(line.split(":", 1)[1])
            method = (attrs.get("METHOD") or "UNKNOWN").upper()
            key_uri = urljoin(manifest_url, attrs["URI"]) if attrs.get("URI") else None
            parsed_key_uri = urlsplit(key_uri) if key_uri else None
            safe_key_uri = urlunsplit((parsed_key_uri.scheme, parsed_key_uri.netloc, parsed_key_uri.path, "", "")) if parsed_key_uri else None
            key_record = {
                "method": method,
                "key_format": attrs.get("KEYFORMAT", "identity"),
                "key_format_versions": attrs.get("KEYFORMATVERSIONS"),
                "uri": safe_key_uri,
                "uri_fingerprint": hashlib.sha256(key_uri.encode()).hexdigest()[:16] if key_uri else None,
                "uri_query_present": bool(parsed_key_uri and parsed_key_uri.query),
                "uri_present": bool(key_uri),
                "iv": attrs.get("IV"),
                "iv_present": bool(attrs.get("IV")),
                "drm_or_encryption_indicated": method not in (None, "NONE"),
                "tag": line.split(":", 1)[0],
                "scope": "SESSION" if line.startswith("#EXT-X-SESSION-KEY:") else "MEDIA",
            }
            result["keys"].append(key_record)
            if line.startswith("#EXT-X-KEY:"):
                result["_active_key"] = None if method == "NONE" else key_record
        elif line.startswith("#EXTINF:"):
            value = line.split(":", 1)[1]
            duration, _, pending_title = value.partition(",")
            pending_duration = _float(duration)
        elif line.startswith("#EXT-X-BYTERANGE:"):
            pending_range = line.split(":", 1)[1]
        elif line.startswith("#EXT-X-PROGRAM-DATE-TIME:"):
            # Attach the timestamp to the next segment.
            result["_next_program_date_time"] = line.split(":", 1)[1]
        elif line.startswith("#"):
            continue
        else:
            absolute = urljoin(manifest_url, line)
            if pending_variant is not None:
                attrs = pending_variant
                resolution = attrs.get("RESOLUTION", "")
                width, height = (resolution.split("x", 1) + [None])[:2] if "x" in resolution else (None, None)
                result["variants"].append({"url": absolute, "bandwidth": _int(attrs.get("BANDWIDTH")),
                    "average_bandwidth": _int(attrs.get("AVERAGE-BANDWIDTH")), "width": _int(width),
                    "height": _int(height), "codecs": attrs.get("CODECS"),
                    "audio_group": attrs.get("AUDIO"), "video_group": attrs.get("VIDEO"),
                    "subtitle_group": attrs.get("SUBTITLES"), "closed_captions_group": attrs.get("CLOSED-CAPTIONS"),
                    "frame_rate": _float(attrs.get("FRAME-RATE")), "video_range": attrs.get("VIDEO-RANGE")})
                result["playlist_type"] = "MASTER"; pending_variant = None
            else:
                implicit_offset = previous_range_end if previous_range_url == absolute else None
                byte_range = _hls_range(pending_range, implicit_offset)
                if byte_range and byte_range.get("end") is not None:
                    previous_range_end = byte_range["end"] + 1
                    previous_range_url = absolute
                else:
                    previous_range_end = None
                    previous_range_url = None
                active_key = result.get("_active_key")
                seg = {"url": absolute, "duration_seconds": pending_duration, "title": pending_title or None,
                    "byte_range": byte_range, "sequence": result["media_sequence"] + len(result["segments"]),
                    "discontinuity_before": last_discontinuity,
                    "program_date_time": result.pop("_next_program_date_time", None),
                    "key": dict(active_key) if active_key else None}
                result["segments"].append(seg)
                if pending_duration is not None:
                    result["total_duration_seconds"] += pending_duration
                pending_duration = None; pending_title = None; pending_range = None; last_discontinuity = False

    result.pop("_next_program_date_time", None)
    result.pop("_active_key", None)
    result["total_duration_seconds"] = round(result["total_duration_seconds"], 3)
    result["track_summary"] = {
        "video_variants": len(result["variants"]),
        "audio_renditions": sum(x.get("type") == "AUDIO" for x in result["renditions"]),
        "subtitle_renditions": sum(x.get("type") == "SUBTITLES" for x in result["renditions"]),
        "closed_caption_renditions": sum(x.get("type") == "CLOSED-CAPTIONS" for x in result["renditions"]),
    }
    result["downloadability_evidence"] = "MANIFEST_PARSED_NOT_DOWNLOAD_VERIFIED"
    return result


def _local(tag):
    return tag.rsplit("}", 1)[-1]


def _child(parent, name):
    return next((x for x in list(parent) if _local(x.tag) == name), None)


def _text(child):
    return child.text.strip() if child is not None and child.text else None


def _first_present(*values):
    return next((value for value in values if value is not None), None)


def parse_dash(text, manifest_url):
    try:
        root = ET.fromstring(text or "")
    except (ET.ParseError, TypeError) as exc:
        return {"status": "INVALID", "format": "DASH", "manifest_url": manifest_url, "error": str(exc)}

    result = {"status": "PARSED", "format": "DASH", "manifest_url": manifest_url,
        "mpd_type": root.attrib.get("type", "static"), "profiles": root.attrib.get("profiles"),
        "availability_start_time": root.attrib.get("availabilityStartTime"),
        "minimum_update_period": root.attrib.get("minimumUpdatePeriod"),
        "periods": [], "tracks": [], "content_protection_indicated": False,
        "content_protection": []}
    root_base = _text(_child(root, "BaseURL"))
    root_base_url = urljoin(manifest_url, root_base) if root_base else manifest_url
    root_template = _child(root, "SegmentTemplate")
    root_list = _child(root, "SegmentList")
    root_base_seg = _child(root, "SegmentBase")

    periods = [x for x in list(root) if _local(x.tag) == "Period"]
    for pidx, period in enumerate(periods):
        period_data = {"period_index": pidx, "id": period.attrib.get("id"),
            "start": period.attrib.get("start"), "duration": period.attrib.get("duration"), "tracks": []}
        pbase = _child(period, "BaseURL")
        period_base_url = urljoin(root_base_url, _text(pbase)) if _text(pbase) else root_base_url
        ptemplate = _first_present(_child(period, "SegmentTemplate"), root_template)
        plist = _first_present(_child(period, "SegmentList"), root_list)
        pbase_seg = _first_present(_child(period, "SegmentBase"), root_base_seg)
        for aset in (x for x in list(period) if _local(x.tag) == "AdaptationSet"):
            mime = aset.attrib.get("mimeType")
            content = aset.attrib.get("contentType")
            role_tag = next((x for x in list(aset) if _local(x.tag) == "Role"), None)
            role_value = (role_tag.attrib.get("value", "").lower() if role_tag is not None else "")
            role = content or ("video" if (mime or "").startswith("video/") else
                "audio" if (mime or "").startswith("audio/") else
                "subtitle" if role_value in {"subtitle", "captions", "caption"} or (mime or "").startswith(("text/", "application/ttml")) else "unknown")
            lang = aset.attrib.get("lang")
            abase = _child(aset, "BaseURL")
            adaptation_base_url = urljoin(period_base_url, _text(abase)) if _text(abase) else period_base_url
            atemplate = _first_present(_child(aset, "SegmentTemplate"), ptemplate)
            alist = _first_present(_child(aset, "SegmentList"), plist)
            abase_seg = _first_present(_child(aset, "SegmentBase"), pbase_seg)
            reps = [x for x in list(aset) if _local(x.tag) == "Representation"]
            for rep in reps:
                rbase = _child(rep, "BaseURL")
                representation_base_url = urljoin(adaptation_base_url, _text(rbase)) if _text(rbase) else adaptation_base_url
                rtemplate = _first_present(_child(rep, "SegmentTemplate"), atemplate)
                rlist = _first_present(_child(rep, "SegmentList"), alist)
                rbase_seg = _first_present(_child(rep, "SegmentBase"), abase_seg)
                template = dict(rtemplate.attrib) if rtemplate is not None else None
                if template:
                    timeline = _child(rtemplate, "SegmentTimeline")
                    template["timeline"] = ([dict(s.attrib) for s in list(timeline) if _local(s.tag) == "S"] if timeline is not None else None)
                segment_list = None
                if rlist is not None:
                    segment_list = {"attributes": dict(rlist.attrib), "segments": [], "initialization": None}
                    for child in list(rlist):
                        if _local(child.tag) == "SegmentURL":
                            segment_list["segments"].append({"media": child.attrib.get("media"), "media_range": child.attrib.get("mediaRange"), "index": child.attrib.get("index"), "index_range": child.attrib.get("indexRange")})
                        elif _local(child.tag) == "Initialization":
                            segment_list["initialization"] = dict(child.attrib)
                track = {"period_index": pidx, "adaptation_set_id": aset.attrib.get("id"),
                    "role": role, "language": lang, "id": rep.attrib.get("id"),
                    "mime_type": rep.attrib.get("mimeType", mime),
                    "codecs": rep.attrib.get("codecs", aset.attrib.get("codecs")),
                    "bandwidth": _int(rep.attrib.get("bandwidth")),
                    "width": _int(rep.attrib.get("width", aset.attrib.get("width"))),
                    "height": _int(rep.attrib.get("height", aset.attrib.get("height"))),
                    "frame_rate": rep.attrib.get("frameRate", aset.attrib.get("frameRate")),
                    "base_url": representation_base_url, "segment_template": template,
                    "segment_list": segment_list,
                    "segment_base": dict(rbase_seg.attrib) if rbase_seg is not None else None}
                period_data["tracks"].append(track); result["tracks"].append(track)
            # Some manifests omit Representation children; retain AdaptationSet-level evidence.
            if not reps:
                period_data["tracks"].append({"period_index": pidx, "adaptation_set_id": aset.attrib.get("id"),
                    "role": role, "language": lang, "representation_missing": True,
                    "mime_type": mime, "base_url": adaptation_base_url,
                    "segment_template": dict(atemplate.attrib) if atemplate is not None else None})
        period_data["tracks_count"] = len(period_data["tracks"])
        result["periods"].append(period_data)

    for node in root.iter():
        if _local(node.tag) == "ContentProtection":
            result["content_protection"].append({"scheme_id_uri": node.attrib.get("schemeIdUri"),
                "value": node.attrib.get("value"), "default_kid": node.attrib.get("default_KID")})
    result["content_protection_indicated"] = bool(result["content_protection"])
    result["track_summary"] = {role: sum(1 for track in result["tracks"] if track.get("role") == role)
        for role in ("video", "audio", "subtitle", "unknown")}
    result["downloadability_evidence"] = "MANIFEST_PARSED_NOT_DOWNLOAD_VERIFIED"
    return result


def parse_manifest(text, url, content_type=None):
    lower = (url or "").lower().split("?", 1)[0]
    mime = (content_type or "").lower()
    if lower.endswith(".mpd") or "dash+xml" in mime:
        return parse_dash(text, url)
    return parse_hls(text, url)
