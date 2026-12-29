# IDEO-Scrum hook library: routing.sh (pure POSIX sh, LF-only; sourced by ../commitments.sh)

# ---------- slash command & skill helpers ----------

# Parse leading slash role command from arbitrary prompt text $1:
# Supports quoted paths with spaces ("packages/Product A") and CJK punctuation without space (plugins/sensor，开始).
# Sets slash_role (master|developer|supporter or ""), slash_first_arg, and slash_rest.
parse_slash_role_prompt_text() {
  slash_role= slash_first_arg= slash_rest=
  __sr_res=$(printf '%s' "$1" | LC_ALL=C awk '
    {
      line = $0
      sub(/^[ \t\r]+/, "", line)
      sub(/[ \t\r]+$/, "", line)
      if (first == "" && line != "") first = line
    }
    END {
      s = first
      if (match(s, /^\/ideo-scrum:(master|developer|supporter)([ \t]|$)/)) {
        cmd = substr(s, 1, RLENGTH)
        sub(/[ \t]+$/, "", cmd)
        role = substr(cmd, 13)
        rest = substr(s, RLENGTH + 1)
        sub(/^[ \t]+/, "", rest)
        raw_rest = rest
        arg1 = ""
        if (rest != "") {
          q = substr(rest, 1, 1)
          if (q == "\"" || q == "'\''") {
            pos = index(substr(rest, 2), q)
            if (pos > 0) arg1 = substr(rest, 2, pos - 1)
            else arg1 = substr(rest, 2)
          } else {
            # Cut before ASCII whitespace or UTF-8 CJK punctuation (，。；：？！（）【】、)
            sub(/[ \t\r\n].*$/, "", rest)
            sub(/(\357\274\214|\343\200\202|\357\274\233|\357\274\232|\343\200\201|\357\274\237|\357\274\201|\357\274\210|\357\274\211|\343\200\220|\343\200\221).*$/, "", rest)
            arg1 = rest
          }
        }
        gsub(/\t/, " ", raw_rest)
        print role "\t" arg1 "\t" raw_rest
      }
    }
  ')
  if [ -n "$__sr_res" ]; then
    IFS='	' read -r slash_role slash_first_arg slash_rest <<EOF
$__sr_res
EOF
  fi
}

parse_slash_role_prompt() {
  parse_slash_role_prompt_text "$prompt_text"
}

is_gated_scrum_skill() {
  case $1 in
    ideo-scrum:master | ideo-scrum:developer | ideo-scrum:supporter | \
    ideo-scrum:scrum-kernel | ideo-scrum:sprint-kernel)
      return 0 ;;
    *) return 1 ;;
  esac
}

extract_first_token() {
  printf '%s' "$1" | LC_ALL=C awk '
    { buf = (NR == 1 ? $0 : buf " " $0) }
    END {
      sub(/^[ \t\r\n]+/, "", buf)
      sub(/[ \t\r\n]+$/, "", buf)
      if (buf == "") exit 0
      q = substr(buf, 1, 1)
      if (q == "\"" || q == "'\''") {
        pos = index(substr(buf, 2), q)
        if (pos > 0) { print substr(buf, 2, pos - 1); exit 0 }
      }
      if (match(buf, /^[^ \t\r\n]+/)) {
        tok = substr(buf, 1, RLENGTH)
        sub(/(\357\274\214|\343\200\202|\357\274\233|\357\274\232|\343\200\201|\357\274\237|\357\274\201|\357\274\210|\357\274\211|\343\200\220|\343\200\221).*$/, "", tok)
        print tok
      }
    }
  '
}

