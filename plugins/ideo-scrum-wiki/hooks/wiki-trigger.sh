#!/bin/sh
# IDEO-Scrum Wiki companion trigger:
# - PostToolUse(Skill): when scrum-kernel or sprint-kernel is loaded, emit PostToolUse additionalContext
#   telling Claude to load ideo-scrum-wiki:wiki next (zero output on unrelated Skill calls).
# - SessionStart: when IDEO_SCRUM_RULES=off, instruct headless control runs not to invoke ideo-scrum-wiki:wiki;
#   when compacting inside an IDEO-Scrum workspace (scrum/ProductBacklog.md), remind active roles to reload it.
# Always exits 0.

norm_dir() {
  __path=$1
  __fold_bs=0
  if [ "${OS:-}" = "Windows_NT" ] || [ -n "${MSYSTEM:-}" ]; then
    __fold_bs=1
  else
    case $__path in
      [A-Za-z]:* | '\\'*) __fold_bs=1 ;;
    esac
  fi
  if [ "$__fold_bs" = 1 ]; then
    while :; do
      case $__path in
        *\\*) __path=${__path%%\\*}/${__path#*\\} ;;
        *) break ;;
      esac
    done
  fi
  while :; do
    case $__path in
      / | [A-Za-z]:/) break ;;
      */) __path=${__path%/} ;;
      *) break ;;
    esac
  done
}

input=$(cat 2>/dev/null || true)
[ -z "$input" ] && exit 0

