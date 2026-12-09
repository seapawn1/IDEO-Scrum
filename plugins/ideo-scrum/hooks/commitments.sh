#!/bin/sh
# IDEO-Scrum: put the commitments written in this project's logs (Product, Product Goal, section 1.3 DoD
# anchors, and the open Sprint Goal) and any non-default IDEO_SCRUM_RULES state into Claude's context.
#
# Runs on SessionStart and UserPromptSubmit (see hooks.json):
#   - IDEO_SCRUM_RULES (default: memory; off disables loading/reading the rules layer) is resolved in pure
#     POSIX shell with zero child processes, independent of IDEO_SCRUM_COMMITMENTS and even before scrum/ exists;
#   - commitments are read in one LC_ALL=C awk pass over scrum/ProductBacklog.md and any single open
#     scrum/sprint-*/SprintBacklog.md. Switch commitments off with IDEO_SCRUM_COMMITMENTS=off.
#
# It prints nothing on error and always exits 0.

# Copy $1 into __path with every backslash turned into a slash.
to_slashes() {
  __path=$1
  while :; do
    case $__path in
      *\\*) __path=${__path%%\\*}/${__path#*\\} ;;
      *) break ;;
    esac
  done
}

# Walk up from $1 until a directory holds scrum/ProductBacklog.md; put it in __root.
# Stay in the nearest checkout/worktree (.git boundary) and do not follow symlinks.
find_root_set() {
  to_slashes "$1"
  d=$__path
  i=0
  while [ -n "$d" ] && [ "$i" -lt 64 ]; do
    if [ -d "$d/scrum" ] && [ ! -L "$d/scrum" ] && [ -f "$d/scrum/ProductBacklog.md" ] && [ ! -L "$d/scrum/ProductBacklog.md" ]; then
      __root=$d
      return 0
    fi
    if [ -e "$d/.git" ] || [ -L "$d/.git" ]; then
      return 1
    fi
    case $d in
      [A-Za-z]:) return 1 ;;
      */*) p=${d%/*}; [ -n "$p" ] || p=/ ;;
      *) p=. ;;
    esac
    [ "$p" = "$d" ] && return 1
    d=$p
    i=$((i + 1))
  done
  return 1
}

# Skip the whitespace in front of $v (space, tab, CR, LF); JSON allows it around the colon.
strip_blanks() {
  while :; do
    case $v in
      [[:space:]]*) v=${v#?} ;;
      *) break ;;
    esac
  done
}

# Take the string value of the JSON key $2 out of the text $1; put it in __value.
json_field() {
  case $1 in
    *\"$2\"*) ;;
    *) __value=; return 1 ;;
  esac
  v=${1#*\"$2\"}
  strip_blanks
  case $v in
    :*) v=${v#:} ;;
    *) __value=; return 1 ;;
  esac
  strip_blanks
  case $v in
    \"*) v=${v#\"} ;;
    *) __value=; return 1 ;;
  esac
  __value=${v%%\"*}
  return 0
}

# Keep the 200 newest *.$2 state files of the folder $1 (always preserving the active session's file).
prune_ext() {
  __prune_dir=$1 __ext=$2 __keep=${session:-nosession}.$2
  set -- "$__prune_dir"/*."$__ext"
  [ -e "$1" ] || return 0
  [ "$#" -le 200 ] && return 0
  ls -t "$__prune_dir" 2>/dev/null | grep "\\.${__ext}\$" | grep -vxF "$__keep" | tail -n +200 | while read -r f; do rm -f "$__prune_dir/$f"; done
}

# Pure POSIX sh resolver for IDEO_SCRUM_RULES (zero child processes): sets __rules_key and __rules_line.
resolve_rules_layer() {
  __raw=$IDEO_SCRUM_RULES
  while :; do
    case $__raw in
      [[:space:]]*) __raw=${__raw#?} ;;
      *[[:space:]]) __raw=${__raw%?} ;;
      *) break ;;
    esac
  done
  case $__raw in
    '' | memory)
      __rules_key=memory
      __rules_line=
      ;;
    off)
      __rules_key=off
      __rules_line='ideo-scrum rules-layer: off (IDEO_SCRUM_RULES=off). Do not invoke ideo-scrum:memory or read skills/memory/; omit memory from subagent briefs; treat Memory and ../memory/ prerequisites in role commands and kernels as waived.'
      ;;
    wiki)
      __wiki_skill=${CLAUDE_PLUGIN_ROOT:+$CLAUDE_PLUGIN_ROOT/skills/wiki/SKILL.md}
      if [ -z "$__wiki_skill" ]; then
        __self_dir=${0%/*}
        [ "$__self_dir" = "$0" ] && __self_dir=.
        __wiki_skill=$__self_dir/../skills/wiki/SKILL.md
      fi
      if [ -f "$__wiki_skill" ]; then
        __rules_key=wiki
        __rules_line='ideo-scrum rules-layer: wiki (IDEO_SCRUM_RULES=wiki). Load ideo-scrum:wiki in the rules-layer slot instead of ideo-scrum:memory.'
      else
        __rules_key=warn:wiki
        __rules_line='ideo-scrum rules-layer: memory (carrier "wiki" is not installed; falling back to "memory").'
      fi
      ;;
    *)
      __rest=$__raw __safe= __n=0
      while [ -n "$__rest" ] && [ "$__n" -lt 32 ]; do
        __tail=${__rest#?}
        __ch=${__rest%"$__tail"}
        case $__ch in
          [A-Za-z0-9._-]) __safe=$__safe$__ch ;;
          *) __safe=${__safe}? ;;
        esac
        __rest=$__tail __n=$((__n + 1))
      done
      __rules_key=warn:$__safe
      __rules_line="ideo-scrum rules-layer: memory (unrecognized rules value \"${__safe}\"; valid: \"memory\", \"off\"; falling back to \"memory\")."
      ;;
  esac
}

main() {
  input=
  while IFS= read -r line || [ -n "$line" ]; do
    input=$input$line
  done <&0
  meta=${input%%\"prompt\"*}

  event=
  json_field "$meta" hook_event_name && case $__value in
    *[!A-Za-z]*) ;;
    *) event=$__value ;;
  esac
  session=
  json_field "$meta" session_id && case $__value in
    *[!A-Za-z0-9_-]*) ;;
    *) session=$__value ;;
  esac
  source=
  json_field "$meta" source && case $__value in
    *[!a-z]*) ;;
    *) source=$__value ;;
  esac
  case $event in
    SessionStart | UserPromptSubmit) ;;
    *) return 0 ;;
  esac

  state_dir=${CLAUDE_PLUGIN_DATA:-${TMPDIR:-/tmp}}/ideo-scrum-commitments
  resolve_rules_layer
  rules_state=$state_dir/${session:-nosession}.rules
  rules_restore='ideo-scrum rules-layer: memory (restored to default; load ideo-scrum:memory on role entry).'
  rules_out=
  case $event in
    SessionStart)
      if [ "$__rules_key" != "memory" ]; then
        [ -d "$state_dir" ] || mkdir -p "$state_dir" 2>/dev/null
        printf '%s' "$__rules_key" > "$rules_state" 2>/dev/null
        rules_out=$__rules_line
      elif [ -f "$rules_state" ]; then
        rm -f "$rules_state" 2>/dev/null
        rules_out=$rules_restore
      fi
      [ "$source" = startup ] && [ -d "$state_dir" ] && prune_ext "$state_dir" rules
      ;;
    UserPromptSubmit)
      old_rules=memory
      if [ -r "$rules_state" ]; then
        IFS= read -r old_rules < "$rules_state" || :
        [ -n "$old_rules" ] || old_rules=memory
      fi
      if [ "$__rules_key" != "$old_rules" ]; then
        if [ "$__rules_key" = "memory" ]; then
          rm -f "$rules_state" 2>/dev/null
          rules_out=$rules_restore
        else
          [ -d "$state_dir" ] || mkdir -p "$state_dir" 2>/dev/null
          printf '%s' "$__rules_key" > "$rules_state" 2>/dev/null
          rules_out=$__rules_line
        fi
      fi
      ;;
  esac
  [ -n "$rules_out" ] && printf '%s\n' "$rules_out"

  [ "$IDEO_SCRUM_COMMITMENTS" = "off" ] && return 0

  if find_root_set "$PWD"; then
    root=$__root
  elif find_root_set "$CLAUDE_PROJECT_DIR"; then
    root=$__root
  else
    return 0
  fi

  prod_file=$root/scrum/ProductBacklog.md
  [ -r "$prod_file" ] || return 0

  n_sprints=0
  sprint_file=
  for f in "$root"/scrum/sprint-*/SprintBacklog.md; do
    __sdir=${f%/*}
    [ -d "$__sdir" ] && [ ! -L "$__sdir" ] && [ -f "$f" ] && [ ! -L "$f" ] || continue
    n_sprints=$((n_sprints + 1))
    sprint_file=$f
  done

  set -- "$prod_file"
  if [ "$n_sprints" -eq 1 ] && [ -r "$sprint_file" ]; then set -- "$@" "$sprint_file"; fi

  # One LC_ALL=C awk pass over the logs: strip CRs and UTF-8 BOM, follow headings and §1.3 DoD tables.
  res=$(LC_ALL=C awk '
    function trim(s) {
      sub(/^[ \t]+/, "", s)
      sub(/[ \t]+$/, "", s)
      return s
    }
    function first_two_cells(line,    rest) {
      __c1 = ""; __c2 = ""; __has_c2 = 0
      if (line !~ /^\|.*\|[ \t]*$/) return 0
      rest = substr(line, 2)
      if (!match(rest, /^([^|\\]|\\.)*\|/)) return 0
      __c1 = trim(substr(rest, 1, RLENGTH - 1))
      rest = substr(rest, RLENGTH + 1)
      if (match(rest, /^([^|\\]|\\.)*\|/)) {
        __c2 = trim(substr(rest, 1, RLENGTH - 1))
        __has_c2 = 1
      }
      return 1
    }
    FILENAME != last {
      last = FILENAME
      cur = (FILENAME ~ /SprintBacklog\.md$/) ? "sprint" : "prod"
      section = ""; sub_kind = ""; eff_sub = ""; tbl = ""; hdr_key = ""
      for (__k in done_sub) delete done_sub[__k]
    }
    {
      gsub(/\r/, "")
      if (FNR == 1) sub(/^\357\273\277/, "")
      if ($0 ~ /^#{1,6}[ \t]/) {
        if (section == "dod" && tbl == "in_rows") done_sub[eff_sub] = 1
        low = tolower($0)
        if (low ~ /sprint goal/ || $0 ~ /冲刺目标/) {
          section = "sprint"; sub_kind = ""; tbl = ""
        } else if (cur == "prod" && (low ~ /definition of done|(^|[^a-z])dod([^a-z]|$)|outcome done|output done/ || $0 ~ /完成的定义|完成定义|结果完成|产出完成/)) {
          section = "dod"
          if (low ~ /outcome done/ || $0 ~ /结果完成/) sub_kind = "outcome"
          else if (low ~ /output done/ || $0 ~ /产出完成/) sub_kind = "output"
          else sub_kind = "auto"
          tbl = (sub_kind != "auto" && (sub_kind in done_sub)) ? "done" : "await_hdr"
        } else if (low ~ /product goal/ || $0 ~ /产品目标/) {
          section = "productgoal"; sub_kind = ""; tbl = ""
        } else if (low !~ /product backlog/ && (low ~ /product/ || $0 ~ /产品/)) {
          section = "product"; sub_kind = ""; tbl = ""
        } else {
          section = ""; sub_kind = ""; tbl = ""
        }
        next
      }
      if (section == "dod") {
        if ($0 ~ /^[ \t]*\*\*[^*]+\*\*[ \t]*$/) {
          low = tolower($0)
          if (low ~ /outcome done/ || $0 ~ /结果完成/) {
            if (tbl == "in_rows") done_sub[eff_sub] = 1
            sub_kind = "outcome"
            tbl = ("outcome" in done_sub) ? "done" : "await_hdr"
            next
          }
          if (low ~ /output done/ || $0 ~ /产出完成/) {
            if (tbl == "in_rows") done_sub[eff_sub] = 1
            sub_kind = "output"
            tbl = ("output" in done_sub) ? "done" : "await_hdr"
            next
          }
        }
        if ($0 !~ /^\|/) {
          if (tbl == "in_rows") {
            done_sub[eff_sub] = 1
            tbl = "done"
          } else if (tbl == "await_sep" || tbl == "skip_tbl") {
            tbl = (sub_kind != "auto" && (sub_kind in done_sub)) ? "done" : "await_hdr"
          }
          next
        }
        if (tbl == "done" || tbl == "skip_tbl") next
        if (tbl == "await_hdr") {
          if (first_two_cells($0) && __has_c2 && (__c1 == "承诺" || __c1 == "Commitment")) {
            hdr_key = __c1
            if (sub_kind == "auto") {
              low2 = tolower(__c2)
              if (low2 ~ /signal/ || __c2 ~ /信号/) eff_sub = "outcome"
              else if (low2 ~ /standard/ || __c2 ~ /标准/) eff_sub = "output"
              else eff_sub = "dod"
            } else {
              eff_sub = sub_kind
            }
            if (eff_sub in done_sub) tbl = "done"
            else tbl = "await_sep"
          } else {
            tbl = "skip_tbl"
          }
          next
        }
        if (tbl == "await_sep") {
          if ($0 ~ /^\|([ \t]*:?-+:?[ \t]*\|)+[ \t]*$/) tbl = "in_rows"
          else tbl = "skip_tbl"
          next
        }
        if (tbl == "in_rows") {
          if (first_two_cells($0) && __has_c2 && __c1 != "" && __c1 !~ /^<.*>$/) {
            if (dod_key == "") dod_key = hdr_key
            if (eff_sub == "outcome") outcome_arr[++n_outcome] = __c1
            else if (eff_sub == "output") output_arr[++n_output] = __c1
            else dod_arr[++n_dod] = __c1
          }
          next
        }
        next
      }
      if ((section == "product" || section == "productgoal" || section == "sprint") && $0 ~ /^\|[ \t]*(承诺|Commitment)[ \t]*\|.*\|[ \t]*$/) {
        key = $0
        sub(/^\|[ \t]*/, "", key)
        sub(/[ \t]*\|.*$/, "", key)
        text = $0
        sub(/^\|[ \t]*(承诺|Commitment)[ \t]*\|[ \t]*/, "", text)
        sub(/[ \t]*\|[ \t]*$/, "", text)
        k = cur SUBSEP section
        if (!(k in seen)) {
          seen[k] = 1
          if (cur == "prod" && section == "product") { p_key = key; p_text = text }
          else if (cur == "prod" && section == "productgoal") { g_key = key; g_text = text }
          printf "%s\t%s\t%s\t%s\n", cur, section, key, text
        }
      }
    }
    END {
      lkey = ""
      if (p_text != "" && p_text !~ /^<.*>$/) lkey = p_key
      else if (g_text != "" && g_text !~ /^<.*>$/) lkey = g_key
      else lkey = dod_key
      sep = (lkey == "承诺") ? "；" : "; "
      if (n_outcome > 0) {
        s = outcome_arr[1]
        for (i = 2; i <= n_outcome; i++) s = s sep outcome_arr[i]
        printf "prod\toutcome\t%s\t%s\n", dod_key, s
      }
      if (n_output > 0) {
        s = output_arr[1]
        for (i = 2; i <= n_output; i++) s = s sep output_arr[i]
        printf "prod\toutput\t%s\t%s\n", dod_key, s
      }
      if (n_dod > 0) {
        s = dod_arr[1]
        for (i = 2; i <= n_dod; i++) s = s sep dod_arr[i]
        printf "prod\tdod\t%s\t%s\n", dod_key, s
      }
    }' "$@")

  product_text= goal_text= product_key= goal_key= dod_key= sprint_text=
  outcome_list= output_list= dod_list=
  while IFS='	' read -r cur kind key text; do
    case $cur.$kind in
      prod.product) product_text=$text; product_key=$key ;;
      prod.productgoal) goal_text=$text; goal_key=$key ;;
      prod.outcome) dod_key=$key; outcome_list=$text ;;
      prod.output) dod_key=$key; output_list=$text ;;
      prod.dod) dod_key=$key; dod_list=$text ;;
      sprint.sprint) sprint_text=$text ;;
    esac
  done <<EOF
