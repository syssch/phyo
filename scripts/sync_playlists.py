#!/usr/bin/env python3
"""Fetch metadata from the YouTube playlists listed in playlists.json and write
data/courses.json and data/courses.js.

Usage:
    python3 scripts/sync_playlists.py
"""
import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "playlists.json"
DATA_DIR = ROOT / "data"


def find_all(obj, key):
    if isinstance(obj, dict):
        if key in obj:
            yield obj[key]
        for v in obj.values():
            yield from find_all(v, key)
    elif isinstance(obj, list):
        for item in obj:
            yield from find_all(item, key)


def duration_to_seconds(text):
    if not text:
        return 0
    parts = [int(p) for p in text.split(":") if p.isdigit()]
    if len(parts) == 2:
        return parts[0] * 60 + parts[1]
    if len(parts) == 3:
        return parts[0] * 3600 + parts[1] * 60 + parts[2]
    return 0


def parse_episode_title(raw_title, module_code):
    """Split 'MA1 ep01 What is a radian' into (episode_num, clean_title)."""
    pattern = rf"^(?:{re.escape(module_code)}\s+)?ep\.?\s*0*(\d+)\s*[-:·]?\s*(.+)$"
    m = re.match(pattern, raw_title.strip(), re.IGNORECASE)
    if m:
        return int(m.group(1)), m.group(2).strip()
    return None, raw_title.strip()


def parse_module_title(raw_title, module_code):
    """Strip leading module code like 'PA2 Statics I' -> 'Statics I'."""
    m = re.match(rf"^{re.escape(module_code)}\s+(.+)$", raw_title.strip(), re.IGNORECASE)
    return m.group(1).strip() if m else raw_title.strip()


def fetch_playlist(entry):
    pid = entry["id"]
    code = entry["code"]
    url = f"https://www.youtube.com/playlist?list={pid}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                          "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html)
    if not m:
        raise RuntimeError(f"Could not find ytInitialData for playlist {pid}")
    data = json.loads(m.group(1))
    meta = data.get("metadata", {}).get("playlistMetadataRenderer", {})
    raw_pl_title = meta.get("title", code)

    videos = []
    seen = set()
    # Support both modern lockupViewModel and legacy playlistVideoRenderer
    for lv in find_all(data, "lockupViewModel"):
        vid = lv.get("contentId")
        if not vid or vid in seen or len(vid) != 11:
            continue
        seen.add(vid)
        raw_vtitle = (
            lv.get("metadata", {})
            .get("lockupMetadataViewModel", {})
            .get("title", {})
            .get("content", "")
        )
        dur = ""
        for badge in find_all(lv, "thumbnailBadgeViewModel"):
            t = badge.get("text", "")
            if re.match(r"^\d+:\d+(:\d+)?$", t):
                dur = t
                break
        ep_num, clean_title = parse_episode_title(raw_vtitle, code)
        videos.append({
            "id": vid,
            "ep": ep_num,
            "title": clean_title,
            "rawTitle": raw_vtitle,
            "duration": dur,
            "seconds": duration_to_seconds(dur),
        })

    if not videos:
        for vr in find_all(data, "playlistVideoRenderer"):
            vid = vr.get("videoId")
            if not vid or vid in seen:
                continue
            seen.add(vid)
            raw_vtitle = (
                "".join(r.get("text", "") for r in vr.get("title", {}).get("runs", []))
                or vr.get("title", {}).get("simpleText", "")
            )
            dur = vr.get("lengthText", {}).get("simpleText", "")
            ep_num, clean_title = parse_episode_title(raw_vtitle, code)
            videos.append({
                "id": vid,
                "ep": ep_num,
                "title": clean_title,
                "rawTitle": raw_vtitle,
                "duration": dur,
                "seconds": duration_to_seconds(dur),
            })

    # Sort by episode number when all videos have episode numbers
    if videos and all(v["ep"] is not None for v in videos):
        videos.sort(key=lambda v: v["ep"])
    else:
        for idx, v in enumerate(videos, start=1):
            if v["ep"] is None:
                v["ep"] = idx

    total_seconds = sum(v["seconds"] for v in videos)
    mod_data = {
        "playlistId": pid,
        "playlistUrl": url,
        "code": code,
        "track": entry.get("track", "physics"),
        "title": parse_module_title(raw_pl_title, code),
        "fullTitle": raw_pl_title,
        "summary": entry.get("summary", ""),
        "totalSeconds": total_seconds,
        "videos": videos,
    }
    if entry.get("notes"):
        mod_data["notes"] = entry["notes"]
    return mod_data


def main():
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    modules = []
    for entry in cfg["playlists"]:
        print(f"Fetching {entry['code']} ({entry['id']})...")
        mod = fetch_playlist(entry)
        print(f"  -> {mod['fullTitle']} ({len(mod['videos'])} videos)")
        modules.append(mod)

    payload = {
        "siteTitle": cfg.get("siteTitle", "PhO · Physics Olympiad"),
        "instructor": cfg.get("instructor", ""),
        "school": cfg.get("school", ""),
        "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "notesFolderUrl": cfg.get("notesFolderUrl", ""),
        "modules": modules,
        "extraNotes": cfg.get("extraNotes", []),
    }

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    json_str = json.dumps(payload, indent=2, ensure_ascii=False)
    (DATA_DIR / "courses.json").write_text(json_str + "\n", encoding="utf-8")
    (DATA_DIR / "courses.js").write_text(
        "// Auto-generated by scripts/sync_playlists.py — do not hand-edit.\n"
        f"window.PHYO_DATA = {json_str};\n",
        encoding="utf-8",
    )
    total_vids = sum(len(m["videos"]) for m in modules)
    print(f"Wrote data/courses.json and data/courses.js ({len(modules)} modules, {total_vids} videos).")


if __name__ == "__main__":
    main()
