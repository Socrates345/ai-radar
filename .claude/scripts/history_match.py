#!/usr/bin/env python3
"""Check which tools mentioned in past videos ended up in ai-radar (for /videos learn).

Usage (from the repo root):
  .claude/venv/bin/python -I .claude/scripts/history_match.py videos ID [ID ...]
      Uses the cached digests (radar-data/videos-cache/<id>.md) and checks every
      description-link mention of each video. Videos without description links
      come back with their chapter titles instead.
  .claude/venv/bin/python -I .claude/scripts/history_match.py names "Tool A" "Tool B|https://link" ...
      Checks arbitrary mentions (e.g. names Claude pulled from a transcript).

Status per mention:
  kept        an entry with the same name or link is in Categories/*.md (file given)
  staged      it appears in "new inputs.md" (not merged yet)
  family-kept only another version/variant of it is listed (e.g. Kimi K3 for Kimi K3.1)
  not-kept    nowhere in the list

Prints JSON. Stdlib only.
"""

import difflib
import json
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "radar-data" / "videos-cache"
ENTRY = re.compile(r"^####\s*\[([^\]]+)\]\(([^)\s]+)\)", re.M)


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def family(s):
    """Name up to the major version: "Kimi K3.1 Pro" and "Kimi K3" both give "kimik3",
    "MiMo V2.6" and "MiMo V2 Flash" give "mimov2", "Gemini 3.7" ("gemini3") != "Gemini 2.0"."""
    out = ""
    for tok in re.split(r"[\s\-_/]+", s.lower()):
        m = re.match(r"^([a-z]*)(\d+)", tok)
        if m:
            return out + m.group(1) + m.group(2)
        out += re.sub(r"[^a-z0-9]", "", tok)
    return ""  # no version number: no family match


def url_key(url):
    u = urllib.parse.urlparse(url.strip())
    host = (u.hostname or "").lower().removeprefix("www.")
    path = u.path.rstrip("/").lower()
    # Keep the query: blogs like qwen.ai/blog?id=... share one path.
    q = [(k, v) for k, v in urllib.parse.parse_qsl(u.query) if not re.match(r"^(utm_.*|ref|si)$", k)]
    return host + path + ("?" + urllib.parse.urlencode(q) if q else "")


GENERIC_SEGMENTS = {"", "en", "blog", "blogs", "news", "index", "pdf", "abs", "html", "research", "posts",
                    "p", "article", "articles", "special", "models", "model", "docs", "index.html", "tree", "main"}


def name_from_url(url):
    """Best-guess tool name for an unlabeled link (old AI Search descriptions list bare URLs)."""
    u = urllib.parse.urlparse(url)
    host = (u.hostname or "").lower().removeprefix("www.")
    segs = [s for s in u.path.split("/") if s]
    if host in ("github.com", "huggingface.co", "gitlab.com") and len(segs) >= 2:
        return segs[1]
    for s in reversed(segs):
        s = re.sub(r"\.(html?|pdf)$", "", s)
        if s.lower() not in GENERIC_SEGMENTS and not re.fullmatch(r"[\d.v]+", s):
            return s
    labels = host.split(".")
    return labels[0] if host.endswith(("github.io", "gitlab.io")) or len(labels) > 2 else labels[0]


def load_list():
    entries = []
    for f in sorted((ROOT / "Categories").glob("*.md")):
        for name, url in ENTRY.findall(f.read_text(encoding="utf-8")):
            entries.append({"name": name, "url": url, "file": f"Categories/{f.name}"})
    staged_path = ROOT / "new inputs.md"
    staged = staged_path.read_text(encoding="utf-8") if staged_path.exists() else ""
    return entries, staged


def match(name, url, entries, staged):
    n, uk = norm(name), url_key(url) if url else ""
    for e in entries:
        ek = url_key(e["url"])
        same_url = uk and len(uk) > 8 and (uk == ek or (len(uk.split("/")) > 1 and ek.startswith(uk + "/")))
        same_name = n and (n == norm(e["name"]) or difflib.SequenceMatcher(None, n, norm(e["name"])).ratio() >= 0.85)
        if same_url or same_name:
            return {"status": "kept", "file": e["file"], "entry": e["name"]}
    staged_n = norm(staged)
    if (n and len(n) >= 4 and n in staged_n) or (uk and uk in staged.lower()):
        return {"status": "staged", "file": "new inputs.md"}
    fam = family(name)
    if len(fam) >= 4:
        for e in entries:
            if family(e["name"]) == fam:
                return {"status": "family-kept", "file": e["file"], "entry": e["name"]}
    return {"status": "not-kept"}


def digest_mentions(vid):
    path = CACHE / f"{vid}.md"
    if not path.exists():
        return None, []
    text = path.read_text(encoding="utf-8")
    head = dict(re.findall(r"^- (channel|published|url|transcript): (.*)$", text, re.M))
    head["title"] = text.splitlines()[0].lstrip("# ").strip()
    m = re.search(r"^## Description links\n(.*?)(?=^## )", text, re.M | re.S)
    mentions = []
    for line in (m.group(1) if m else "").splitlines():
        mm = re.match(r"^- (.*?) — (https?://\S+)$", line)
        if mm:
            label, url = mm.group(1), mm.group(2)
            mentions.append((name_from_url(url) if label == "(no label)" else label, url, label == "(no label)"))
    c = re.search(r"^## Chapters\n(.*?)(?=^## )", text, re.M | re.S)
    head["chapters"] = [l[2:] for l in (c.group(1) if c else "").splitlines() if l.startswith("- ") and l != "- (none)"]
    return head, mentions


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("videos", "names"):
        print(__doc__)
        return 2
    entries, staged = load_list()
    out = []
    if sys.argv[1] == "videos":
        for vid in sys.argv[2:]:
            head, mentions = digest_mentions(vid)
            if head is None:
                out.append({"id": vid, "error": "no cached digest; run yt_fetch.py first"})
                continue
            chapters = head.pop("chapters")
            row = {
                "id": vid, **head,
                "description_mentions": len(mentions),
                "mentions": [{"name": n, "url": u, **({"name_from_url": True} if guessed else {}),
                              **match(n, u, entries, staged)} for n, u, guessed in mentions],
            }
            if not mentions or any(g for _, _, g in mentions):
                # No links, or bare links with guessed names (old AI Search): hand back the
                # chapters so real names can be read from them and re-checked with "names".
                row["chapters"] = chapters
            out.append(row)
    else:
        for arg in sys.argv[2:]:
            name, _, url = arg.partition("|")
            out.append({"name": name, "url": url or None, **match(name, url, entries, staged)})
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