# Emit deduplicated candidate word prefixes of $1 in strictly descending length order (full clause, then 4..1 words).
list_arg_prefixes_desc() {
  printf '%s' "$1" | LC_ALL=C awk '
    function cut_cjk(s) {
      sub(/(\357\274\214|\343\200\202|\357\274\233|\357\274\232|\343\200\201|\357\274\237|\357\274\201|\357\274\210|\357\274\211|\343\200\220|\343\200\221).*$/, "", s)
      sub(/^[ \t]+/, "", s)
      sub(/[ \t]+$/, "", s)
      return s
    }
    { buf = (NR == 1 ? $0 : buf " " $0) }
    END {
      sub(/^[ \t\r\n]+/, "", buf)
      sub(/[ \t\r\n]+$/, "", buf)
      if (buf == "") exit 0
      q = substr(buf, 1, 1)
      if (q == "\"" || q == "'\''") {
        pos = index(substr(buf, 2), q)
        if (pos > 0) qval = substr(buf, 2, pos - 1)
        else qval = substr(buf, 2)
        sub(/^[ \t]+/, "", qval); sub(/[ \t]+$/, "", qval)
        if (qval != "") print qval
        exit 0
      }
      cfull = cut_cjk(buf)
      if (cfull != "") {
        seen[cfull] = 1
        out[++m] = cfull
      }
      nw = split(cfull != "" ? cfull : buf, w, /[ \t]+/)
      maxk = (nw < 4 ? nw : 4)
      for (k = maxk; k >= 1; k--) {
        p = w[1]
        for (j = 2; j <= k; j++) p = p " " w[j]
        p = cut_cjk(p)
        if (p != "" && !(p in seen)) {
          seen[p] = 1
          out[++m] = p
        }
      }
      for (i = 1; i <= m; i++) print out[i]
    }
  '
}