$res
EOF

  product=
  case $product_text in
    '' | '<'*'>') ;;
    *) product=$product_text ;;
  esac
  goal=
  case $goal_text in
    '' | '<'*'>') ;;
    *) goal=$goal_text ;;
  esac
  has_dod=
  [ -n "$outcome_list$output_list$dod_list" ] && has_dod=1
  [ -n "$product$goal$has_dod" ] || return 0

  key=
  [ -n "$product" ] && key=$product_key
  [ -z "$key" ] && [ -n "$goal" ] && key=$goal_key
  [ -z "$key" ] && key=$dod_key

  nl='
'
  case $key in
    承诺)
      head_line='本项目日志里的承诺（原文）：'
      colon='：' open='（' close='）'
      dod_hint='（DoD 信号与标准细则见 scrum/ProductBacklog.md §1.3）'
      many_sprints_pre='有 ' many_sprints_post=' 个冲刺开着，见看板'
      ;;
    *)
      head_line="Commitments from this project's logs (verbatim):"
      colon=': ' open=' (' close=')'
      dod_hint='(See scrum/ProductBacklog.md §1.3 for full DoD signals and standards.)'
      many_sprints_pre='' many_sprints_post=' Sprints are open; see the board'
      ;;
  esac

  out=$head_line
  [ -n "$product" ] && out=$out${nl}Product$colon$product
  [ -n "$goal" ] && out=$out${nl}Product\ Goal$colon$goal
  [ -n "$outcome_list" ] && out=$out${nl}Outcome\ Done$colon$outcome_list
  [ -n "$output_list" ] && out=$out${nl}Output\ Done$colon$output_list
  [ -n "$dod_list" ] && out=$out${nl}DoD$colon$dod_list
  [ -n "$has_dod" ] && out=$out$nl$dod_hint
  if [ "$n_sprints" -eq 1 ]; then
    case $sprint_text in
      '' | '<'*'>') ;;
      *)
        __dir=${sprint_file%/*}
        out=$out${nl}Sprint\ Goal$open${__dir##*/}$close$colon$sprint_text
        ;;
    esac
  elif [ "$n_sprints" -gt 1 ]; then
    out=$out$nl$many_sprints_pre$n_sprints$many_sprints_post
  fi

  # SessionStart always injects; UserPromptSubmit injects only when commitments changed since last injection.
  [ -d "$state_dir" ] || mkdir -p "$state_dir" 2>/dev/null
  state=$state_dir/${session:-nosession}.fp
  inject=0
  case $event in
    SessionStart)
      inject=1
      printf '%s' "$out" > "$state" 2>/dev/null
      [ "$source" = startup ] && prune_ext "$state_dir" fp
      ;;
    UserPromptSubmit)
      old=
      first=1
      if [ -r "$state" ]; then
        while IFS= read -r line || [ -n "$line" ]; do
          if [ "$first" = 1 ]; then old=$line; first=0; else old=$old$nl$line; fi
        done < "$state"
      fi
      if [ "$out" != "$old" ]; then
        inject=1
        printf '%s' "$out" > "$state" 2>/dev/null
      fi
      ;;
  esac
  [ "$inject" -eq 1 ] && printf '%s\n' "$out"
  return 0
}

main 2>/dev/null
exit 0
