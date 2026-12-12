#!/bin/sh
# IDEO-Scrum Wiki companion trigger:
# - PostToolUse(Skill): when scrum-kernel or sprint-kernel is loaded, emit PostToolUse additionalContext
#   telling Claude to load ideo-scrum-wiki:wiki next (zero output on unrelated Skill calls).
# - SessionStart: when IDEO_SCRUM_RULES=off, instruct headless control runs not to invoke ideo-scrum-wiki:wiki;
#   when compacting inside an IDEO-Scrum workspace (scrum/ProductBacklog.md), remind active roles to reload it.
# Always exits 0.

input=$(cat 2>/dev/null || true)
[ -z "$input" ] && exit 0

parsed=$(printf '%s' "$input" | LC_ALL=C awk '
  BEGIN { RS=""; FS="\n" }
  {
    s = $0
    ev = ""
    src = ""
    sk = ""
    cwd = ""
    if (match(s, /"hook_event_name"[ \t]*:[ \t]*"[^"]*"/)) {
      t = substr(s, RSTART, RLENGTH)
      sub(/^.*"hook_event_name"[ \t]*:[ \t]*"/, "", t)
      sub(/"$/, "", t)
      ev = t
    }
    if (match(s, /"source"[ \t]*:[ \t]*"[^"]*"/)) {
      t = substr(s, RSTART, RLENGTH)
      sub(/^.*"source"[ \t]*:[ \t]*"/, "", t)
      sub(/"$/, "", t)
      src = t
    }
    if (match(s, /"skill"[ \t]*:[ \t]*"[^"]*"/)) {
      t = substr(s, RSTART, RLENGTH)
      sub(/^.*"skill"[ \t]*:[ \t]*"/, "", t)
      sub(/"$/, "", t)
      sk = t
    }
    if (match(s, /"cwd"[ \t]*:[ \t]*"([^"\\]|\\.)*"/)) {
      t = substr(s, RSTART, RLENGTH)
      sub(/^.*"cwd"[ \t]*:[ \t]*"/, "", t)
      sub(/"$/, "", t)
      gsub(/\\\\/, "/", t)
      cwd = t
    }
    printf "%s\n%s\n%s\n%s\n", ev, src, sk, cwd
  }
')

ev=$(printf '%s\n' "$parsed" | sed -n '1p')
src=$(printf '%s\n' "$parsed" | sed -n '2p')
sk=$(printf '%s\n' "$parsed" | sed -n '3p')
cwd=$(printf '%s\n' "$parsed" | sed -n '4p')

raw_rules=${IDEO_SCRUM_RULES:-}
while :; do
  case $raw_rules in
    [[:space:]]*) raw_rules=${raw_rules#?} ;;
    *[[:space:]]) raw_rules=${raw_rules%?} ;;
    *) break ;;
  esac
done

if [ "$raw_rules" = "off" ]; then
  if [ "$ev" = "SessionStart" ]; then
    printf '%s\n' 'IDEO_SCRUM_RULES=off: do not invoke `ideo-scrum-wiki:wiki` or read companion wiki files in this session.'
  fi
  exit 0
fi

if [ "$ev" = "PostToolUse" ]; then
  case "$sk" in
    ideo-scrum:scrum-kernel | scrum-kernel | ideo-scrum:sprint-kernel | sprint-kernel)
      printf '%s\n' '{"hookSpecificOutput":{"hookEventName":"PostToolUse","additionalContext":"ideo-scrum-wiki is active: invoke skill `ideo-scrum-wiki:wiki` next via Skill before acting (skip if already loaded in this conversation)."}}'
      ;;
  esac
  exit 0
fi

if [ "$ev" = "SessionStart" ] && [ "$src" = "compact" ]; then
  dir=${cwd:-$(pwd 2>/dev/null || true)}
  while [ -n "$dir" ]; do
    if [ -f "$dir/scrum/ProductBacklog.md" ]; then
      printf '%s\n' 'ideo-scrum-wiki: conversation was compacted — if you are working as an ideo-scrum role or editing scrum/ logs, reload skill `ideo-scrum-wiki:wiki` via Skill before continuing.'
      exit 0
    fi
    if [ -e "$dir/.git" ]; then
      break
    fi
    parent=${dir%/*}
    if [ "$parent" = "$dir" ] || [ -z "$parent" ]; then
      break
    fi
    dir=$parent
  done
fi

exit 0