# Tight path-switch suspicion predicate for mode=multi locked sessions (R-09):
# Returns 0 ONLY when $2 looks like a deliberate path switch / traversal rather than natural-language prose
# (never false-fires on "看下Why/What", "CI/CD挂了", "/compact刚跑完", "Q: 待办").
is_suspicious_path_token() {
  __sroot=$1 __stok=$2
  [ -n "$__stok" ] || return 1
  case $__stok in
    .. | ../* | ..\\* | */.. | *\\.. | */../* | *\\..\\* | */..\\* | *\\../*)
      return 0 ;;
    . | ./ | .\\ | ./* | .\\* | [A-Za-z]:/* | [A-Za-z]:\\* | //* | \\\\*)
      return 0 ;;
  esac
  # Pure-ASCII multi-segment POSIX absolute path (e.g. /etc/passwd), distinct from "/compact刚跑完"
  case $__stok in
    /*/*)
      if printf '%s' "$__stok" | LC_ALL=C awk '{ exit ($0 ~ /^\/[A-Za-z0-9._\/-]+$/ ? 0 : 1) }'; then
        return 0
      fi
      return 1
      ;;
    /*)
      return 1 ;;
  esac
  # Reject non-drive colons (e.g. "Q:") and non-path wildcards/operators
  case $__stok in
    *:* | *\?* | *\** | *\<* | *\>* | *\|*)
      return 1 ;;
  esac
  __sclean=$(printf '%s' "$__stok" | LC_ALL=C awk '{
    gsub(/\\/, "/")
    while (substr($0, 1, 2) == "./") $0 = substr($0, 3)
    while (length($0) > 1 && substr($0, length($0), 1) == "/") $0 = substr($0, 1, length($0) - 1)
    print $0
  }')
  [ -n "$__sclean" ] || return 1
  __sseg1=${__sclean%%/*}
  [ -n "$__sseg1" ] || return 1
  if [ -d "$__sroot/$__sseg1" ] || [ -L "$__sroot/$__sseg1" ]; then
    return 0
  fi
  return 1
}

# Check whether raw argument string $1 attempts to switch tracks when already locked (O(depth), zero BFS).
# Uses $checkout_root, $locked_track, $locked_mode. Returns 0 to allow, 1 to block/deny (setting __switch_target).
check_locked_arg_switch() {
  __cla_raw=$1
  __switch_target=
  [ -n "$__cla_raw" ] || return 0
  __cla_trim=$(printf '%s' "$__cla_raw" | LC_ALL=C awk '{ s = (NR == 1 ? $0 : s " " $0) } END { sub(/^[ \t\r\n]+/, "", s); sub(/[ \t\r\n]+$/, "", s); print s }')
  [ -n "$__cla_trim" ] || return 0

  # Leading quoted span is atomic (never split internal spaces).
  case $__cla_trim in
    \"* | \'*)
      __qspan=$(extract_first_token "$__cla_trim")
      [ -n "$__qspan" ] || return 0
      if normalize_track_arg "$__qspan"; then
        if [ "$__norm_track" = "$locked_track" ]; then
          return 0
        fi
        if is_locked_track_valid "$checkout_root" "$__norm_track"; then
          __switch_target=$__qspan
          return 1
        fi
        if [ "$locked_mode" = "multi" ] && [ "$__norm_track" != "." ] && { [ -d "$checkout_root/$__norm_track" ] || [ -L "$checkout_root/$__norm_track" ]; }; then
          __switch_target=$__qspan
          return 1
        fi
      fi
      if [ "$locked_mode" = "multi" ] && is_suspicious_path_token "$checkout_root" "$__qspan"; then
        __switch_target=$__qspan
        return 1
      fi
      return 0
      ;;
  esac

  __prefixes=$(list_arg_prefixes_desc "$__cla_trim")
  while IFS= read -r __cand; do
    [ -n "$__cand" ] || continue
    if normalize_track_arg "$__cand"; then
      if [ "$__norm_track" = "$locked_track" ]; then
        return 0
      fi
      if is_locked_track_valid "$checkout_root" "$__norm_track"; then
        __switch_target=$__cand
        return 1
      fi
      if [ "$locked_mode" = "multi" ] && [ "$__norm_track" != "." ] && { [ -d "$checkout_root/$__norm_track" ] || [ -L "$checkout_root/$__norm_track" ]; }; then
        __switch_target=$__cand
        return 1
      fi
    fi
  done <<EOF
$__prefixes
EOF

  # mode=single allows arbitrary natural-language args unless an actual eligible non-root track was named above.
  if [ "$locked_mode" = "single" ]; then
    return 0
  fi

  __tok1=$(extract_first_token "$__cla_trim")
  if [ -n "$__tok1" ] && is_suspicious_path_token "$checkout_root" "$__tok1"; then
    __switch_target=$__tok1
    return 1
  fi
  return 0
}

# Match unlocked slash command remainder ($slash_rest / $slash_first_arg) against $discovered_tracks
# using longest-prefix matching so unquoted spaced tracks ("/ideo-scrum:master packages/Product A start") resolve cleanly.
resolve_unlocked_slash_arg() {
  __matched_slash_arg=$slash_first_arg
  [ -n "$slash_rest" ] || return 0
  case $slash_rest in
    \"* | \'*)
      __matched_slash_arg=$slash_first_arg
      return 0
      ;;
  esac
  if [ -n "$discovered_tracks" ]; then
    __best_dt=$(printf '%s\n' "$discovered_tracks" | TRACK_REST="$slash_rest" LC_ALL=C awk '
      BEGIN {
        rest = ENVIRON["TRACK_REST"]
        gsub(/\\/, "/", rest)
        while (substr(rest, 1, 2) == "./") rest = substr(rest, 3)
        best = ""
        best_len = 0
      }
      {
        dt = $0
        if (dt == "") next
        dlen = length(dt)
        if (substr(rest, 1, dlen) == dt) {
          tail = substr(rest, dlen + 1)
          ok = 0
          if (tail == "" || tail ~ /^[ \t\r\n]/ || tail ~ /^\/([ \t\r\n]|$)/ || tail ~ /^\/scrum(\/|[ \t\r\n]|$)/) ok = 1
          else if (tail ~ /^(\357\274\214|\343\200\202|\357\274\233|\357\274\232|\343\200\201|\357\274\237|\357\274\201|\357\274\210|\357\274\211|\343\200\220|\343\200\221)/) ok = 1
          if (ok && dlen > best_len) {
            best = dt
            best_len = dlen
          }
        }
      }
      END {
        if (best != "") print best
      }
    ')
    if [ -n "$__best_dt" ]; then
      __matched_slash_arg=$__best_dt
      return 0
    fi
  fi
  __spref=$(list_arg_prefixes_desc "$slash_rest")
  while IFS= read -r __scand; do
    [ -n "$__scand" ] || continue
    if normalize_track_arg "$__scand" && is_track_eligible_now "$checkout_root" "$__norm_track"; then
      __matched_slash_arg=$__scand
      return 0
    fi
    if is_uninitialized_safe_dir "$checkout_root" "$__scand"; then
      __matched_slash_arg=$__scand
      return 0
    fi
  done <<EOF
$__spref
EOF
}

# Resolve a Skill args string into __skill_arg: supports unquoted paths with spaces ("packages/Product A")
# via longest-prefix matching as well as quoted spans or leading token + prose.
resolve_skill_arg() {
  __rsa_raw=$1
  __skill_arg=
  [ -n "$__rsa_raw" ] || return 0
  __rsa_trim=$(printf '%s' "$__rsa_raw" | LC_ALL=C awk '{ s = (NR == 1 ? $0 : s " " $0) } END { sub(/^[ \t\r\n]+/, "", s); sub(/[ \t\r\n]+$/, "", s); print s }')
  [ -n "$__rsa_trim" ] || return 0
  case $__rsa_trim in
    \"* | \'*)
      __skill_arg=$(extract_first_token "$__rsa_trim")
      return 0
      ;;
  esac
  __rpref=$(list_arg_prefixes_desc "$__rsa_trim")
  while IFS= read -r __rcand; do
    [ -n "$__rcand" ] || continue
    if normalize_track_arg "$__rcand" && is_track_eligible_now "$checkout_root" "$__norm_track"; then
      __skill_arg=$__rcand
      return 0
    fi
  done <<EOF
$__rpref
EOF
  while IFS= read -r __rcand; do
    [ -n "$__rcand" ] || continue
    if is_uninitialized_safe_dir "$checkout_root" "$__rcand"; then
      __skill_arg=$__rcand
      return 0
    fi
  done <<EOF
$__rpref
EOF
  __skill_arg=$(extract_first_token "$__rsa_trim")
}

# Check whether raw Skill args $1 explicitly looks like a non-root track path candidate (R-07).
has_explicit_nonroot_skill_arg() {
  __hea_raw=$1
  [ -n "$__hea_raw" ] || return 1
  __hea_trim=$(printf '%s' "$__hea_raw" | LC_ALL=C awk '{ s = (NR == 1 ? $0 : s " " $0) } END { sub(/^[ \t\r\n]+/, "", s); sub(/[ \t\r\n]+$/, "", s); print s }')
  [ -n "$__hea_trim" ] || return 1
  if normalize_track_arg "$__hea_trim" && [ "$__norm_track" = "." ]; then
    return 1
  fi
  __hea_tok1=$(extract_first_token "$__hea_trim")
  [ -n "$__hea_tok1" ] || return 1
  if normalize_track_arg "$__hea_tok1" && [ "$__norm_track" = "." ]; then
    return 1
  fi
  case $__hea_trim in
    \"* | \'*)
      return 0 ;;
  esac
  if is_suspicious_path_token "$checkout_root" "$__hea_tok1"; then
    return 0
  fi
  case $__hea_tok1 in
    */* | *\\*)
      return 0 ;;
  esac
  # Pure ASCII path/directory candidate (including spaced directory names like "Product A" after vanish)
  if printf '%s' "$__hea_trim" | LC_ALL=C awk '{ exit ($0 ~ /^[A-Za-z0-9._ \/-]+$/ ? 0 : 1) }'; then
    return 0
  fi
  # Single-segment whitespace-free Unicode directory candidate (e.g. "产品甲" after vanish — R-15c)
  case $__hea_trim in
    *' '* | *'	'* | *:* | *\?* | *\** | *\<* | *\>* | *\|*) ;;
    *)
      if [ "$__hea_trim" = "$__hea_tok1" ]; then
        return 0
      fi
      ;;
  esac
  return 1
}

