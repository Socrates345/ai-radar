#!/usr/bin/env bash
# Weekly AI Radar run, inside the dev container.
#
#   weekly.sh videos        Sunday 09:00: /videos (auto-pull + videos.md queue), then a "review" alert
#   weekly.sh merge         Sunday 18:00: /merge of whatever is left in new inputs.md
#   weekly.sh merge --now   the same, right away (merge-now)
#   weekly.sh notify-test   send a test alert
#
# Started by deploy/windows/ai-radar.ps1 (Windows Task Scheduler), or by hand.
# Exit codes: 0 ok, 1 needs attention, 75 another step was running.
# Claude never runs git here: the user reviews `git diff` and commits.

set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO" || exit 1
DATA="$REPO/radar-data"     # gitignored: state, profile, logs, alerts config
LOGS="$DATA/logs"
mkdir -p "$LOGS"

STEP="${1:-}"
NOW=0; [[ "${2:-}" == "--now" ]] && NOW=1
HEADER="# Ai news from older to newer"
REVIEW_GAP=$((2 * 3600))   # a catch-up merge waits this long after /videos finished
BUDGET_USD=5
VIDEOS_MODEL=sonnet        # /videos only; /merge keeps the default model
# web-fetch helpers: always Haiku. FORCE stops Claude from picking a pricier model per call.
export CLAUDE_CODE_SUBAGENT_MODEL=haiku CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1

# --- alerts (ntfy) -----------------------------------------------------------
# NOTIFY_URL lives in radar-data/weekly.env (gitignored). It works like a password:
# it is never printed, and alerts only hold counts and fixed wording.
NOTIFY_URL="${NOTIFY_URL:-}"
if [[ -z "$NOTIFY_URL" && -f "$DATA/weekly.env" ]]; then
    NOTIFY_URL="$(sed -n 's/^[[:space:]]*NOTIFY_URL[[:space:]]*=[[:space:]]*//p' "$DATA/weekly.env" | tail -1 | tr -d '\r"')"
fi

notify() {  # notify <title> <body> [tags]
    if [[ -z "$NOTIFY_URL" ]]; then echo "[notify] NOTIFY_URL not set (radar-data/weekly.env), no alert sent."; return 0; fi
    if curl -fsS -m 20 -o /dev/null -H "Title: $1" -H "Tags: ${3:-}" -d "$2" "$NOTIFY_URL" 2>/dev/null; then
        echo "[notify] alert sent."
    else
        echo "[notify] alert failed."
    fi
}

