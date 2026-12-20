---
description: Pull new AI tool/model candidates from aisearch.substack.com and futuretools.io/news into new inputs.md for review
---

You are running the `/scout` command for this ai-radar repo. Your job is to surface **candidate** AI tool/model mentions from two sources for the user to manually review — never write directly to any `Categories/*.md` file, and never make curation judgment calls yourself. The user always validates before anything gets merged (see `README.md`'s roadmap: "Human-in-the-loop validation — every new entry reviewed before it lands in the list").

## 1. Load state

Read `radar-data/scout-state.json` if it exists (gitignored — tracks what's already been surfaced so re-runs don't repeat themselves). It looks like:
```json
{ "lastSubstackPost": "https://aisearch.substack.com/p/...", "lastFutureToolsDate": "2026-08-30" }
```
If it doesn't exist, treat this as a first run (no lower bound — but still cap it: only pull the last ~2 weeks from each source to avoid a huge dump).

## 2. Fetch candidates

**Substack** — fetch `https://aisearch.substack.com/feed` (RSS/Atom). Each post is a roundup covering ~8-10 tools. For posts newer than `lastSubstackPost`, fetch the post itself and pull out individual tool/model mentions along with whatever direct link each one has (official blog, Hugging Face, GitHub, vendor site). If a post has no inline links, note the tool name and description only — don't fabricate a link.

**FutureTools** — fetch `https://futuretools.io/news` (page 1; only go to page 2 if page 1's oldest item is still newer than `lastFutureToolsDate`). Each item links directly to the external source. Pull title + link + date for items newer than the stored cutoff.

## 3. De-duplicate against the existing list

Before surfacing anything, grep the candidate's name and domain against all of `Categories/*.md`. Drop anything that's clearly already catalogued (matching name, or a version-number bump of an already-catalogued tool that isn't obviously newer than what's there — when in doubt, keep it and let the user decide, don't silently drop it).

## 4. Write candidates to `new inputs.md`

Append surviving candidates to the end of `new inputs.md`, one per line, in the same terse raw format the user already uses there (e.g. `Tool Name: short description https://link`). Group them under a `## Scouted <today's date>` heading so the user can see what's new from this run versus older unreviewed lines above it. Do not touch any existing content in the file — append only.

## 5. Update state

Write the newest Substack post URL and newest FutureTools item date back to `radar-data/scout-state.json`.

## 6. Report back

Tell the user how many candidates were added (and from which source), and remind them the next step is the same as always: prune `new inputs.md` down to what's actually worth adding, then ask for it to be merged into the category files.