# Extract all "Active Scrum track:" directives in text $1 as tab-separated "clause<TAB>first_token" lines.
# Supports Markdown bold/italic/code around key or value (**Active Scrum track**: **plugins/sensor**),
# trailing English sentence period on non-dot values (plugins/sensor., none., preserving . and rejecting ..),
# unquoted parenthetical suffixes (packages/Product A (Developer)), quoted paths, and CJK delimiters with exact cursor advance.
extract_active_track_directives() {
  printf '%s' "$1" | LC_ALL=C awk '
    function trim_ws(s) {
      sub(/^[ \t]+/, "", s)
      sub(/[ \t]+$/, "", s)
      return s
    }
    function strip_md_wrap(s) {
      s = trim_ws(s)
      sub(/^\*+/, "", s)
      sub(/\*+$/, "", s)
      s = trim_ws(s)
      while (length(s) > 2 && substr(s, 1, 1) == "_" && substr(s, length(s), 1) == "_") {
        s = trim_ws(substr(s, 2, length(s) - 2))
      }
      return s
    }
    function clean_val(s,    prev) {
      s = strip_md_wrap(s)
      # Strip trailing English sentence period only when length > 1 and char before "." is not ".", "/", or "\\"
      while (length(s) > 1 && substr(s, length(s), 1) == ".") {
        prev = substr(s, length(s) - 1, 1)
        if (prev == "." || prev == "/" || prev == "\\") break
        s = strip_md_wrap(substr(s, 1, length(s) - 1))
      }
      return s
    }
    {
      line = $0
      gsub(/\r/, "", line)
      while (match(line, /[*_`]*Active Scrum track[*_`]*[ \t]*:[ \t]*/)) {
        rest = substr(line, RSTART + RLENGTH)
        sub(/^\*+[ \t]*/, "", rest)
        if (rest == "") { print "<EMPTY>\t<EMPTY>"; line = ""; break }
        q = substr(rest, 1, 1)
        if (q == "\"" || q == "'\''" || q == "`") {
          tail = substr(rest, 2)
          pos = index(tail, q)
          if (pos > 0) {
            qval = clean_val(substr(tail, 1, pos - 1))
            line = substr(tail, pos + 1)
          } else {
            qval = clean_val(tail)
            line = ""
          }
          if (qval != "") print qval "\t" qval
          else print "<EMPTY>\t<EMPTY>"
          continue
        }
        cut_pos = 0
        cut_len = 0
        if (match(rest, /[,;\])([*"`'\'']/)) {
          cut_pos = RSTART
          cut_len = RLENGTH
        }
        if (match(rest, /(\357\274\211|\343\200\221|\357\274\233|\357\274\214|\343\200\202|\343\200\201|\357\274\210|\343\200\220|\357\274\232|\357\274\237|\357\274\201)/)) {
          if (cut_pos == 0 || RSTART < cut_pos) {
            cut_pos = RSTART
            cut_len = RLENGTH
          }
        }
        if (cut_pos > 0) {
          clause = substr(rest, 1, cut_pos - 1)
          line = substr(rest, cut_pos + cut_len)
        } else {
          clause = rest
          line = ""
        }
        if (length(clause) > 1 && match(substr(clause, 2), /[*_`]*Active Scrum track[*_`]*[ \t]*:/)) {
          spos = RSTART
          line = substr(clause, spos + 1) line
          clause = substr(clause, 1, spos)
        }
        clause = clean_val(clause)
        tok1 = clause
        sub(/[ \t].*$/, "", tok1)
        tok1 = clean_val(tok1)
        if (clause != "" || tok1 != "") print clause "\t" tok1
        else print "<EMPTY>\t<EMPTY>"
      }
    }
  '
}

# R-10: Verify that if ti_prompt starts with /ideo-scrum:(master|developer|supporter), it explicitly passes $locked_track
# so the newly spawned child session does not self-block on turn 0. Sets __child_slash_role on violation (return 1).
check_child_prompt_leading_slash() {
  __child_slash_role=
  [ -n "$ti_prompt" ] || return 0
  parse_slash_role_prompt_text "$ti_prompt"
  [ -n "$slash_role" ] || return 0
  __child_slash_role=$slash_role
  if [ -z "$slash_rest" ]; then
    return 1
  fi
  case $slash_rest in
    \"* | \'*)
      if normalize_track_arg "$slash_first_arg" && [ "$__norm_track" = "$locked_track" ]; then
        return 0
      fi
      return 1
      ;;
  esac
  __cpref=$(list_arg_prefixes_desc "$slash_rest")
  while IFS= read -r __ccand; do
    [ -n "$__ccand" ] || continue
    if normalize_track_arg "$__ccand"; then
      if [ "$__norm_track" = "$locked_track" ]; then
        return 0
      fi
      if is_locked_track_valid "$checkout_root" "$__norm_track" || { [ "$__norm_track" != "." ] && [ -d "$checkout_root/$__norm_track" ]; }; then
        return 1
      fi
    fi
  done <<EOF
$__cpref
EOF
  return 1
}

# ---------- live checkout, implicit single-root lock, & missing-track warning ----------

# R-02: Prefer non-empty existing $hook_cwd over $PWD and $CLAUDE_PROJECT_DIR; hard-stop on broken/symlinked .git.
resolve_live_repo() {
  in_git=0
  checkout_root=
  common_git_dir=
  __start_dir=
  if [ -n "$hook_cwd" ]; then
    norm_dir "$hook_cwd"
    if [ -n "$__path" ] && [ -d "$__path" ]; then
      __start_dir=$__path
    fi
  fi
  if [ -z "$__start_dir" ] || [ ! -d "$__start_dir" ]; then
    __start_dir=${PWD:-}
  fi
  if [ -z "$__start_dir" ] || [ ! -d "$__start_dir" ]; then
    __start_dir=${CLAUDE_PROJECT_DIR:-}
  fi
  resolve_git_context "$__start_dir"
  __git_rc=$?
  if [ "$__git_rc" -eq 0 ]; then
    return 0
  fi
  # __git_rc == 1 means an invalid/corrupted/symlinked .git boundary was hit: never fall back to non-git find_root_set!
  if [ "$__git_rc" -eq 1 ]; then
    in_git=0
    checkout_root=
    common_git_dir=
    return 1
  fi
  # Non-git fallback (only when no .git boundary exists anywhere above start_dir):
  in_git=0
  checkout_root=
  common_git_dir=
  find_root_set "$__start_dir"
  __fr_rc=$?
  if [ "$__fr_rc" -eq 0 ]; then
    checkout_root=$__root
    return 0
  elif [ "$__fr_rc" -eq 2 ] && find_root_set "${CLAUDE_PROJECT_DIR:-}"; then
    checkout_root=$__root
    return 0
  fi
  return 1
}

locked_track_unavailable_msg() {
  printf '%s' "当前会话已锁定 Scrum 轨道：$1，但该轨道在当前检出中不可用（缺失 $1/scrum/ProductBacklog.md、.git 边界异常或路径不合规）。已按硬不变量拒绝静默回退到仓根或其他产品；请切回包含该轨道的有效检出或使用 /clear 重置会话。"
}

corrupt_track_lock_msg() {
  printf '%s' "警告：仓外轨道锁文件损坏、非法或并发写入未完成（${session:-unknown}.track），已按硬不变量拒绝静默回退仓根或继续执行；请修复状态目录或使用 /clear 重置会话。"
}

# R-03 & R-15d: Unified implicit mode=single lock persistence across SessionStart, UserPromptSubmit, PreToolUse, and PostToolUse.
# Returns 0 when safe to proceed on single-root ".", 1 when an error/conflict response has been emitted.
persist_single_root_lock() {
  __ps_ev=$1
  if [ -z "$session" ]; then
    case $__ps_ev in
      PreToolUse)
        emit_json_pretool_deny "未能取得有效 session_id，无法持久化写入单根轨道锁，已按硬不变量中止执行。"
        return 1 ;;
      PostToolUse)
        emit_json_posttool_reject "警告：未能取得有效 session_id，无法持久化写入单根轨道锁，当前会话未锁轨。"
        return 1 ;;
      UserPromptSubmit)
        parse_slash_role_prompt
        if [ -n "$slash_role" ]; then
          emit_json_user_block "未能取得有效 session_id，无法持久化写入单根轨道锁，已按硬不变量中止执行。"
          return 1
        fi
        return 0 ;;
      *)
        return 0 ;;
    esac
  fi

  __trec="common_git_dir=$common_git_dir${nl}product_root=.${nl}mode=single"
  create_track_lock_once "$state_dir/$session.track" "$__trec"
  __ps_rc=$?
  if [ "$__ps_rc" -eq 0 ]; then
    return 0
  fi
  if [ "$__ps_rc" -eq 2 ]; then
    if read_track_lock; then
      if [ "$locked_git" != "$common_git_dir" ]; then
        __ps_msg=$(locked_track_unavailable_msg "$locked_track")
      elif [ "$locked_track" = "." ] && [ "$locked_mode" = "single" ]; then
        return 0
      else
        __ps_msg="并发锁轨冲突：本会话已被先写者锁定至 $locked_track（mode=$locked_mode），拒绝按单根 . 处理。"
      fi
    else
      __ps_msg="轨道锁文件损坏或并发写入未完成（$session.track），已按硬不变量拒绝静默回退单根。"
    fi
  else
    __ps_msg="无法持久化写入仓外轨道锁文件，已按硬不变量拒绝宣告锁轨（请检查状态目录权限）。"
  fi

  case $__ps_ev in
    SessionStart)
      append_out "警告：$__ps_msg"
      ;;
    UserPromptSubmit)
      parse_slash_role_prompt
      if [ -n "$slash_role" ]; then
        emit_json_user_block "$__ps_msg"
      else
        append_out "警告：$__ps_msg"
      fi
      ;;
    PreToolUse)
      emit_json_pretool_deny "$__ps_msg"
      ;;
    PostToolUse)
      emit_json_posttool_reject "警告：$__ps_msg"
      ;;
  esac
  return 1
}