ev= src= sk= cwd=
parsed=$(printf '%s' "$input" | LC_ALL=C awk '
  function is_top_key(k) {
    return (k == "hook_event_name" || k == "source" || k == "cwd")
  }
  { buf = (NR == 1 ? $0 : buf "\n" $0) }
  END {
    n = length(buf); depth = 0; in_str = 0; esc = 0
    mode = ""; key = ""; in_ti = 0; ti_mode = ""; ti_key = ""; cur = ""
    for (i = 1; i <= n; i++) {
      c = substr(buf, i, 1)
      if (in_str) {
        want = ((depth == 1 && (mode == "key" || mode == "val_str")) || (in_ti && depth == 2 && (ti_mode == "key" || ti_mode == "val_str")))
        if (esc) {
          if (want) {
            if (c == "\"" || c == "\\" || c == "/") cur = cur c
            else if (c == "u") {
              hex = tolower(substr(buf, i + 1, 4))
              if (hex ~ /^00[0-7][0-9a-f]$/) {
                hi = index("0123456789abcdef", substr(hex, 3, 1)) - 1
                lo = index("0123456789abcdef", substr(hex, 4, 1)) - 1
                code = hi * 16 + lo
                cur = cur ((code >= 32 && code < 127) ? sprintf("%c", code) : "?")
                i += 4
              } else cur = cur "?"
            } else cur = cur "?"
          }
          esc = 0
          continue
        }
        if (c == "\\") { esc = 1; continue }
        if (c == "\"") {
          in_str = 0
          if (depth == 1 && mode == "key") {
            key = cur
            mode = "colon"
          } else if (depth == 1 && mode == "val_str") {
            if (is_top_key(key)) {
              gsub(/[\t\r\n]/, "?", cur)
              print key "\t" cur
            } else if (key == "tool_input") {
              print "tool_input.skill\t!"
            }
            mode = "after"
          } else if (in_ti && depth == 2 && ti_mode == "key") {
            ti_key = cur
            ti_mode = "colon"
          } else if (in_ti && depth == 2 && ti_mode == "val_str") {
            if (ti_key == "skill") {
              gsub(/[\t\r\n]/, "?", cur)
              print "tool_input.skill\t" cur
            }
            ti_mode = "after"
          }
          cur = ""
          continue
        }
        if (want) cur = cur c
        continue
      }
      if (c ~ /[ \t\r\n]/) continue
      if (c == "\"") {
        in_str = 1
        cur = ""
        if (depth == 1 && mode == "val") mode = "val_str"
        else if (depth == 1 && mode != "key") mode = "other"
        else if (in_ti && depth == 2 && ti_mode == "val") ti_mode = "val_str"
        else if (in_ti && depth == 2 && ti_mode != "key") ti_mode = "other"
        continue
      }
      if (c == "{") {
        if (depth == 1 && mode == "val") {
          if (is_top_key(key)) print key "\t!"
          if (key == "tool_input") {
            print "tool_input.skill\t!"
            mode = "other"
            depth++
            in_ti = 1
            ti_mode = "key"
            ti_key = ""
            continue
          }
          mode = "other"
        } else if (in_ti && depth == 2 && ti_mode == "val") {
          if (ti_key == "skill") print "tool_input.skill\t!"
          ti_mode = "other"
        }
        depth++
        if (depth == 1) mode = "key"
        continue
      }
      if (c == "}") {
        if (in_ti && depth == 2) { in_ti = 0; ti_mode = ""; ti_key = "" }
        if (depth == 1) mode = "done"
        depth--
        continue
      }
      if (c == "[") {
        if (depth == 1 && mode == "val") {
          if (is_top_key(key)) print key "\t!"
          if (key == "tool_input") print "tool_input.skill\t!"
          mode = "other"
        } else if (in_ti && depth == 2 && ti_mode == "val") {
          if (ti_key == "skill") print "tool_input.skill\t!"
          ti_mode = "other"
        }
        depth++
        continue
      }
      if (c == "]") { depth--; continue }
      if (depth == 1) {
        if (mode == "colon" && c == ":") { mode = "val"; continue }
        if (c == ",") { mode = "key"; key = ""; continue }
        if (mode == "val") {
          if (is_top_key(key)) print key "\t!"
          if (key == "tool_input") print "tool_input.skill\t!"
          mode = "other"
          continue
        }
      } else if (in_ti && depth == 2) {
        if (ti_mode == "colon" && c == ":") { ti_mode = "val"; continue }
        if (c == ",") { ti_mode = "key"; ti_key = ""; continue }
        if (ti_mode == "val") {
          if (ti_key == "skill") print "tool_input.skill\t!"
          ti_mode = "other"
          continue
        }
      }
    }
  }
')

while IFS='	' read -r __k __v; do
  case $__k in
    hook_event_name)
      ev=
      [ "$__v" != "!" ] && ev=$__v
      ;;
    source)
      src=
      [ "$__v" != "!" ] && src=$__v
      ;;
    cwd)
      cwd=
      [ "$__v" != "!" ] && cwd=$__v
      ;;
    tool_input.skill)
      sk=
      [ "$__v" != "!" ] && sk=$__v
      ;;
  esac
done <<EOF
$parsed
EOF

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
  start_dir=${cwd:-$(pwd 2>/dev/null || true)}
  if [ -n "$start_dir" ]; then
    norm_dir "$start_dir"
    dir=$__path
    step=0
    while [ -n "$dir" ] && [ "$step" -lt 64 ]; do
      if [ -d "$dir/scrum" ] && [ ! -L "$dir/scrum" ] && [ -f "$dir/scrum/ProductBacklog.md" ] && [ ! -L "$dir/scrum/ProductBacklog.md" ]; then
        printf '%s\n' 'ideo-scrum-wiki: conversation was compacted — if you are working as an ideo-scrum role or editing scrum/ logs, reload skill `ideo-scrum-wiki:wiki` via Skill before continuing.'
        exit 0
      fi
      if [ -e "$dir/.git" ] || [ -L "$dir/.git" ]; then
        break
      fi
      case $dir in
        / | [A-Za-z]: | [A-Za-z]:/) break ;;
        */*)
          parent=${dir%/*}
          case $parent in
            '') parent=/ ;;
            [A-Za-z]:) parent=$parent/ ;;
          esac
          ;;
        *) break ;;
      esac
      [ "$parent" = "$dir" ] && break
      dir=$parent
      step=$((step + 1))
    done
  fi
fi

exit 0