# --- claude ------------------------------------------------------------------
if ! command -v claude >/dev/null 2>&1; then
    for d in /usr/local/share/nvm/versions/node/*/bin; do PATH="$d:$PATH"; done
fi

# Exactly the rights the user approved (06.11.2026). Anything else is refused:
# no permission mode that auto-accepts edits, and git is always denied.
ALLOWED=(
    # read this repo only (Read rules also cover Grep and Glob); nothing outside it
    "Read(./**)"
    # radar-data/: state, learned rejections, run summaries
    "Edit(./radar-data/videos-state.json)"   "Write(./radar-data/videos-state.json)"
    "Edit(./radar-data/interest-profile.md)" "Write(./radar-data/interest-profile.md)"
    "Write(./radar-data/videos-last.json)"   "Write(./radar-data/merge-last.json)"
    # path rules for file writes are matched as Edit(...), so the two summaries need these too
    "Edit(./radar-data/videos-last.json)"    "Edit(./radar-data/merge-last.json)"
    # the list and the two inbox files
    "Edit(./Categories/*.md)" "Write(./Categories/*.md)"
    "Edit(./new inputs.md)"   "Write(./new inputs.md)"
    "Edit(./videos.md)"       "Write(./videos.md)"
    # new state entries, merged into videos-state.json by state_tool.py
    "Edit(./radar-data/videos-update.json)"  "Write(./radar-data/videos-update.json)"
    # the four helper scripts
    "Bash(.claude/venv/bin/python -I .claude/scripts/yt_fetch.py:*)"
    "Bash(.claude/venv/bin/python -I .claude/scripts/ft_lookup.py:*)"
    "Bash(.claude/venv/bin/python -I .claude/scripts/history_match.py:*)"
    "Bash(.claude/venv/bin/python -I .claude/scripts/state_tool.py:*)"
    # web, read-only. No curl: a curl rule can't be limited to one site, and
    # curl -o could write files. WebFetch reads the GitHub/Hugging Face APIs too.
    WebFetch WebSearch
)

run_claude() {  # run_claude <prompt> <logfile> [model]; returns claude's exit code, 3 if it reported an error
    local out rc
    out="$(claude -p "$1" ${3:+--model "$3"} \
        --permission-mode default \
        --allowedTools "${ALLOWED[@]}" \
        --disallowedTools "Bash(git:*)" "Bash(git *)" \
        --max-budget-usd "$BUDGET_USD" \
        --output-format json < /dev/null 2>>"$2")"
    rc=$?
    printf '%s\n' "$out" >> "$2"
    printf '%s\n' "$out" | jq -r '"[claude] subtype=\(.subtype // "?") is_error=\(.is_error // "?") cost_usd=\(.total_cost_usd // "?") turns=\(.num_turns // "?")", "", (.result // "")' >> "$2" 2>/dev/null
    if [[ $rc -eq 0 ]] && printf '%s\n' "$out" | jq -e '.is_error == true' >/dev/null 2>&1; then rc=3; fi
    return $rc
}

backup() {  # snapshot the two inbox files before a step changes them
    local stamp="$1" f
    for f in "new inputs.md" "videos.md"; do
        [[ -f "$f" ]] && cp -p "$f" "$LOGS/${f// /-}.${stamp}.bak"
    done
}

prune_logs() {  # keep the newest 30 logs and backups of each kind
    local pat
    for pat in "videos_*.log" "merge_*.log" "new-inputs.md.*.bak" "videos.md.*.bak"; do
        ls -1t "$LOGS"/$pat 2>/dev/null | tail -n +31 | xargs -r rm -f
    done
}

inputs_empty() {  # true when new inputs.md holds nothing but its header
    [[ ! -f "new inputs.md" ]] && return 0
    # One awk, no pipe: with pipefail, `grep | grep -q` fails with SIGPIPE (141) on a
    # non-empty file, which made a full inbox look empty (missed merge, 15.11.2026).
    ! awk -v h="$HEADER" '{sub(/\r$/,"")} $0 != h && /[^[:space:]]/ {f=1; exit} END {exit !f}' "new inputs.md"
}

fresh_json() {  # fresh_json <file> <since-epoch>: the file was written during this run
    [[ -f "$1" ]] && (( $(stat -c %Y "$1") >= $2 ))
}

# --- steps -------------------------------------------------------------------
STAMP="$(date +%Y-%m-%d_%H%M%S)"

case "$STEP" in
notify-test)
    notify "AI Radar" "Test alert from weekly.sh - notifications work." "white_check_mark"
    exit 0
    ;;

videos)
    LOG="$LOGS/videos_${STAMP}.log"
    exec 9>"$DATA/weekly.lock"
    if ! flock -n 9; then echo "another step is running" | tee -a "$LOG"; exit 75; fi
    { echo "[weekly] videos step, $(date -Is), repo $REPO"; echo "[weekly] claude: $(command -v claude) $(claude --version 2>/dev/null)"; } >> "$LOG"
    backup "$STAMP"
    START=$(date +%s)
    # 5m cache writes are cheaper than 1h ones (Claude Code accepts only 5m or 1h)
    CLAUDE_CODE_PROMPT_CACHE_TTL=5m run_claude "/videos --unattended" "$LOG" "$VIDEOS_MODEL"; RC=$?
    date +%s > "$LOGS/videos.finished"
    prune_logs
    if [[ $RC -ne 0 ]] || ! fresh_json "$DATA/videos-last.json" "$START"; then
        notify "AI Radar: action needed" "The /videos run did not finish (code $RC). See radar-data/logs/$(basename "$LOG")" "warning"
        exit 1
    fi
    read -r V P U D X < <(jq -r '"\(.videos // 0) \(.picks // 0) \(.updates // 0) \(.duplicatesDropped // 0) \(.problems // 0)"' "$DATA/videos-last.json")
    EXTRA=""; (( D > 0 )) && EXTRA+=" $D duplicate links dropped."; (( X > 0 )) && EXTRA+=" $X videos had problems, see the log."
    if (( V == 0 && X > 0 )); then
        notify "AI Radar: action needed" "No video could be processed, $X had problems (YouTube may be blocking). They stay in videos.md for the next run. See radar-data/logs/$(basename "$LOG")" "warning"
    elif (( V == 0 )); then
        notify "AI Radar: no new videos" "Nothing new to process this week.$EXTRA The 18:00 merge still takes whatever is in new inputs.md." "zzz"
    elif (( P == 0 )); then
        notify "AI Radar: no picks" "$V videos processed, no tool fit your profile.$EXTRA The 18:00 merge still takes whatever is in new inputs.md." "mag"
    else
        notify "AI Radar: review new inputs.md" "$P picks ($U updates) from $V videos.$EXTRA Delete what you don't want, then run merge-now, or it merges at 18:00." "eyes"
    fi
    echo "[weekly] done: videos=$V picks=$P updates=$U duplicates=$D problems=$X" >> "$LOG"
    exit 0
    ;;

merge)
    LOG="$LOGS/merge_${STAMP}.log"
    echo "[weekly] merge step, $(date -Is), now=$NOW, repo $REPO" >> "$LOG"
    exec 9>"$DATA/weekly.lock"
    if (( NOW == 0 )); then
        # Catch-up after a missed Sunday: both tasks start at login. Let /videos take
        # the lock first, wait for it, then leave the user REVIEW_GAP to review.
        sleep 90
        flock 9
        if [[ -f "$LOGS/videos.finished" ]]; then
            LEFT=$(( $(cat "$LOGS/videos.finished") + REVIEW_GAP - $(date +%s) ))
            if (( LEFT > 0 )); then
                echo "[weekly] /videos finished recently, waiting ${LEFT}s for review" >> "$LOG"
                flock -u 9
                sleep "$LEFT"
                flock 9
            fi
        fi
    else
        if ! flock -w 60 9; then echo "another step is running" | tee -a "$LOG"; exit 75; fi
    fi
    if inputs_empty; then
        echo "[weekly] nothing to merge" | tee -a "$LOG"
        prune_logs
        exit 0
    fi
    { echo "[weekly] claude: $(command -v claude) $(claude --version 2>/dev/null)"; } >> "$LOG"
    backup "$STAMP"
    START=$(date +%s)
    run_claude "/merge --unattended" "$LOG"; RC=$?
    prune_logs
    if [[ $RC -ne 0 ]] || ! fresh_json "$DATA/merge-last.json" "$START"; then
        notify "AI Radar: action needed" "The merge did not finish (code $RC). new inputs.md was backed up in radar-data/logs. See radar-data/logs/$(basename "$LOG")" "warning"
        exit 1
    fi
    read -r M R A N F < <(jq -r '"\(.merged // 0) \(.replaced // 0) \(.alreadyListed // 0) \(.notMerged // 0) \((.files // []) | length)"' "$DATA/merge-last.json")
    BODY="$M merged ($R replaced) into $F category files."
    (( A > 0 )) && BODY+=" $A already listed."
    (( N > 0 )) && BODY+=" $N left in new inputs.md under Not merged."
    notify "AI Radar merge: done" "$BODY Review git diff Categories/ and commit." "white_check_mark"
    echo "[weekly] done: merged=$M replaced=$R already=$A notmerged=$N files=$F" >> "$LOG"
    (( N > 0 )) && exit 1
    exit 0
    ;;

*)
    echo "usage: weekly.sh videos | merge [--now] | notify-test" >&2
    exit 2
    ;;
esac
