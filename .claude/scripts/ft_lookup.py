#!/usr/bin/env python3
"""Look up tool names on futuretools.io (Matt Wolfe's tool database) for /videos.

Usage (from the repo root):
  .claude/venv/bin/python -I .claude/scripts/ft_lookup.py "Tool A" "Tool B" ...
  .claude/venv/bin/python -I .claude/scripts/ft_lookup.py --refresh "Tool A"

Prints a JSON list, one object per name:
  found=true  -> name, futuretools_url, official_url, description, category,
                 pricing, matts_pick, in_database_since
  found=false -> no confident match (never guesses a near-miss)

"matts_pick" means Matt marked the tool as one he tested himself.
"in_database_since" is when FutureTools listed it, NOT the tool's release date.
Results are cached in radar-data/videos-cache/ft.json for 30 days. Stdlib only.
"""

import argparse
import datetime as dt
import difflib
import html
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

CACHE = Path(__file__).resolve().parents[2] / "radar-data" / "videos-cache" / "ft.json"
BASE = "https://www.futuretools.io"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
TTL_DAYS = 30
TRACKING_PARAMS = re.compile(r"^(utm_.*|ref|ref_src|via|fbclid|gclid)$", re.I)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def slug_name(slug):
    # FutureTools appends a random suffix to some slugs: "afkai-2f1eab43", "vidirelay-59uk8x".
    m = re.match(r"^(.*?)-([a-z0-9]{6,8})$", slug)
    if m and re.search(r"\d", m.group(2)):
        return m.group(1)
    return slug


def score(query, candidate):
    q, c = norm(query), norm(candidate)
    if not q or not c:
        return 0.0
    if q == c:
        return 1.0
    if (c.startswith(q) or q.startswith(c)) and min(len(q), len(c)) / max(len(q), len(c)) >= 0.6:
        return 0.9
    return difflib.SequenceMatcher(None, q, c).ratio()


def clean_url(url):
    u = urllib.parse.urlparse(url)
    q = [(k, v) for k, v in urllib.parse.parse_qsl(u.query, keep_blank_values=True)
         if not TRACKING_PARAMS.match(k)]
    return urllib.parse.urlunparse(u._replace(query=urllib.parse.urlencode(q)))


def page_text(h):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", h, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"\s+", " ", t)


def parse_tool_page(slug, h):
    app = {}
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', h, re.S):
        try:
            d = json.loads(m.group(1))
        except json.JSONDecodeError:
            continue
        if isinstance(d, dict) and d.get("@type") == "SoftwareApplication":
            app = d
            break
    text = page_text(h)
    pricing = re.search(r"\bPricing (\S+(?: \S+)?) Category\b", text)
    since = re.search(r"In the database since ([A-Z][a-z]{2,8} \d{4})", text)
    official = clean_url(app["url"]) if app.get("url") else None
    return {
        "name": app.get("name") or slug,
        "futuretools_url": f"{BASE}/tools/{slug}",
        "official_url": official,
        "affiliate_suspect": bool(official and re.search(r"mattwolfe|futuretools", official, re.I)),
        "description": app.get("description"),
        "category": app.get("applicationCategory"),
        "pricing": pricing.group(1) if pricing else None,
        "matts_pick": "This tool was selected as one of Matt" in h,
        "in_database_since": since.group(1) if since else None,
    }


def lookup(name):
    search = get(f"{BASE}/tools?search={urllib.parse.quote(name)}")
    slugs = []
    for s in re.findall(r'href="/tools/([a-z0-9-]+)"', search):
        if s not in slugs:
            slugs.append(s)
    ranked = sorted(((score(name, slug_name(s)), i, s) for i, s in enumerate(slugs[:20])),
                    key=lambda x: (-x[0], x[1]))
    for sc, _, slug in ranked[:3]:
        if sc < 0.8:
            break
        time.sleep(0.5)
        info = parse_tool_page(slug, get(f"{BASE}/tools/{slug}"))
        if score(name, info["name"]) >= 0.8 or sc == 1.0:
            return {"query": name, "found": True, **info}
    return {"query": name, "found": False}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="+")
    ap.add_argument("--refresh", action="store_true", help="ignore cached results")
    args = ap.parse_args()

    cache = {}
    if CACHE.exists():
        try:
            cache = json.loads(CACHE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            cache = {}
    today = dt.date.today()
    out = []
    for name in args.names:
        key = norm(name)
        hit = cache.get(key)
        fresh = hit and (today - dt.date.fromisoformat(hit["checked"])).days < TTL_DAYS
        if fresh and not args.refresh:
            out.append(hit["result"])
            continue
        try:
            result = lookup(name)
        except Exception as e:
            result = {"query": name, "found": False, "error": f"{type(e).__name__}: {e}"}
        else:
            cache[key] = {"checked": today.isoformat(), "result": result}
        out.append(result)
        time.sleep(0.5)

    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(cache, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
