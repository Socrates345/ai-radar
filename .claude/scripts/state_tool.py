#!/usr/bin/env python3
"""Small reads and safe writes of radar-data/videos-state.json for /videos,
so Claude never has to load the whole file.

Usage (from the repo root):
  .claude/venv/bin/python -I .claude/scripts/state_tool.py brief
      Prints pending proposals, rejected names and the auto-pull config.
  .claude/venv/bin/python -I .claude/scripts/state_tool.py new ID [ID ...]
      Prints which of these video IDs are not processed yet.
  .claude/venv/bin/python -I .claude/scripts/state_tool.py apply
      Merges radar-data/videos-update.json into the state, then deletes that file:
      {
        "processed": {"<videoId>": {"title": "", "channel": "", "published": "", "ranAt": "",
                                    "proposed": [], "skipped": []}},
        "statuses": [{"video": "<videoId>", "name": "", "status": "merged|rejected"}],
        "lastPublished": {"AI Search": "YYYY-MM-DD"}
      }
      All keys are optional. Nothing is written if any part is invalid.

Stdlib only.
"""

import json
import os
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "radar-data"
STATE = DATA / "videos-state.json"
UPDATE = DATA / "videos-update.json"
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
VIDEO_ID = re.compile(r"[A-Za-z0-9_-]{11}")
STATUSES = {"pending", "merged", "rejected"}


def empty_state():
    return {
        "processed": {},
        "rejected": [],
        "learn": {"through": None, "videos": []},
        "autoPull": {
            "enabled": False,
            "channels": {"AI Search": "UCIgnGlGkVRhd4qNFcEwLL4A", "Matt Wolfe": "UChpleBmo18P08aKCIgti38g"},
            "lastPublished": {},
        },
    }


def load_state():
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else empty_state()


def brief(state):
    pending = [
        {"video": vid, "name": p["name"], "url": p.get("url", ""), "category": p.get("category", "")}
        for vid, v in state["processed"].items()
        for p in v.get("proposed", []) if p.get("status") == "pending"
    ]
    print("pending:")
    for p in pending:
        print(json.dumps(p, ensure_ascii=False))
    print("rejected:", json.dumps(state.get("rejected", []), ensure_ascii=False))
    print("autoPull:", json.dumps(state.get("autoPull", {}), ensure_ascii=False))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def merge(state, update):
    unknown = set(update) - {"processed", "statuses", "lastPublished"}
    check(not unknown, f"unknown keys: {sorted(unknown)}")

    for s in update.get("statuses", []):
        check(s.get("status") in STATUSES, f"bad status: {s}")
        hits = [p for p in state["processed"].get(s.get("video"), {}).get("proposed", [])
                if p["name"] == s.get("name")]
        check(hits, f"no such proposal: {s}")
        for p in hits:
            p["status"] = s["status"]
        if s["status"] == "rejected" and s["name"] not in state["rejected"]:
            state["rejected"].append(s["name"])

    for vid, v in update.get("processed", {}).items():
        check(VIDEO_ID.fullmatch(vid), f"bad video ID: {vid}")
        for key in ("title", "channel", "published", "ranAt"):
            check(isinstance(v.get(key), str) and v[key], f"{vid}: missing {key}")
        for key in ("published", "ranAt"):
            check(DATE.fullmatch(v[key]), f"{vid}: {key} must be YYYY-MM-DD")
        check(isinstance(v.get("proposed"), list) and isinstance(v.get("skipped"), list),
              f"{vid}: proposed and skipped must be lists")
        for p in v["proposed"]:
            check(p.get("name") and p.get("url") and p.get("category"), f"{vid}: incomplete proposal {p}")
            p.setdefault("status", "pending")
            check(p["status"] in STATUSES, f"{vid}: bad status {p}")
        state["processed"][vid] = v

    last = state["autoPull"].setdefault("lastPublished", {})
    for channel, date in update.get("lastPublished", {}).items():
        check(channel in state["autoPull"]["channels"], f"unknown channel: {channel}")
        check(isinstance(date, str) and DATE.fullmatch(date), f"{channel}: date must be YYYY-MM-DD")
        last[channel] = max(date, last.get(channel, ""))  # never moves backwards


def main():
    args = sys.argv[1:]
    cmd = args[0] if args else ""
    if cmd == "brief" and len(args) == 1:
        brief(load_state())
    elif cmd == "new" and len(args) > 1:
        done = load_state()["processed"]
        print(" ".join(v for v in dict.fromkeys(args[1:]) if v not in done) or "(none)")
    elif cmd == "apply" and len(args) == 1:
        try:
            state = load_state()
            update = json.loads(UPDATE.read_text(encoding="utf-8"))
            merge(state, update)
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
            print(f"error, state not changed: {type(e).__name__}: {e}", file=sys.stderr)
            return 1
        tmp = STATE.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        os.replace(tmp, STATE)
        UPDATE.unlink()
        print(f"state updated: {len(update.get('processed', {}))} videos, {len(update.get('statuses', []))} statuses")
    else:
        print(__doc__, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
