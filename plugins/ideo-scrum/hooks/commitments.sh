#!/bin/sh
# IDEO-Scrum: put the commitments written in this project's logs (Product, Product Goal, section 1.3 DoD
# guardrails, the open Sprint Goal, and section 1.2 Sprint Risks) into Claude's context, enforce single-session
# Scrum track locking across multi-product Git monorepos and worktrees, and on SessionStart(compact) remind
# active roles (detected from transcript_path) to verify and reload only missing or truncated core skills.
#
# Runs on SessionStart, UserPromptSubmit, PreToolUse(Skill|start_session), PostToolUse(Skill), and SubagentStart:
#   - single-root repositories take a zero-overhead fast path with byte-for-byte identical commitment output;
#   - multi-product repositories emit neutral Product cards on SessionStart and lock one track per session in
#     out-of-repo state ($CLAUDE_PLUGIN_DATA/ideo-scrum-commitments/*.track and *.fp);
#   - switch off commitments and multi-track guards with IDEO_SCRUM_COMMITMENTS=off (compact role check stays).
#
# Pure POSIX sh + LC_ALL=C awk (zero `find`, LF-only); prints nothing on unexpected error and always exits 0.

# ---------- path normalization ----------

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

norm_file() {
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
}

# Canonicalize a directory path for durable comparison (probing pwd -W directly avoids MSYS2 /tmp mount
# alias drift on Windows/MSYS2 even under minimal env -i without OS/MSYSTEM, while POSIX sh falls back to pwd -P).
canon_dir_key() {
  __cd_in=$1
  norm_dir "$__cd_in"
  __cd_w=$(cd "$__path" 2>/dev/null && pwd -W 2>/dev/null)
  if [ -n "$__cd_w" ]; then
    __cd_abs=$__cd_w
    __cd_key=$(printf '%s' "$__cd_abs" | LC_ALL=C awk '{ print tolower($0) }')
  elif [ "${OS:-}" = "Windows_NT" ] || [ -n "${MSYSTEM:-}" ]; then
    __cd_abs=$(cd "$__path" 2>/dev/null && pwd -P) || return 1
    __cd_key=$(printf '%s' "$__cd_abs" | LC_ALL=C awk '{ print tolower($0) }')
  else
    __cd_abs=$(cd "$__path" 2>/dev/null && pwd -P) || return 1
    __cd_key=$__cd_abs
  fi
  return 0
}

# Legacy upward search for non-git fallback (unchanged semantics).
find_root_set() {
  [ -n "$1" ] || return 2
  norm_dir "$1"
  d=$__path
  [ -n "$d" ] && [ -d "$d" ] || return 2
  i=0
  while [ -n "$d" ] && [ "$i" -lt 64 ]; do
    __base=$d
    case $__base in
      /) __base= ;;
      [A-Za-z]:/) __base=${__base%/} ;;
    esac
    if [ -d "$__base/scrum" ] && [ ! -L "$__base/scrum" ] && [ ! -e "$__base/scrum/.git" ] && [ ! -L "$__base/scrum/.git" ] && [ -f "$__base/scrum/ProductBacklog.md" ] && [ ! -L "$__base/scrum/ProductBacklog.md" ]; then
      __root=$__base
      return 0
    fi
    if [ -e "$__base/.git" ] || [ -L "$__base/.git" ] || [ -e "$__base/scrum/.git" ] || [ -L "$__base/scrum/.git" ]; then
      return 1
    fi
    case $d in
      / | [A-Za-z]: | [A-Za-z]:/) return 1 ;;
      */*)
        p=${d%/*}
        case $p in
          '') p=/ ;;
          [A-Za-z]:) p=$p/ ;;
        esac
        ;;
      *) p=. ;;
    esac
    [ "$p" = "$d" ] && return 1
    d=$p
    i=$((i + 1))
  done
  return 1
}

# Pure POSIX sh resolution of live checkout_root and canonical common_git_dir.
# Handles standard repos (.git directory) and worktrees/submodules (.git file with gitdir + optional commondir).
resolve_git_context() {
  in_git=0
  checkout_root=
  common_git_dir=
  [ -n "$1" ] || return 2
  norm_dir "$1"
  d=$__path
  [ -n "$d" ] && [ -d "$d" ] || return 2
  d=$(cd "$d" 2>/dev/null && pwd -P) || return 2
  i=0
  while [ -n "$d" ] && [ "$i" -lt 64 ]; do
    __base=$d
    case $__base in
      /) __base= ;;
      [A-Za-z]:/) __base=${__base%/} ;;
    esac
    if [ -d "$__base/.git" ] && [ ! -L "$__base/.git" ]; then
      checkout_root=$d
      canon_dir_key "$__base/.git" || return 1
      common_git_dir=$__cd_key
      in_git=1
      return 0
    fi
    if [ -f "$__base/.git" ] && [ ! -L "$__base/.git" ] && [ -r "$__base/.git" ]; then
      IFS= read -r __gline < "$__base/.git" || __gline=
      __gline=$(printf '%s' "$__gline" | LC_ALL=C awk '{ gsub(/\r/, ""); print }')
      case $__gline in
        'gitdir: '*)
          __gd=${__gline#gitdir: }
          norm_dir "$__gd"
          __gd=$__path
          case $__gd in
            /* | [A-Za-z]:/*) __gd_full=$__gd ;;
            *) __gd_full=$__base/$__gd ;;
          esac
          __gd_abs=$(cd "$__gd_full" 2>/dev/null && pwd -P) || return 1
          if [ -f "$__gd_abs/commondir" ] && [ ! -L "$__gd_abs/commondir" ] && [ -r "$__gd_abs/commondir" ]; then
            IFS= read -r __crel < "$__gd_abs/commondir" || __crel=
            __crel=$(printf '%s' "$__crel" | LC_ALL=C awk '{ gsub(/\r/, ""); print }')
            norm_dir "$__crel"
            __crel=$__path
            case $__crel in
              /* | [A-Za-z]:/*) __cd_full=$__crel ;;
              *) __cd_full=$__gd_abs/$__crel ;;
            esac
            canon_dir_key "$__cd_full" || return 1
            common_git_dir=$__cd_key
          else
            canon_dir_key "$__gd_abs" || return 1
            common_git_dir=$__cd_key
          fi
          checkout_root=$d
          in_git=1
          return 0
          ;;
        *)
          return 1
          ;;
      esac
    fi
    if [ -e "$__base/.git" ] || [ -L "$__base/.git" ]; then
      return 1
    fi
    case $d in
      / | [A-Za-z]: | [A-Za-z]:/) return 3 ;;
      */*)
        p=${d%/*}
        case $p in
          '') p=/ ;;
          [A-Za-z]:) p=$p/ ;;
        esac
        ;;
      *) p=. ;;
    esac
    [ "$p" = "$d" ] && return 3
    d=$p
    i=$((i + 1))
  done
  return 3
}

# ---------- JSON helpers (LC_ALL=C awk) ----------

json_escape() {
  printf '%s' "$1" | LC_ALL=C awk '
    BEGIN {
      for (k = 0; k < 32; k++) ctrl[sprintf("%c", k)] = sprintf("\\u%04x", k)
      ctrl["\b"] = "\\b"
      ctrl["\f"] = "\\f"
      ctrl["\n"] = "\\n"
      ctrl["\r"] = "\\r"
      ctrl["\t"] = "\\t"
    }
    {
      buf = (NR == 1 ? $0 : buf "\n" $0)
    }
    END {
      n = length(buf)
      out = ""
      for (i = 1; i <= n; i++) {
        c = substr(buf, i, 1)
        if (c == "\\") out = out "\\\\"
        else if (c == "\"") out = out "\\\""
        else if (c in ctrl) out = out ctrl[c]
        else out = out c
      }
      printf "%s", out
    }
  '
}

# Decode depth-1 and depth-2 (tool_input.*) hook JSON fields from $raw_stdin.
parse_hook_json() {
  event= session= source= transcript_path= hook_cwd= tool_name= agent_id= agent_type=
  prompt_text= ti_skill= ti_args= ti_prompt= ti_background= ti_initiation=
  __parsed=$(printf '%s' "$raw_stdin" | LC_ALL=C awk '
    function is_top_scalar(k) {
      return (k == "hook_event_name" || k == "session_id" || k == "source" || k == "transcript_path" || k == "cwd" || k == "tool_name" || k == "agent_id" || k == "agent_type")
    }
    function is_top_multi(k) {
      return (k == "prompt")
    }
    function is_ti_scalar(k) {
      return (k == "skill" || k == "args" || k == "initiation")
    }
    function is_ti_multi(k) {
      return (k == "prompt" || k == "background")
    }
    function emit_multi(name, val,    n, idx, parts) {
      print name "\t!"
      gsub(/\r/, "", val)
      n = split(val, parts, "\n")
      for (idx = 1; idx <= n; idx++) {
        print name "\t+" parts[idx]
      }
    }
    function hex4(s,    v, k, ch, d) {
      if (length(s) != 4) return -1
      v = 0
      for (k = 1; k <= 4; k++) {
        ch = substr(s, k, 1)
        if (ch == "") return -1
        d = index("0123456789abcdef", ch) - 1
        if (d < 0) return -1
        v = v * 16 + d
      }
      return v
    }
    function cp_utf8(cp) {
      if (cp >= 32 && cp < 127) return sprintf("%c", cp)
      if (cp < 128) return "?"
      if (cp < 2048) return sprintf("%c%c", 192 + int(cp / 64), 128 + (cp % 64))
      if (cp < 65536) return sprintf("%c%c%c", 224 + int(cp / 4096), 128 + (int(cp / 64) % 64), 128 + (cp % 64))
      return sprintf("%c%c%c%c", 240 + int(cp / 262144), 128 + (int(cp / 4096) % 64), 128 + (int(cp / 64) % 64), 128 + (cp % 64))
    }
    { buf = (NR == 1 ? $0 : buf "\n" $0) }
    END {
      n = length(buf); depth = 0; in_str = 0; esc = 0
      mode = ""; key = ""; in_ti = 0; ti_mode = ""; ti_key = ""; cur = ""
      for (i = 1; i <= n; i++) {
        c = substr(buf, i, 1)
        if (in_str) {
          want = ((depth == 1 && (mode == "key" || (mode == "val_str" && (is_top_scalar(key) || is_top_multi(key))))) || (in_ti && depth == 2 && (ti_mode == "key" || (ti_mode == "val_str" && (is_ti_scalar(ti_key) || is_ti_multi(ti_key))))))
          if (esc) {
            if (want) {
              if (c == "\"" || c == "\\" || c == "/") cur = cur c
              else if (c == "n") cur = cur "\n"
              else if (c == "r") cur = cur "\r"
              else if (c == "t") cur = cur "\t"
              else if (c == "b" || c == "f") cur = cur " "
              else if (c == "u") {
                cp = hex4(tolower(substr(buf, i + 1, 4)))
                if (cp >= 0) {
                  i += 4
                  if (cp >= 55296 && cp <= 56319 && substr(buf, i + 1, 2) == "\\u") {
                    lo_cp = hex4(tolower(substr(buf, i + 3, 4)))
                    if (lo_cp >= 56320 && lo_cp <= 57343) {
                      cp = 65536 + (cp - 55296) * 1024 + (lo_cp - 56320)
                      i += 6
                      cur = cur cp_utf8(cp)
                    } else cur = cur "?"
                  } else if (cp >= 55296 && cp <= 57343) {
                    cur = cur "?"
                  } else {
                    cur = cur cp_utf8(cp)
                  }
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
              key = cur; mode = "colon"
            } else if (depth == 1 && mode == "val_str") {
              if (is_top_scalar(key)) {
                gsub(/[\t\r\n]/, "?", cur)
                print key "\t=" cur
              } else if (is_top_multi(key)) {
                emit_multi(key, cur)
              } else if (key == "tool_input") {
                print "tool_input.skill\t!"
                print "tool_input.args\t!"
                print "tool_input.prompt\t!"
                print "tool_input.background\t!"
                print "tool_input.initiation\t!"
              }
              mode = "after"
            } else if (in_ti && depth == 2 && ti_mode == "key") {
              ti_key = cur; ti_mode = "colon"
            } else if (in_ti && depth == 2 && ti_mode == "val_str") {
              if (is_ti_scalar(ti_key)) {
                if (ti_key == "args") gsub(/[\t\r\n]/, " ", cur)
                else gsub(/[\t\r\n]/, "?", cur)
                print "tool_input." ti_key "\t=" cur
              } else if (is_ti_multi(ti_key)) {
                emit_multi("tool_input." ti_key, cur)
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
          in_str = 1; cur = ""
          if (depth == 1 && mode == "val") mode = "val_str"
          else if (depth == 1 && mode != "key") mode = "other"
          else if (in_ti && depth == 2 && ti_mode == "val") ti_mode = "val_str"
          else if (in_ti && depth == 2 && ti_mode != "key") ti_mode = "other"
          continue
        }
        if (c == "{") {
          if (depth == 1 && mode == "val") {
            if (key == "tool_input") {
              in_ti = 1; ti_mode = "key"; ti_key = ""; mode = "after"
              print "tool_input.skill\t!"
              print "tool_input.args\t!"
              print "tool_input.prompt\t!"
              print "tool_input.background\t!"
              print "tool_input.initiation\t!"
            } else {
              if (is_top_scalar(key) || is_top_multi(key)) print key "\t!"
              mode = "other"
            }
          } else if (in_ti && depth == 2 && ti_mode == "val") {
            if (is_ti_scalar(ti_key) || is_ti_multi(ti_key)) print "tool_input." ti_key "\t!"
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
            if (is_top_scalar(key) || is_top_multi(key)) print key "\t!"
            mode = "other"
          } else if (in_ti && depth == 2 && ti_mode == "val") {
            if (is_ti_scalar(ti_key) || is_ti_multi(ti_key)) print "tool_input." ti_key "\t!"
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
            if (is_top_scalar(key) || is_top_multi(key)) print key "\t!"
            mode = "other"
            continue
          }
        } else if (in_ti && depth == 2) {
          if (ti_mode == "colon" && c == ":") { ti_mode = "val"; continue }
          if (c == ",") { ti_mode = "key"; ti_key = ""; continue }
          if (ti_mode == "val") {
            if (is_ti_scalar(ti_key) || is_ti_multi(ti_key)) print "tool_input." ti_key "\t!"
            ti_mode = "other"
            continue
          }
        }
      }
    }
  ')

  __p_started=0 __tip_started=0 __tib_started=0
  while IFS='	' read -r __k __v; do
    case $__k in
      hook_event_name)
        event=
        case $__v in
          =*) __val=${__v#=}
              case $__val in '' | *[!A-Za-z]*) ;; *) event=$__val ;; esac ;;
        esac
        ;;
      session_id)
        session=
        case $__v in
          =*) __val=${__v#=}
              case $__val in
                '' | .* | *[!A-Za-z0-9._-]*) ;;
                *) [ "${#__val}" -le 128 ] && session=$__val ;;
              esac ;;
        esac
        ;;
      source)
        source=
        case $__v in
          =*) __val=${__v#=}
              case $__val in '' | *[!a-z_]*) ;; *) source=$__val ;; esac ;;
        esac
        ;;
      transcript_path)
        transcript_path=
        case $__v in =*) transcript_path=${__v#=} ;; esac
        ;;
      cwd)
        hook_cwd=
        case $__v in =*) hook_cwd=${__v#=} ;; esac
        ;;
      tool_name)
        tool_name=
        case $__v in =*) tool_name=${__v#=} ;; esac
        ;;
      agent_id)
        agent_id=
        case $__v in =*) agent_id=${__v#=} ;; esac
        ;;
      agent_type)
        agent_type=
        case $__v in =*) agent_type=${__v#=} ;; esac
        ;;
      prompt)
        case $__v in
          '!') prompt_text=; __p_started=0 ;;
          +*) __ln=${__v#+}
              if [ "$__p_started" = 0 ]; then prompt_text=$__ln; __p_started=1
              else prompt_text=$prompt_text$nl$__ln; fi ;;
        esac
        ;;
      tool_input.skill)
        ti_skill=
        case $__v in =*) ti_skill=${__v#=} ;; esac
        ;;
      tool_input.args)
        ti_args=
        case $__v in =*) ti_args=${__v#=} ;; esac
        ;;
      tool_input.initiation)
        ti_initiation=
        case $__v in =*) ti_initiation=${__v#=} ;; esac
        ;;
      tool_input.prompt)
        case $__v in
          '!') ti_prompt=; __tip_started=0 ;;
          +*) __ln=${__v#+}
              if [ "$__tip_started" = 0 ]; then ti_prompt=$__ln; __tip_started=1
              else ti_prompt=$ti_prompt$nl$__ln; fi ;;
        esac
        ;;
      tool_input.background)
        case $__v in
          '!') ti_background=; __tib_started=0 ;;
          +*) __ln=${__v#+}
              if [ "$__tib_started" = 0 ]; then ti_background=$__ln; __tib_started=1
              else ti_background=$ti_background$nl$__ln; fi ;;
        esac
        ;;
    esac
  done <<EOF
$__parsed
EOF
}

# ---------- compact role detector (verbatim from production commitments.sh) ----------

# Scan a regular non-symlink Claude Code transcript JSONL file and print the most recently activated
# ideo-scrum role (master, developer, or supporter), or nothing when absent/unreadable/non-role.
detect_transcript_role() {
  [ -n "$1" ] || return 0
  norm_file "$1"
  __tp=$__path
  [ -n "$__tp" ] && [ -f "$__tp" ] && [ ! -L "$__tp" ] && [ -r "$__tp" ] || return 0
  LC_ALL=C awk '
    function hex4(s,    v, k, ch, d) {
      if (length(s) != 4) return -1
      v = 0
      for (k = 1; k <= 4; k++) {
        ch = substr(s, k, 1)
        if (ch == "") return -1
        d = index("0123456789abcdef", ch) - 1
        if (d < 0) return -1
        v = v * 16 + d
      }
      return v
    }
    function cp_utf8(cp) {
      if (cp == 9) return "\t"
      if (cp == 10) return "\n"
      if (cp == 13) return "\r"
      if (cp >= 32 && cp < 127) return sprintf("%c", cp)
      if (cp < 128) return "?"
      if (cp < 2048) return sprintf("%c%c", 192 + int(cp / 64), 128 + (cp % 64))
      if (cp < 65536) return sprintf("%c%c%c", 224 + int(cp / 4096), 128 + (int(cp / 64) % 64), 128 + (cp % 64))
      return sprintf("%c%c%c%c", 240 + int(cp / 262144), 128 + (int(cp / 4096) % 64), 128 + (int(cp / 64) % 64), 128 + (cp % 64))
    }
    function map_role_skill(sk) {
      if (sk == "ideo-scrum:master" || sk == "master") return "master"
      if (sk == "ideo-scrum:developer" || sk == "developer") return "developer"
      if (sk == "ideo-scrum:supporter" || sk == "supporter") return "supporter"
      return ""
    }
    function parse_role_cmd(head, tail, truncated, tail_rolled,    s, pos, saw_msg, cmd, role, rem) {
      s = head
      sub(/^[ \t\r\n]+/, "", s)
      saw_msg = 0
      if (substr(s, 1, 17) == "<command-message>") {
        pos = index(s, "</command-message>")
        if (pos == 0) return ""
        s = substr(s, pos + 18)
        sub(/^[ \t\r\n]+/, "", s)
        saw_msg = 1
      }
      if (substr(s, 1, 14) != "<command-name>") return ""
      pos = index(s, "</command-name>")
      if (pos == 0) return ""
      cmd = substr(s, 15, pos - 15)
      if (cmd == "/ideo-scrum:master") role = "master"
      else if (cmd == "/ideo-scrum:developer") role = "developer"
      else if (cmd == "/ideo-scrum:supporter") role = "supporter"
      else return ""
      s = substr(s, pos + 15)
      sub(/^[ \t\r\n]+/, "", s)
      if (!saw_msg && substr(s, 1, 17) == "<command-message>") {
        pos = index(s, "</command-message>")
        if (pos == 0) return ""
        s = substr(s, pos + 18)
        sub(/^[ \t\r\n]+/, "", s)
      }
      if (!truncated) {
        sub(/[ \t\r\n]+$/, "", s)
        if (s == "") return role
        if (substr(s, 1, 14) == "<command-args>" && length(s) >= 29 && substr(s, length(s) - 14) == "</command-args>") {
          return role
        }
        return ""
      }
      if (substr(s, 1, 14) != "<command-args>") return ""
      rem = tail_rolled ? tail : ((length(head) > 64 ? substr(head, length(head) - 63) : head) tail)
      sub(/[ \t\r\n]+$/, "", rem)
      if (length(rem) >= 15 && substr(rem, length(rem) - 14) == "</command-args>") return role
      return ""
    }
    function append_str_ch(ch) {
      if (want_msg_str) {
        if (!msg_str_bad) {
          if (!msg_started) {
            if (ch !~ /[ \t\r\n]/) {
              if (ch == "<") msg_started = 1
              else msg_str_bad = 1
            }
          }
          if (!msg_str_bad) {
            if (length(msg_head) < 512) {
              msg_head = msg_head ch
            } else {
              msg_trunc = 1
              if (length(msg_tail) >= 128) {
                msg_tail = substr(msg_tail, 65)
                msg_tail_rolled = 1
              }
              msg_tail = msg_tail ch
            }
          }
        }
      } else if (want_cur) {
        if (length(cur) < 4096) cur = cur ch
        else cur_overflow = 1
      }
    }
    function clear_for_non_str(cctx, ckey) {
      if (cctx == "top") {
        if (ckey == "type") top_type = ""
        else if (ckey == "isMeta") top_is_meta = 0
        else if (ckey == "isSidechain") top_is_sidechain = 0
        else if (ckey == "isCompactSummary") top_is_compact_summary = 0
        else if (ckey == "message") { msg_role = ""; line_user_role = ""; line_asst_role = "" }
      } else if (cctx == "msg") {
        if (ckey == "role") msg_role = ""
        else if (ckey == "content") { line_user_role = ""; line_asst_role = "" }
      } else if (cctx == "blk") {
        if (ckey == "type") blk_type = ""
        else if (ckey == "name") blk_name = ""
        else if (ckey == "input") inp_skill = ""
      } else if (cctx == "blk_input") {
        if (ckey == "skill") inp_skill = ""
      }
    }
    {
      sub(/\r$/, "")
      # Stage 1: coarse C-speed substring pre-filter (skips >99.9% of non-candidate lines on multi-MB transcripts).
      # Real CC transcripts do not \uXXXX-escape ASCII tool/command literals.
      if (index($0, "command-name") == 0 && index($0, "\"Skill\"") == 0) next
      if (index($0, "master") == 0 && index($0, "developer") == 0 && index($0, "supporter") == 0) next

      # Stage 2: strict character-level JSON object parser on candidate lines.
      n = length($0)
      depth = 0; in_str = 0; esc = 0; in_prim = 0; prim = ""; done_root = 0; json_err = 0
      top_type = ""; top_is_meta = 0; top_is_sidechain = 0; top_is_compact_summary = 0
      msg_role = ""; line_user_role = ""; line_asst_role = ""
      blk_type = ""; blk_name = ""; inp_skill = ""
      cur = ""; cur_overflow = 0; want_cur = 0; want_msg_str = 0
      msg_head = ""; msg_tail = ""; msg_trunc = 0; msg_tail_rolled = 0; msg_started = 0; msg_str_bad = 0

      for (i = 1; i <= n; i++) {
        c = substr($0, i, 1)
        if (in_str) {
          if (esc) {
            if (c == "\"" || c == "\\" || c == "/") append_str_ch(c)
            else if (c == "n") append_str_ch("\n")
            else if (c == "r") append_str_ch("\r")
            else if (c == "t") append_str_ch("\t")
            else if (c == "b" || c == "f") append_str_ch(" ")
            else if (c == "u") {
              cp = hex4(tolower(substr($0, i + 1, 4)))
              if (cp < 0) { json_err = 1; break }
              i += 4
              if (cp >= 55296 && cp <= 56319) {
                if (substr($0, i + 1, 2) == "\\u") {
                  lo_cp = hex4(tolower(substr($0, i + 3, 4)))
                  if (lo_cp >= 56320 && lo_cp <= 57343) {
                    cp = 65536 + (cp - 55296) * 1024 + (lo_cp - 56320)
                    i += 6
                    append_str_ch(cp_utf8(cp))
                  } else append_str_ch("?")
                } else append_str_ch("?")
              } else if (cp >= 56320 && cp <= 57343) {
                append_str_ch("?")
              } else {
                append_str_ch(cp_utf8(cp))
              }
            } else { json_err = 1; break }
            esc = 0
            continue
          }
          if (c == "\\") { esc = 1; continue }
          if (c == "\"") {
            in_str = 0
            if (mode[depth] == "key_str") {
              key[depth] = (cur_overflow ? "" : cur)
              mode[depth] = "colon"
            } else if (mode[depth] == "val_str") {
              val = (cur_overflow ? "" : cur)
              if (ctx[depth] == "top") {
                if (key[depth] == "type") top_type = val
                else clear_for_non_str("top", key[depth])
              } else if (ctx[depth] == "msg") {
                if (key[depth] == "role") msg_role = val
                else if (key[depth] == "content") {
                  line_user_role = (msg_str_bad ? "" : parse_role_cmd(msg_head, msg_tail, msg_trunc, msg_tail_rolled))
                  line_asst_role = ""
                }
              } else if (ctx[depth] == "blk") {
                if (key[depth] == "type") blk_type = val
                else if (key[depth] == "name") blk_name = val
                else clear_for_non_str("blk", key[depth])
              } else if (ctx[depth] == "blk_input") {
                if (key[depth] == "skill") inp_skill = val
              }
              mode[depth] = "comma_or_end"
            }
            cur = ""; cur_overflow = 0; want_cur = 0; want_msg_str = 0
            continue
          }
          append_str_ch(c)
          continue
        }
        if (in_prim) {
          if (c ~ /[ \t\r\n,}\]]/) {
            if (prim != "true" && prim != "false" && prim != "null" && prim !~ /^-?(0|[1-9][0-9]*)(\.[0-9]+)?([eE][+-]?[0-9]+)?$/) {
              json_err = 1; break
            }
            if (ctx[depth] == "top") {
              if (key[depth] == "isMeta") top_is_meta = (prim == "true" ? 1 : 0)
              else if (key[depth] == "isSidechain") top_is_sidechain = (prim == "true" ? 1 : 0)
              else if (key[depth] == "isCompactSummary") top_is_compact_summary = (prim == "true" ? 1 : 0)
              else clear_for_non_str("top", key[depth])
            } else {
              clear_for_non_str(ctx[depth], key[depth])
            }
            in_prim = 0; prim = ""; mode[depth] = "comma_or_end"
          } else {
            if (length(prim) < 64) prim = prim c
            else { json_err = 1; break }
            continue
          }
        }
        if (c ~ /[ \t\r\n]/) continue
        if (done_root) { json_err = 1; break }
        if (c == "{") {
          if (depth == 0) {
            depth = 1; kind[1] = "{"; ctx[1] = "top"; mode[1] = "key_or_end"; key[1] = ""
            continue
          }
          if (!((kind[depth] == "{" && mode[depth] == "val") || (kind[depth] == "[" && (mode[depth] == "val_or_end" || mode[depth] == "val")))) {
            json_err = 1; break
          }
          nctx = "skip"
          if (ctx[depth] == "top" && key[depth] == "message") {
            nctx = "msg"; msg_role = ""; line_user_role = ""; line_asst_role = ""
          } else if (ctx[depth] == "msg_content_arr") {
            nctx = "blk"; blk_type = ""; blk_name = ""; inp_skill = ""
          } else if (ctx[depth] == "blk" && key[depth] == "input") {
            nctx = "blk_input"; inp_skill = ""
          } else if (kind[depth] == "{") {
            clear_for_non_str(ctx[depth], key[depth])
          }
          mode[depth] = "comma_or_end"
          depth++; kind[depth] = "{"; ctx[depth] = nctx; mode[depth] = "key_or_end"; key[depth] = ""
          continue
        }
        if (c == "[") {
          if (depth == 0 || !((kind[depth] == "{" && mode[depth] == "val") || (kind[depth] == "[" && (mode[depth] == "val_or_end" || mode[depth] == "val")))) {
            json_err = 1; break
          }
          nctx = "skip"
          if (ctx[depth] == "msg" && key[depth] == "content") {
            nctx = "msg_content_arr"; line_user_role = ""; line_asst_role = ""
          } else if (kind[depth] == "{") {
            clear_for_non_str(ctx[depth], key[depth])
          }
          mode[depth] = "comma_or_end"
          depth++; kind[depth] = "["; ctx[depth] = nctx; mode[depth] = "val_or_end"; key[depth] = ""
          continue
        }
        if (c == "}") {
          if (depth == 0 || kind[depth] != "{" || (mode[depth] != "key_or_end" && mode[depth] != "comma_or_end")) {
            json_err = 1; break
          }
          if (ctx[depth] == "blk" && blk_type == "tool_use" && blk_name == "Skill") {
            r = map_role_skill(inp_skill)
            if (r != "") line_asst_role = r
          }
          depth--
          if (depth == 0) done_root = 1
          continue
        }
        if (c == "]") {
          if (depth == 0 || kind[depth] != "[" || (mode[depth] != "val_or_end" && mode[depth] != "comma_or_end")) {
            json_err = 1; break
          }
          depth--
          continue
        }
        if (c == ":") {
          if (depth == 0 || kind[depth] != "{" || mode[depth] != "colon") { json_err = 1; break }
          mode[depth] = "val"
          continue
        }
        if (c == ",") {
          if (depth == 0 || mode[depth] != "comma_or_end") { json_err = 1; break }
          if (kind[depth] == "{") { mode[depth] = "key"; key[depth] = "" }
          else mode[depth] = "val"
          continue
        }
        if (c == "\"") {
          if (depth == 0) { json_err = 1; break }
          if (kind[depth] == "{" && (mode[depth] == "key_or_end" || mode[depth] == "key")) {
            in_str = 1; mode[depth] = "key_str"; cur = ""; cur_overflow = 0
            want_cur = (ctx[depth] != "skip"); want_msg_str = 0
            continue
          }
          if ((kind[depth] == "{" && mode[depth] == "val") || (kind[depth] == "[" && (mode[depth] == "val_or_end" || mode[depth] == "val"))) {
            in_str = 1; mode[depth] = "val_str"; cur = ""; cur_overflow = 0
            want_cur = 0; want_msg_str = 0
            if (ctx[depth] == "msg" && key[depth] == "content") {
              want_msg_str = 1; msg_head = ""; msg_tail = ""; msg_trunc = 0; msg_tail_rolled = 0; msg_started = 0; msg_str_bad = 0
            } else if ((ctx[depth] == "top" && key[depth] == "type") || (ctx[depth] == "msg" && key[depth] == "role") || (ctx[depth] == "blk" && (key[depth] == "type" || key[depth] == "name")) || (ctx[depth] == "blk_input" && key[depth] == "skill")) {
              want_cur = 1
            }
            continue
          }
          json_err = 1; break
        }
        if (depth > 0 && ((kind[depth] == "{" && mode[depth] == "val") || (kind[depth] == "[" && (mode[depth] == "val_or_end" || mode[depth] == "val")))) {
          in_prim = 1; prim = c
          continue
        }
        json_err = 1; break
      }

      if (!json_err && done_root && depth == 0 && !in_str && !in_prim) {
        if (!top_is_meta && !top_is_sidechain && !top_is_compact_summary) {
          if (top_type == "user" && (msg_role == "" || msg_role == "user") && line_user_role != "") {
            last_role = line_user_role
          } else if (top_type == "assistant" && (msg_role == "" || msg_role == "assistant") && line_asst_role != "") {
            last_role = line_asst_role
          }
        }
      }
    }
    END {
      if (last_role != "") print last_role
    }
  ' < "$__tp"
}

emit_compact_role_hint() {
  __role=$(detect_transcript_role "$transcript_path")
  case $__role in
    master | developer)
      printf '%s\n' "ideo-scrum (compact, active role: $__role): check whether the full instructions of these core skills remain intact in your compacted context — \`ideo-scrum:ideo-kernel\`, \`ideo-scrum:scrum-kernel\`, \`ideo-scrum:sprint-kernel\`. A summary or prior invocation record does not count as the full body. Skip any skill whose full body is already present; invoke \`Skill\` in order only for skills that are missing or truncated, and re-read any previously Read reference or template files (such as \`events/\` or \`references/\`) on demand before acting."
      ;;
    supporter)
      printf '%s\n' 'ideo-scrum (compact, active role: supporter): check whether the full instructions of these core skills remain intact in your compacted context — `ideo-scrum:ideo-kernel`, `ideo-scrum:scrum-kernel`. A summary or prior invocation record does not count as the full body. Skip any skill whose full body is already present; invoke `Skill` in order only for skills that are missing or truncated, and re-read any previously Read reference or template files on demand before acting.'
      ;;
  esac
}

# ---------- out-of-repo authoritative state (.fp & .track) ----------

check_state_dir() {
  [ -d "$state_dir" ] && [ ! -L "$state_dir" ] && [ -O "$state_dir" ]
}

ensure_state_dir() {
  [ -n "$state_base" ] || return 1
  if [ -n "$CLAUDE_PLUGIN_DATA" ] && [ ! -e "$state_base" ] && [ ! -L "$state_base" ]; then
    (umask 077 && mkdir -p "$state_base") 2>/dev/null || return 1
  fi
  [ -d "$state_base" ] || return 1
  [ ! -L "$state_dir" ] || return 1
  if [ ! -e "$state_dir" ]; then
    (umask 077 && mkdir -p "$state_dir") 2>/dev/null || return 1
  fi
  check_state_dir
}

read_state_file() {
  __state_val=
  check_state_dir || return 1
  [ -f "$1" ] && [ ! -L "$1" ] && [ -r "$1" ] || return 1
  __first=1
  while IFS= read -r __line || [ -n "$__line" ]; do
    if [ "$__first" = 1 ]; then
      __state_val=$__line
      __first=0
    else
      __state_val=$__state_val$nl$__line
    fi
  done < "$1"
  return 0
}

write_state_file() {
  ensure_state_dir || return 1
  [ ! -L "$1" ] || return 1
  if [ -e "$1" ] && [ ! -f "$1" ]; then
    return 1
  fi
  __tmpf=$state_dir/.tmp.$$.${1##*/}
  [ ! -e "$__tmpf" ] && [ ! -L "$__tmpf" ] || return 1
  if (umask 077; set -C; printf '%s' "$2" > "$__tmpf") 2>/dev/null && mv -f "$__tmpf" "$1" 2>/dev/null; then
    return 0
  fi
  [ -f "$__tmpf" ] && [ ! -L "$__tmpf" ] && rm -f "$__tmpf" 2>/dev/null
  return 1
}

write_fp_file() {
  if write_state_file "$1" "$2"; then
    prune_ext "$state_dir" fp 200
    return 0
  fi
  return 1
}

# First-writer-wins atomic create for .track lock file (Hard Invariant #2: never mask failure).
# Writes complete 3-line record to .tmp.track.$$ first, then publishes atomically via `ln`
# (falling back to mkdir-mutex + atomic `mv -f` on filesystems without hard links — zero 0-byte/partial window),
# and verifies 3 non-empty fields via read_track_lock.
# Returns 0 if WE created it; returns 2 if it ALREADY existed (concurrent winner); returns 1 on I/O failure.
create_track_lock_once() {
  __tf=$1 __tcontent=$2
  ensure_state_dir || return 1
  [ ! -L "$__tf" ] || return 1
  if [ -f "$__tf" ]; then
    return 2
  fi
  if [ -e "$__tf" ]; then
    return 1
  fi
  __tmpf=$state_dir/.tmp.track.$$.${__tf##*/}
  [ ! -e "$__tmpf" ] && [ ! -L "$__tmpf" ] || return 1
  if ! (umask 077; set -C; printf '%s\n' "$__tcontent" > "$__tmpf") 2>/dev/null; then
    [ -f "$__tmpf" ] && [ ! -L "$__tmpf" ] && rm -f "$__tmpf" 2>/dev/null
    return 1
  fi
  if ln "$__tmpf" "$__tf" 2>/dev/null; then
    [ -f "$__tmpf" ] && [ ! -L "$__tmpf" ] && rm -f "$__tmpf" 2>/dev/null
    read_track_lock || return 1
    prune_ext "$state_dir" track 1000
    return 0
  fi
  if [ -L "$__tf" ]; then
    [ -f "$__tmpf" ] && [ ! -L "$__tmpf" ] && rm -f "$__tmpf" 2>/dev/null
    return 1
  fi
  if [ -f "$__tf" ]; then
    [ -f "$__tmpf" ] && [ ! -L "$__tmpf" ] && rm -f "$__tmpf" 2>/dev/null
    return 2
  fi
  if [ -e "$__tf" ]; then
    [ -f "$__tmpf" ] && [ ! -L "$__tmpf" ] && rm -f "$__tmpf" 2>/dev/null
    return 1
  fi
  # Fallback for filesystems where hard links are unsupported: atomic mv of complete temp file under mkdir mutex.
  __tlck=$__tf.lck
  __fb_rc=1
  if [ ! -L "$__tlck" ] && mkdir "$__tlck" 2>/dev/null; then
    if [ -L "$__tf" ]; then
      __fb_rc=1
    elif [ -f "$__tf" ]; then
      __fb_rc=2
    elif [ ! -e "$__tf" ] && mv -f "$__tmpf" "$__tf" 2>/dev/null; then
      __fb_rc=0
    fi
    rmdir "$__tlck" 2>/dev/null || :
  elif [ -f "$__tf" ] && [ ! -L "$__tf" ]; then
    __fb_rc=2
  fi
  [ -f "$__tmpf" ] && [ ! -L "$__tmpf" ] && rm -f "$__tmpf" 2>/dev/null
  if [ "$__fb_rc" -eq 0 ]; then
    read_track_lock || return 1
    prune_ext "$state_dir" track 1000
    return 0
  fi
  return "$__fb_rc"
}

# Read session's .track file into locked_git, locked_track, locked_mode (and track_lock_corrupt=0|1).
# Returns 0 if valid 3-field lock present, 1 otherwise (setting track_lock_corrupt=1 whenever .track exists on disk but fails validation).
read_track_lock() {
  locked_git= locked_track= locked_mode= track_lock_corrupt=0
  [ -n "$session" ] || return 1
  check_state_dir || return 1
  __tf=$state_dir/$session.track
  if [ ! -e "$__tf" ] && [ ! -L "$__tf" ]; then
    return 1
  fi
  if ! read_state_file "$__tf"; then
    track_lock_corrupt=1
    return 1
  fi
  while IFS= read -r __tl; do
    case $__tl in
      common_git_dir=*) locked_git=${__tl#common_git_dir=} ;;
      product_root=*) locked_track=${__tl#product_root=} ;;
      mode=*) locked_mode=${__tl#mode=} ;;
    esac
  done <<EOF
$__state_val
EOF
  case $locked_mode in
    single | multi) ;;
    *) locked_git= locked_track= locked_mode=; track_lock_corrupt=1; return 1 ;;
  esac
  if [ -z "$locked_git" ] || [ -z "$locked_track" ]; then
    locked_git= locked_track= locked_mode=
    track_lock_corrupt=1
    return 1
  fi
  # Refresh mtime without creating an empty file if concurrently removed.
  touch -c "$__tf" 2>/dev/null || :
  return 0
}

prune_ext() {
  ensure_state_dir || return 0
  __prune_dir=$1 __ext=$2 __limit=${3:-200} __keep=${session:+$session.$2}
  __reg_count=0
  for __cand in "$__prune_dir"/*."$__ext"; do
    case ${__cand##*/} in .tmp.*) continue ;; esac
    if [ -f "$__cand" ] && [ ! -L "$__cand" ]; then
      __reg_count=$((__reg_count + 1))
    fi
  done
  [ "$__reg_count" -le "$__limit" ] && return 0
  __max_other=$__limit
  if [ -n "$__keep" ] && [ -f "$__prune_dir/$__keep" ] && [ ! -L "$__prune_dir/$__keep" ]; then
    __max_other=$((__limit - 1))
  fi
  __kept=0
  ls -t "$__prune_dir" 2>/dev/null | while IFS= read -r f; do
    case $f in
      '' | .tmp.*) continue ;;
      *."$__ext") ;;
      *) continue ;;
    esac
    __pf=$__prune_dir/$f
    [ -f "$__pf" ] && [ ! -L "$__pf" ] || continue
    if [ -n "$__keep" ] && [ "$f" = "$__keep" ]; then continue; fi
    __kept=$((__kept + 1))
    if [ "$__kept" -gt "$__max_other" ]; then
      [ -f "$__pf" ] && [ ! -L "$__pf" ] && rm -f "$__pf" 2>/dev/null
    fi
  done
}

# ---------- track normalization, eligibility, and discovery ----------

is_excluded_segment() {
  case $1 in
    '' | .* | scrum | node_modules | vendor | dist | build | out | target | \
    fixtures | __fixtures__ | testdata | test | tests | __tests__ | \
    spec | specs | e2e | examples | samples | snapshots | __snapshots__ | \
    tmp | temp | coverage | bower_components | venv | __pycache__)
      return 0 ;;
    *) return 1 ;;
  esac
}

# Normalize raw user/arg token into __norm_track. Returns 0 on syntactically safe relative path, 1 otherwise.
normalize_track_arg() {
  __norm_track=
  [ -n "$1" ] || return 1
  __norm_track=$(printf '%s' "$1" | LC_ALL=C awk '
    {
      s = (NR == 1 ? $0 : s " " $0)
    }
    END {
      # Trim ASCII whitespace
      sub(/^[ \t\r\n]+/, "", s)
      sub(/[ \t\r\n]+$/, "", s)
      # Strip edge quotes/backticks/Chinese quotes (UTF-8 octal outside [...])
      changed = 1
      while (changed) {
        changed = 0
        if (sub(/^["'\''`]/, "", s)) changed = 1
        if (sub(/["'\''`]$/, "", s)) changed = 1
        if (sub(/^(\342\200\234|\342\200\230|\343\200\214|\343\200\216|\357\274\210|\343\200\220)/, "", s)) changed = 1
        if (sub(/(\342\200\235|\342\200\231|\343\200\215|\343\200\217|\357\274\211|\343\200\221|\357\274\214|\343\200\202|\357\274\233|\357\274\232|\343\200\201|\357\274\237|\357\274\201)$/, "", s)) changed = 1
        if (sub(/[,;:?!)\]]$/, "", s)) changed = 1
        if (sub(/^[ \t\r\n]+/, "", s)) changed = 1
        if (sub(/[ \t\r\n]+$/, "", s)) changed = 1
      }
      if (s == "") exit 1
      # Reject UNC (\\ or //), POSIX root (/), Windows drive (C:...)
      if (substr(s, 1, 2) == "\\\\" || substr(s, 1, 2) == "//") exit 1
      if (substr(s, 1, 1) == "/") exit 1
      if (s ~ /^[A-Za-z]:/) exit 1
      # Reject control chars
      for (i = 1; i <= length(s); i++) {
        c = substr(s, i, 1)
        if (c < " ") exit 1
      }
      # Fold backslashes to forward slashes
      gsub(/\\/, "/", s)
      # Reject double slashes
      if (index(s, "//") > 0) exit 1
      # Handle pure dot forms and trailing /scrum suffix
      if (s == "." || s == "./" || s == "scrum" || s == "./scrum") { print "."; exit 0 }
      while (substr(s, 1, 2) == "./") s = substr(s, 3)
      while (length(s) > 1 && substr(s, length(s), 1) == "/") s = substr(s, 1, length(s) - 1)
      if (s == "scrum") { print "."; exit 0 }
      if (length(s) > 6 && substr(s, length(s) - 5) == "/scrum") {
        s = substr(s, 1, length(s) - 6)
        while (length(s) > 1 && substr(s, length(s), 1) == "/") s = substr(s, 1, length(s) - 1)
      }
      if (s == "" || s == ".") { print "."; exit 0 }
      # Validate path segments: reject empty, ".", ".."
      n = split(s, segs, "/")
      for (i = 1; i <= n; i++) {
        if (segs[i] == "" || segs[i] == "." || segs[i] == "..") exit 1
      }
      print s
    }
  ') || return 1
  [ -n "$__norm_track" ] || return 1
  return 0
}

# Check whether directory $1 owns a valid non-symlink, non-.git scrum/ProductBacklog.md.
has_valid_track_scrum() {
  __hdir=$1
  [ -d "$__hdir/scrum" ] && [ ! -L "$__hdir/scrum" ] && \
  [ ! -e "$__hdir/scrum/.git" ] && [ ! -L "$__hdir/scrum/.git" ] && \
  [ -f "$__hdir/scrum/ProductBacklog.md" ] && [ ! -L "$__hdir/scrum/ProductBacklog.md" ] && \
  [ -r "$__hdir/scrum/ProductBacklog.md" ]
}

# Walk and validate directory segments of $2 under $1 ($3=1 allows default-excluded segment names).
# Sets __vdir on success without checking scrum/ProductBacklog.md yet.
validate_track_dir_only() {
  __vroot=$1 __vrel=$2 __vallow_excl=${3:-0}
  __vdir=
  [ -n "$__vroot" ] && [ -d "$__vroot" ] && [ -n "$__vrel" ] || return 1
  if [ "$__vrel" = "." ]; then
    __vdir=$__vroot
    return 0
  fi
  __vcur=$__vroot
  __vrem=$__vrel
  while [ -n "$__vrem" ]; do
    case $__vrem in
      */*) __vseg=${__vrem%%/*}; __vrem=${__vrem#*/} ;;
      *) __vseg=$__vrem; __vrem= ;;
    esac
    case $__vseg in
      '' | '.' | '..') return 1 ;;
    esac
    if [ "$__vallow_excl" != 1 ] && is_excluded_segment "$__vseg"; then
      return 1
    fi
    __vcur=$__vcur/$__vseg
    [ -d "$__vcur" ] && [ ! -L "$__vcur" ] || return 1
    # Never cross nested .git (excludes .claude/worktrees/* and submodules)
    if [ -e "$__vcur/.git" ] || [ -L "$__vcur/.git" ]; then
      return 1
    fi
  done
  __vdir=$__vcur
  return 0
}

# Unified eligibility check for $rel under $checkout_root.
# $3 = 1 allows default-excluded segment names (only for explicit manifest entries).
validate_track_rel() {
  validate_track_dir_only "$1" "$2" "${3:-0}" && has_valid_track_scrum "$__vdir"
}

# Check whether raw candidate $2 refers to an existing safe non-excluded directory in $1 that simply lacks
# <path>/scrum/ProductBacklog.md (sets __missing_pb on return 0).
is_uninitialized_safe_dir() {
  __uroot=$1 __uraw=$2
  __missing_pb=
  [ "$manifest_state" = "absent" ] || return 1
  normalize_track_arg "$__uraw" || return 1
  validate_track_dir_only "$__uroot" "$__norm_track" 0 || return 1
  [ ! -L "$__vdir/scrum" ] || return 1
  [ ! -e "$__vdir/scrum/.git" ] && [ ! -L "$__vdir/scrum/.git" ] || return 1
  [ ! -L "$__vdir/scrum/ProductBacklog.md" ] || return 1
  if [ ! -f "$__vdir/scrum/ProductBacklog.md" ]; then
    if [ "$__norm_track" = "." ]; then
      __missing_pb="scrum/ProductBacklog.md"
    else
      __missing_pb="$__norm_track/scrum/ProductBacklog.md"
    fi
    return 0
  fi
  return 1
}

# Discover eligible tracks under $checkout_root without using `find`.
# Sets: discovered_tracks (newline-delimited), n_tracks, first_track, scan_complete,
#       manifest_state (absent|valid|invalid), manifest_used, manifest_invalid, manifest_reason.
discover_tracks() {
  __droot=$1
  discovered_tracks=
  n_tracks=0
  first_track=
  scan_complete=1
  manifest_state=absent
  manifest_used=0
  manifest_invalid=0
  manifest_reason=

  __manifest=$__droot/.ideo-scrum-tracks
  if [ -e "$__manifest" ] || [ -L "$__manifest" ]; then
    manifest_used=1
    if [ -L "$__manifest" ] || [ ! -f "$__manifest" ] || [ ! -r "$__manifest" ]; then
      manifest_state=invalid
      manifest_invalid=1
      manifest_reason="仓根 .ideo-scrum-tracks 非可读普通文件（禁止符号链接、目录或无读权限文件）"
      return 0
    fi
    while IFS= read -r __mline || [ -n "$__mline" ]; do
      __mline=$(printf '%s' "$__mline" | LC_ALL=C awk '{ gsub(/\r/, ""); sub(/#.*$/, ""); sub(/^[ \t]+/, ""); sub(/[ \t]+$/, ""); print }')
      [ -n "$__mline" ] || continue
      if normalize_track_arg "$__mline" && validate_track_rel "$__droot" "$__norm_track" 1; then
        case "$nl$discovered_tracks$nl" in
          *"$nl$__norm_track$nl"*) continue ;;
        esac
        if [ "$n_tracks" -eq 0 ]; then
          discovered_tracks=$__norm_track
          first_track=$__norm_track
        else
          discovered_tracks=$discovered_tracks$nl$__norm_track
        fi
        n_tracks=$((n_tracks + 1))
      else
        manifest_invalid=$((manifest_invalid + 1))
      fi
    done < "$__manifest"
    if [ "$n_tracks" -eq 0 ]; then
      manifest_state=invalid
      if [ "$manifest_invalid" -gt 0 ]; then
        manifest_reason="仓根 .ideo-scrum-tracks 清单含 $manifest_invalid 项无效路径且无可用产品轨道"
      else
        manifest_reason="仓根 .ideo-scrum-tracks 清单为空（未列出任何有效产品轨道）"
      fi
    else
      manifest_state=valid
    fi
    return 0
  fi

  # Default zero-config discovery: root "." first, then iterative POSIX walk (max depth 5, max 3000 dirs).
  if validate_track_rel "$__droot" "." 0; then
    discovered_tracks=.
    first_track=.
    n_tracks=1
  fi

  if [ ! -r "$__droot" ] || [ ! -x "$__droot" ]; then
    scan_complete=0
    return 0
  fi

  __visited=0
  __max_depth=5
  __max_dirs=3000
  __cap_hit=0

  # Seed level 1 from checkout_root
  __cur_level=""
  for __ent in "$__droot"/*; do
    [ -e "$__ent" ] || continue
    [ -d "$__ent" ] && [ ! -L "$__ent" ] || continue
    __seg=${__ent##*/}
    is_excluded_segment "$__seg" && continue
    [ -e "$__ent/.git" ] || [ -L "$__ent/.git" ] && continue
    if [ ! -r "$__ent" ] || [ ! -x "$__ent" ]; then
      scan_complete=0
      continue
    fi
    __visited=$((__visited + 1))
    if [ "$__visited" -gt "$__max_dirs" ]; then
      scan_complete=0
      __cap_hit=1
      break
    fi
    if has_valid_track_scrum "$__ent"; then
      if [ "$n_tracks" -eq 0 ]; then
        discovered_tracks=$__seg
        first_track=$__seg
      else
        discovered_tracks=$discovered_tracks$nl$__seg
      fi
      n_tracks=$((n_tracks + 1))
    fi
    if [ -z "$__cur_level" ]; then __cur_level=$__seg
    else __cur_level=$__cur_level$nl$__seg; fi
  done

  __depth=1
  while [ -n "$__cur_level" ] && [ "$__depth" -lt "$__max_depth" ] && [ "$__cap_hit" -eq 0 ]; do
    __next_level=""
    while IFS= read -r __rel; do
      [ -n "$__rel" ] || continue
      if [ ! -r "$__droot/$__rel" ] || [ ! -x "$__droot/$__rel" ]; then
        scan_complete=0
        continue
      fi
      for __ent in "$__droot/$__rel"/*; do
        [ -e "$__ent" ] || continue
        [ -d "$__ent" ] && [ ! -L "$__ent" ] || continue
        __seg=${__ent##*/}
        is_excluded_segment "$__seg" && continue
        [ -e "$__ent/.git" ] || [ -L "$__ent/.git" ] && continue
        if [ ! -r "$__ent" ] || [ ! -x "$__ent" ]; then
          scan_complete=0
          continue
        fi
        __visited=$((__visited + 1))
        if [ "$__visited" -gt "$__max_dirs" ]; then
          scan_complete=0
          __cap_hit=1
          break
        fi
        __crel=$__rel/$__seg
        if has_valid_track_scrum "$__ent"; then
          if [ "$n_tracks" -eq 0 ]; then
            discovered_tracks=$__crel
            first_track=$__crel
          else
            discovered_tracks=$discovered_tracks$nl$__crel
          fi
          n_tracks=$((n_tracks + 1))
        fi
        if [ -z "$__next_level" ]; then __next_level=$__crel
        else __next_level=$__next_level$nl$__crel; fi
      done
      [ "$__cap_hit" -eq 0 ] || break
    done <<EOF
$__cur_level
EOF
    __cur_level=$__next_level
    __depth=$((__depth + 1))
  done

  # R-04: If depth == 5 eligible directories still have uninspected non-excluded child directories, mark scan_complete=0.
  if [ "$scan_complete" -eq 1 ] && [ -n "$__cur_level" ] && [ "$__depth" -ge "$__max_depth" ]; then
    while IFS= read -r __rel5; do
      [ -n "$__rel5" ] || continue
      if [ ! -r "$__droot/$__rel5" ] || [ ! -x "$__droot/$__rel5" ]; then
        scan_complete=0
        break
      fi
      for __ent6 in "$__droot/$__rel5"/*; do
        [ -e "$__ent6" ] || continue
        [ -d "$__ent6" ] && [ ! -L "$__ent6" ] || continue
        __seg6=${__ent6##*/}
        is_excluded_segment "$__seg6" && continue
        [ -e "$__ent6/.git" ] || [ -L "$__ent6/.git" ] && continue
        scan_complete=0
        break
      done
      [ "$scan_complete" -eq 1 ] || break
    done <<EOF
$__cur_level
EOF
  fi
  return 0
}

is_track_eligible_now() {
  __troot=$1 __trel=$2
  [ "$manifest_state" != "invalid" ] || return 1
  if [ "$manifest_used" -eq 1 ]; then
    case "$nl$discovered_tracks$nl" in
      *"$nl$__trel$nl"*) validate_track_rel "$__troot" "$__trel" 1 ;;
      *) return 1 ;;
    esac
  else
    validate_track_rel "$__troot" "$__trel" 0
  fi
}

# Fast O(depth) validation for an already-locked (or candidate) track without triggering a full directory walk.
is_locked_track_valid() {
  __lroot=$1 __lrel=$2
  [ -n "$__lroot" ] && [ -n "$__lrel" ] || return 1
  __lman=$__lroot/.ideo-scrum-tracks
  if [ -e "$__lman" ] || [ -L "$__lman" ]; then
    [ -f "$__lman" ] && [ ! -L "$__lman" ] && [ -r "$__lman" ] || return 1
    __lfound=0
    while IFS= read -r __lml || [ -n "$__lml" ]; do
      __lml=$(printf '%s' "$__lml" | LC_ALL=C awk '{ gsub(/\r/, ""); sub(/#.*$/, ""); sub(/^[ \t]+/, ""); sub(/[ \t]+$/, ""); print }')
      [ -n "$__lml" ] || continue
      if normalize_track_arg "$__lml" && [ "$__norm_track" = "$__lrel" ]; then
        __lfound=1
        break
      fi
    done < "$__lman"
    [ "$__lfound" -eq 1 ] || return 1
    validate_track_rel "$__lroot" "$__lrel" 1
    return $?
  fi
  validate_track_rel "$__lroot" "$__lrel" 0
}

# Narrow single-file card parser: extracts ONLY Chapter 1 Product summary, never Product Goal.
read_product_card() {
  __pfile=$1
  [ -f "$__pfile" ] && [ ! -L "$__pfile" ] && [ -r "$__pfile" ] || return 0
  LC_ALL=C awk '
    function trim(s) {
      sub(/^[ \t]+/, "", s)
      sub(/[ \t]+$/, "", s)
      return s
    }
    function lead_spaces(s) {
      if (substr(s, 1, 3) == "   ") return 3
      if (substr(s, 1, 2) == "  ") return 2
      if (substr(s, 1, 1) == " ") return 1
      return 0
    }
    function is_ch1_heading(htext, lvl) {
      if (lvl > 2) return 0
      return (htext ~ /^1(\.|[ \t]|\343\200\201)/ || htext ~ /^\344\270\200(\343\200\201|\.|[ \t])/) ? 1 : 0
    }
    function is_past_ch1(htext, lvl, c1_lvl,    low_h, at_ch) {
      at_ch = (c1_lvl > 0) ? (lvl <= c1_lvl) : (lvl == 2)
      if (!at_ch) return 0
      if (htext ~ /^[2-9](\.|[ \t]|\343\200\201)/) return 1
      if (htext ~ /^(二|三|四|五|六|七|八|九|十)(\343\200\201|\.|[ \t])/) return 1
      if (lvl <= 2) {
        low_h = tolower(htext)
        if (low_h ~ /^(context|architecture|stakeholders|product backlog items|backlog items)($|[^a-z])/) return 1
        if (htext ~ /^(背景|上下文|架构|利益相关者)($|[ \t:(]|\357\274\232|\357\274\210)/) return 1
      }
      return 0
    }
    function is_strict_product_heading(htext,    h, low_h) {
      h = htext
      sub(/^1\.1\.?[ \t]+/, "", h)
      h = trim(h)
      low_h = tolower(h)
      if (low_h == "product") return 1
      if (low_h ~ /^product[ \t]*\([^()]*\)$/) return 1
      if (h == "产品") return 1
      if (h ~ /^产品[ \t]*(\([^()]*\)|\357\274\210.*\357\274\211)$/) return 1
      return 0
    }
    function utf8_trunc(s, maxb,    cut, b) {
      if (length(s) <= maxb) return s
      cut = maxb
      # Back off UTF-8 continuation bytes (0x80..0xBF) via table lookup (immune to signed-char comparison)
      while (cut > 0) {
        b = substr(s, cut + 1, 1)
        if (index(UTF8_CONT, b) > 0) cut--
        else break
      }
      return substr(s, 1, cut) "..."
    }
    BEGIN {
      UTF8_CONT = ""
      for (__bi = 128; __bi < 192; __bi++) UTF8_CONT = UTF8_CONT sprintf("%c", __bi)
      fence_ch = ""; fence_len = 0; past_ch1 = 0; ch1_lvl = 0; in_prod = 0; seen_prod_tbl = 0; done_prod = 0; found = ""
    }
    {
      gsub(/\r/, "")
      if (NR == 1) sub(/^\357\273\277/, "")
      if (fence_len > 0) {
        __s = $0; sub(/^ ? ? ?/, "", __s); sub(/[ \t]+$/, "", __s)
        if (length(__s) >= fence_len && ((fence_ch == "`" && __s ~ /^````*$/) || (fence_ch == "~" && __s ~ /^~~~~*$/))) {
          fence_ch = ""; fence_len = 0
        }
        next
      }
      if (match($0, /^ ? ? ?````*/)) {
        __sp = lead_spaces($0)
        if (RLENGTH - __sp >= 3 && index(substr($0, RLENGTH + 1), "`") == 0) { fence_ch = "`"; fence_len = RLENGTH - __sp; next }
      } else if (match($0, /^ ? ? ?~~~~*/)) {
        __sp = lead_spaces($0)
        if (RLENGTH - __sp >= 3) { fence_ch = "~"; fence_len = RLENGTH - __sp; next }
      }
      if (past_ch1 || found != "" || done_prod) next
      if (seen_prod_tbl && $0 !~ /^[ \t]*\|/) {
        in_prod = 0; done_prod = 1; next
      }
      if (match($0, /^ ? ? ?##?#?#?#?#?[ \t]+/)) {
        __hashes = substr($0, 1, RLENGTH)
        sub(/^ +/, "", __hashes)
        sub(/[ \t]+$/, "", __hashes)
        __lvl = length(__hashes)
        __htext = trim(substr($0, RLENGTH + 1)); sub(/[ \t]+#+[ \t]*$/, "", __htext)
        if (in_prod) { in_prod = 0; done_prod = 1; next }
        if (is_past_ch1(__htext, __lvl, ch1_lvl)) { past_ch1 = 1; in_prod = 0; next }
        if (ch1_lvl == 0 && is_ch1_heading(__htext, __lvl)) ch1_lvl = __lvl
        if ((__lvl == 2 || __lvl == 3) && is_strict_product_heading(__htext)) in_prod = 1
        else in_prod = 0
        next
      }
      if (in_prod && $0 ~ /^[ \t]*#/) {
        in_prod = 0; done_prod = 1; next
      }
      if (in_prod && $0 ~ /^[ \t]*\|/) {
        seen_prod_tbl = 1
      }
      if (in_prod && $0 ~ /^\|[ \t]*(承诺|Commitment)[ \t]*\|.*\|[ \t]*$/) {
        text = $0
        sub(/^\|[ \t]*(承诺|Commitment)[ \t]*\|[ \t]*/, "", text)
        sub(/[ \t]*\|[ \t]*$/, "", text)
        text = trim(text)
        gsub(/[\t\r\n]+/, " ", text)
        if (text != "" && text !~ /^<.*>$/) {
          found = utf8_trunc(text, 180)
          done_prod = 1
        }
      }
    }
    END {
      if (found != "") print found
    }
  ' "$__pfile"
}

format_track_example() {
  case $1 in
    *' '* | *'	'*) printf '"%s"' "$1" ;;
    *) printf '%s' "$1" ;;
  esac
}

build_track_cards_text() {
  __croot=$1
  __cards=
  __list_inline=
  __example_track=
  __example_track_fmt=
  while IFS= read -r __tr; do
    [ -n "$__tr" ] || continue
    [ -z "$__example_track" ] && __example_track=$__tr
    if [ "$__tr" != "." ] && [ "$__example_track" = "." ]; then
      __example_track=$__tr
    fi
    if [ "$__tr" = "." ]; then __pf=$__croot/scrum/ProductBacklog.md
    else __pf=$__croot/$__tr/scrum/ProductBacklog.md; fi
    __summary=$(read_product_card "$__pf")
    if [ -n "$__summary" ]; then __line="- $__tr｜$__summary"
    else __line="- $__tr"; fi
    if [ -z "$__cards" ]; then __cards=$__line
    else __cards=$__cards$nl$__line; fi
    __tr_fmt=$(format_track_example "$__tr")
    if [ -z "$__list_inline" ]; then __list_inline=$__tr_fmt
    else __list_inline="$__list_inline、$__tr_fmt"; fi
  done <<EOF
$discovered_tracks
EOF
  [ -z "$__example_track" ] && __example_track=.
  __example_track_fmt=$(format_track_example "$__example_track")
}

manifest_invalid_msg() {
  printf '%s' "警告：${manifest_reason:-仓根 .ideo-scrum-tracks 清单无效且无可用产品轨道}（未自动回退仓根）；请修正仓根 .ideo-scrum-tracks（每行写一个含 scrum/ProductBacklog.md 的相对轨道路径，根产品写 .）后重试。"
}

incomplete_zero_tracks_msg() {
  printf '%s' "本仓目录层级较深（超过默认 5 层）或含不可读子目录，默认扫描未完整覆盖且暂未发现产品日志（scan_complete=0）。请在仓根创建 .ideo-scrum-tracks 显式列出产品轨道路径，或在传入前确认目标目录已建好 <path>/scrum/ProductBacklog.md。"
}

build_multitrack_session_card() {
  __croot=$1
  if [ "$manifest_state" = "invalid" ]; then
    card_out=$(manifest_invalid_msg)
    return 0
  fi
  if [ "$n_tracks" -eq 0 ] && [ "$scan_complete" -eq 0 ]; then
    card_out=$(incomplete_zero_tracks_msg)
    return 0
  fi
  build_track_cards_text "$__croot"
  if [ "$manifest_used" -eq 1 ] && [ "$manifest_invalid" -gt 0 ]; then
    __hdr="警告：仓根 .ideo-scrum-tracks 清单含 $manifest_invalid 项无效路径（已忽略，不回退单根快车道）；当前可用产品（$n_tracks 个，未锁轨）："
  elif [ "$scan_complete" -eq 0 ]; then
    __hdr="本仓目录扫描未完整覆盖全部深层或受限子目录（已发现 $n_tracks 个独立产品，当前未锁轨，目标与 DoD 均按产品独立；如需精确列表可在仓根提供 .ideo-scrum-tracks）："
  elif [ "$n_tracks" -eq 1 ]; then
    __hdr="本仓检测到 1 个非根独立产品（当前未锁轨，目标与 DoD 按产品独立）："
  else
    __hdr="本仓检测到 $n_tracks 个独立产品（当前未锁轨，目标与 DoD 均按产品独立）："
  fi
  __footer="（进入 Scrum 工作时：敲角色命令须显式带路径，如 /ideo-scrum:master $__example_track_fmt；全自然语言进入 Scrum 时由 AI 在角色或 scrum/sprint 内核 Skill 的 args 中传入目标路径；用户未指明具体产品前先询问确认，切勿猜测锁轨）"
  card_out=$__hdr$nl$__cards$nl$__footer
}

# ---------- full commitments renderer (exact single-root parity + multi-track prefixing) ----------

# Sets $rendered_out (empty if single-root empty template; lock confirmation if multi-track empty template).
render_commitments_for_track() {
  __rroot=$1 __rtrack=$2 __rmulti=$3
  rendered_out=
  [ -n "$__rroot" ] && [ -n "$__rtrack" ] || return 1

  if [ "$__rtrack" = "." ]; then
    __tdir=$__rroot
    __scrum_prefix=scrum
  else
    __tdir=$__rroot/$__rtrack
    __scrum_prefix=$__rtrack/scrum
  fi

  has_valid_track_scrum "$__tdir" || return 1
  prod_file=$__tdir/scrum/ProductBacklog.md

  n_sprints=0
  sprint_file=
  for f in "$__tdir"/scrum/sprint-*/SprintBacklog.md; do
    __sdir=${f%/*}
    [ -d "$__sdir" ] && [ ! -L "$__sdir" ] && [ ! -e "$__sdir/.git" ] && [ ! -L "$__sdir/.git" ] && [ -f "$f" ] && [ ! -L "$f" ] || continue
    n_sprints=$((n_sprints + 1))
    sprint_file=$f
  done

  set -- "$prod_file"
  if [ "$n_sprints" -eq 1 ] && [ -r "$sprint_file" ]; then set -- "$@" "$sprint_file"; fi

  res=$(LC_ALL=C awk '
    function trim(s) { sub(/^[ \t]+/, "", s); sub(/[ \t]+$/, "", s); return s }
    function lead_spaces(s) {
      if (substr(s, 1, 3) == "   ") return 3
      if (substr(s, 1, 2) == "  ") return 2
      if (substr(s, 1, 1) == " ") return 1
      return 0
    }
    function leave_table() {
      if (section == "dod") {
        if (tbl == "in_rows" && got_row) done_sub[eff_sub] = 1
        got_row = 0
        tbl = (sub_kind != "auto" && (sub_kind in done_sub)) ? "done" : "await_hdr"
      } else if (section == "risks") {
        if (tbl == "in_rows" && got_row) done_sub["risks"] = 1
        got_row = 0
        tbl = ("risks" in done_sub) ? "done" : "await_hdr"
      }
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
    function is_ch1_heading(htext, lvl) {
      if (lvl > 2) return 0
      return (htext ~ /^1(\.|[ \t]|\343\200\201)/ || htext ~ /^\344\270\200(\343\200\201|\.|[ \t])/) ? 1 : 0
    }
    function is_past_ch1(htext, lvl, c1_lvl, d_lvl, is_sp,    low_h, at_ch) {
      if (d_lvl > 0 && lvl > d_lvl) return 0
      at_ch = (c1_lvl > 0) ? (lvl <= c1_lvl) : (lvl == 2)
      if (!at_ch) return 0
      if (htext ~ /^[2-9](\.|[ \t]|\343\200\201)/) return 1
      if (htext ~ /^(二|三|四|五|六|七|八|九|十)(\343\200\201|\.|[ \t])/) return 1
      if (lvl <= 2) {
        low_h = tolower(htext)
        if (is_sp) {
          if (low_h ~ /^(what|how|increment|test)($|[^a-z])/) return 1
        } else {
          if (low_h ~ /^(context|architecture|stakeholders|product backlog items|backlog items)($|[^a-z])/) return 1
          if (htext ~ /^(背景|上下文|架构|利益相关者)($|[ \t:(]|\357\274\232|\357\274\210)/) return 1
        }
      }
      return 0
    }
    function match_bold_dod(line,    rest, inner, tail, low_b, cand) {
      if (line !~ /^[ \t]*\*\*[^*]+\*\*/) return ""
      rest = line; sub(/^[ \t]*\*\*/, "", rest)
      if (!match(rest, /^[^*]+\*\*/)) return ""
      inner = trim(substr(rest, 1, RLENGTH - 2))
      tail = trim(substr(rest, RLENGTH + 1))
      low_b = tolower(inner)
      cand = ""
      if (low_b ~ /^outcome done($|[ \t:(-]|\357\274\232|\357\274\210|\342\200\224)/ || inner ~ /^结果完成($|[ \t:(-]|\357\274\232|\357\274\210|\342\200\224)/) cand = "outcome"
      else if (low_b ~ /^output done($|[ \t:(-]|\357\274\232|\357\274\210|\342\200\224)/ || inner ~ /^产出完成($|[ \t:(-]|\357\274\232|\357\274\210|\342\200\224)/) cand = "output"
      else return ""
      if (substr(tail, 1, 1) == ":") tail = trim(substr(tail, 2))
      else if (substr(tail, 1, 3) == "\357\274\232") tail = trim(substr(tail, 4))
      if (length(tail) >= 1 && substr(tail, length(tail), 1) == ":") tail = trim(substr(tail, 1, length(tail) - 1))
      else if (length(tail) >= 3 && substr(tail, length(tail) - 2, 3) == "\357\274\232") tail = trim(substr(tail, 1, length(tail) - 3))
      if (tail == "") return cand
      if (tail ~ /^\([^()]*\)$/) return cand
      if (length(tail) >= 6 && substr(tail, 1, 3) == "\357\274\210" && substr(tail, length(tail) - 2, 3) == "\357\274\211") return cand
      return ""
    }
    FILENAME != last {
      last = FILENAME
      cur = (FILENAME ~ /SprintBacklog\.md$/) ? "sprint" : "prod"
      section = ""; sub_kind = ""; eff_sub = ""; tbl = ""; hdr_key = ""
      fence_ch = ""; fence_len = 0; past_ch1 = 0; ch1_lvl = 0; dod_lvl = 0; got_row = 0
      for (__k in done_sub) delete done_sub[__k]
    }
    {
      gsub(/\r/, "")
      if (FNR == 1) sub(/^\357\273\277/, "")
      if (fence_len > 0) {
        __s = $0; sub(/^ ? ? ?/, "", __s); sub(/[ \t]+$/, "", __s)
        if (length(__s) >= fence_len && ((fence_ch == "`" && __s ~ /^````*$/) || (fence_ch == "~" && __s ~ /^~~~~*$/))) { fence_ch = ""; fence_len = 0 }
        next
      }
      if (match($0, /^ ? ? ?````*/)) {
        __sp = lead_spaces($0)
        if (RLENGTH - __sp >= 3 && index(substr($0, RLENGTH + 1), "`") == 0) { leave_table(); fence_ch = "`"; fence_len = RLENGTH - __sp; next }
      } else if (match($0, /^ ? ? ?~~~~*/)) {
        __sp = lead_spaces($0)
        if (RLENGTH - __sp >= 3) { leave_table(); fence_ch = "~"; fence_len = RLENGTH - __sp; next }
      }
      if (past_ch1) next
      if (!doc_zh && $0 ~ /(产品|完成的定义|完成定义|结果完成|产出完成|冲刺目标|风险|恐惧|承诺|护栏)/) doc_zh = 1
      if (match($0, /^ ? ? ?##?#?#?#?#?[ \t]+/)) {
        leave_table()
        __hashes = substr($0, 1, RLENGTH)
        sub(/^ +/, "", __hashes)
        sub(/[ \t]+$/, "", __hashes)
        __lvl = length(__hashes)
        __htext = trim(substr($0, RLENGTH + 1)); sub(/[ \t]+#+[ \t]*$/, "", __htext)
        if (dod_lvl > 0 && __lvl <= dod_lvl) dod_lvl = 0
        if (is_past_ch1(__htext, __lvl, ch1_lvl, dod_lvl, cur == "sprint")) { past_ch1 = 1; dod_lvl = 0; section = ""; sub_kind = ""; tbl = ""; next }
        if (ch1_lvl == 0 && is_ch1_heading(__htext, __lvl)) ch1_lvl = __lvl
        low = tolower(__htext)
        if (cur == "sprint") {
          if (low ~ /sprint goal/ || __htext ~ /冲刺目标/) { section = "sprint"; sub_kind = ""; tbl = ""; got_row = 0 }
          else if (low ~ /(^|[^a-z])(risks?|fear)([^a-z]|$)/ || __htext ~ /风险|恐惧/) { section = "risks"; sub_kind = "risks"; tbl = ("risks" in done_sub) ? "done" : "await_hdr"; got_row = 0 }
          else { section = ""; sub_kind = ""; tbl = ""; got_row = 0 }
          next
        }
        if (low ~ /definition of done|(^|[^a-z])dod([^a-z]|$)/ || __htext ~ /完成的定义|完成定义/) {
          if (dod_lvl == 0) dod_lvl = __lvl
          section = "dod"
          if (low ~ /outcome done/ || __htext ~ /结果完成/) sub_kind = "outcome"
          else if (low ~ /output done/ || __htext ~ /产出完成/) sub_kind = "output"
          else sub_kind = "auto"
          tbl = (sub_kind != "auto" && (sub_kind in done_sub)) ? "done" : "await_hdr"
          got_row = 0
        } else if (dod_lvl > 0 && __lvl > dod_lvl) {
          if (low ~ /outcome done/ || __htext ~ /结果完成/) { section = "dod"; sub_kind = "outcome"; tbl = ("outcome" in done_sub) ? "done" : "await_hdr"; got_row = 0 }
          else if (low ~ /output done/ || __htext ~ /产出完成/) { section = "dod"; sub_kind = "output"; tbl = ("output" in done_sub) ? "done" : "await_hdr"; got_row = 0 }
          else { section = ""; sub_kind = ""; tbl = ""; got_row = 0 }
        } else if (low ~ /product goal/ || __htext ~ /产品目标/) { section = "productgoal"; sub_kind = ""; tbl = "" }
        else if (low !~ /product backlog/ && (low ~ /product/ || __htext ~ /产品/)) { section = "product"; sub_kind = ""; tbl = "" }
        else { section = ""; sub_kind = ""; tbl = "" }
        next
      }
      if (section == "dod") {
        __bkind = match_bold_dod($0)
        if (__bkind != "") { leave_table(); sub_kind = __bkind; tbl = (__bkind in done_sub) ? "done" : "await_hdr"; next }
        if ($0 !~ /^\|/) { if (tbl == "in_rows" || tbl == "await_sep" || tbl == "skip_tbl") leave_table(); next }
        if (tbl == "done" || tbl == "skip_tbl") next
        if (tbl == "await_hdr") {
          if (first_two_cells($0) && __has_c2 && (__c1 == "护栏" || __c1 == "Guardrail")) {
            hdr_key = __c1
            if (sub_kind == "auto") {
              low2 = tolower(__c2)
              if (low2 ~ /signal/ || __c2 ~ /信号/) eff_sub = "outcome"
              else if (low2 ~ /standard/ || __c2 ~ /标准/) eff_sub = "output"
              else eff_sub = "dod"
            } else eff_sub = sub_kind
            tbl = (eff_sub in done_sub) ? "skip_tbl" : "await_sep"
          } else tbl = "skip_tbl"
          next
        }
        if (tbl == "await_sep") {
          if ($0 ~ /^\|([ \t]*:?-+:?[ \t]*\|)+[ \t]*$/) { tbl = "in_rows"; got_row = 0 }
          else tbl = "skip_tbl"
          next
        }
        if (tbl == "in_rows") {
          if (first_two_cells($0) && __has_c2 && __c1 != "" && __c1 !~ /^<.*>$/) {
            if (dod_key == "") dod_key = hdr_key
            if (eff_sub == "outcome") outcome_arr[++n_outcome] = __c1
            else if (eff_sub == "output") output_arr[++n_output] = __c1
            else dod_arr[++n_dod] = __c1
            got_row = 1
          }
          next
        }
        next
      }
      if (section == "risks") {
        if ($0 !~ /^\|/) { if (tbl == "in_rows" || tbl == "await_sep" || tbl == "skip_tbl") leave_table(); next }
        if (tbl == "done" || tbl == "skip_tbl") next
        if (tbl == "await_hdr") {
          if (first_two_cells($0) && __has_c2 && (__c1 == "风险" || __c1 == "Risk") && __c2 != "") {
            hdr_key = __c1; tbl = ("risks" in done_sub) ? "skip_tbl" : "await_sep"
          } else tbl = "skip_tbl"
          next
        }
        if (tbl == "await_sep") {
          if ($0 ~ /^\|([ \t]*:?-+:?[ \t]*\|)+[ \t]*$/) { tbl = "in_rows"; got_row = 0 }
          else tbl = "skip_tbl"
          next
        }
        if (tbl == "in_rows") {
          if (first_two_cells($0) && __has_c2 && __c1 != "" && __c1 !~ /^<.*>$/ && __c1 !~ /^(-|\342\200\224|\342\200\223)+$/) {
            if (risk_key == "") risk_key = hdr_key
            risk_arr[++n_risk] = __c1
            got_row = 1
          }
          next
        }
        next
      }
      if ((section == "product" || section == "productgoal" || section == "sprint") && $0 ~ /^\|[ \t]*(承诺|Commitment)[ \t]*\|.*\|[ \t]*$/) {
        key = $0; sub(/^\|[ \t]*/, "", key); sub(/[ \t]*\|.*$/, "", key)
        text = $0; sub(/^\|[ \t]*(承诺|Commitment)[ \t]*\|[ \t]*/, "", text); sub(/[ \t]*\|[ \t]*$/, "", text)
        if (text != "" && text !~ /^<.*>$/) {
          k = cur SUBSEP section
          if (!(k in seen)) {
            seen[k] = 1
            if (cur == "prod" && section == "product") { p_key = key; p_text = text }
            else if (cur == "prod" && section == "productgoal") { g_key = key; g_text = text }
            else if (cur == "sprint" && section == "sprint") { s_key = key; s_text = text }
            printf "%s\t%s\t%s\t%s\n", cur, section, key, text
          }
        }
      }
    }
    END {
      lkey = ""
      if (p_text != "" && p_text !~ /^<.*>$/) lkey = p_key
      else if (g_text != "" && g_text !~ /^<.*>$/) lkey = g_key
      else if (dod_key != "") lkey = dod_key
      else if (s_text != "" && s_text !~ /^<.*>$/) lkey = s_key
      else lkey = risk_key
      sep = (lkey == "承诺" || lkey == "护栏" || lkey == "风险") ? "；" : "; "
      if (n_outcome > 0) { s = outcome_arr[1]; for (i = 2; i <= n_outcome; i++) s = s sep outcome_arr[i]; printf "prod\toutcome\t%s\t%s\n", dod_key, s }
      if (n_output > 0) { s = output_arr[1]; for (i = 2; i <= n_output; i++) s = s sep output_arr[i]; printf "prod\toutput\t%s\t%s\n", dod_key, s }
      if (n_dod > 0) { s = dod_arr[1]; for (i = 2; i <= n_dod; i++) s = s sep dod_arr[i]; printf "prod\tdod\t%s\t%s\n", dod_key, s }
      if (n_risk > 0) { s = risk_arr[1]; for (i = 2; i <= n_risk; i++) s = s sep risk_arr[i]; printf "sprint\trisks\t%s\t%s\n", risk_key, s }
      if (doc_zh) printf "meta\tlang\tzh\t1\n"
    }' "$@")

  product_text= goal_text= product_key= goal_key= dod_key= sprint_text= sprint_key= risk_key= risk_list=
  outcome_list= output_list= dod_list= is_zh_doc=0
  while IFS='	' read -r cur kind key text; do
    case $cur.$kind in
      prod.product) product_text=$text; product_key=$key ;;
      prod.productgoal) goal_text=$text; goal_key=$key ;;
      prod.outcome) dod_key=$key; outcome_list=$text ;;
      prod.output) dod_key=$key; output_list=$text ;;
      prod.dod) dod_key=$key; dod_list=$text ;;
      sprint.sprint) sprint_text=$text; sprint_key=$key ;;
      sprint.risks) risk_key=$key; risk_list=$text ;;
      meta.lang) is_zh_doc=1 ;;
    esac
  done <<EOF
$res
EOF

  product=
  case $product_text in '' | '<'*'>') ;; *) product=$product_text ;; esac
  goal=
  case $goal_text in '' | '<'*'>') ;; *) goal=$goal_text ;; esac
  sprint=
  if [ "$n_sprints" -eq 1 ]; then
    case $sprint_text in '' | '<'*'>') ;; *) sprint=$sprint_text ;; esac
  else
    risk_list=; risk_key=
  fi
  has_dod=
  [ -n "$outcome_list$output_list$dod_list" ] && has_dod=1

  if [ -z "$product$goal$has_dod$sprint$risk_list" ]; then
    if [ "$__rmulti" = 1 ]; then
      if [ "$is_zh_doc" = 1 ]; then
        if [ "$__rtrack" = "." ]; then
          rendered_out="当前 Scrum 轨道：.（所有 scrum/ 操作均按 scrum/ 解析；勿读写其他子产品的 scrum/；跨会话 start_session 须带 Active Scrum track: .；当前产品日志尚未填写承诺条目）"
        else
          rendered_out="当前 Scrum 轨道：$__rtrack（所有 scrum/ 操作均按 $__scrum_prefix/ 解析；勿读写仓根或其他产品的 scrum/ 及仓根 ScrumBoard.html；跨会话 start_session 须带 Active Scrum track: $__rtrack；当前产品日志尚未填写承诺条目）"
        fi
      else
        if [ "$__rtrack" = "." ]; then
          rendered_out="Active Scrum track: . (resolve all scrum/ operations under scrum/; do not read or write sibling sub-products' scrum/; include Active Scrum track: . on start_session; no commitments filled in product log yet)"
        else
          rendered_out="Active Scrum track: $__rtrack (resolve all scrum/ operations under $__scrum_prefix/; do not read or write root or other products' scrum/ or root ScrumBoard.html; include Active Scrum track: $__rtrack on start_session; no commitments filled in product log yet)"
        fi
      fi
    fi
    return 0
  fi

  key=
  [ -n "$product" ] && key=$product_key
  [ -z "$key" ] && [ -n "$goal" ] && key=$goal_key
  [ -z "$key" ] && [ -n "$has_dod" ] && key=$dod_key
  [ -z "$key" ] && [ -n "$sprint" ] && key=$sprint_key
  [ -z "$key" ] && [ -n "$risk_list" ] && key=$risk_key

  case $key in
    承诺 | 护栏 | 风险)
      head_line='本项目日志里的承诺（原文）：'
      colon='：' open='（' close='）'
      dod_hint="（DoD 护栏的信号与标准细则见 $__scrum_prefix/ProductBacklog.md §1.3）"
      risk_label='本期风险'
      many_sprints_pre='有 ' many_sprints_post=' 个冲刺开着，见看板'
      if [ "$__rtrack" = "." ]; then
        track_banner="当前 Scrum 轨道：.（所有 scrum/ 操作均按 scrum/ 解析；勿读写其他子产品的 scrum/；跨会话 start_session 须带 Active Scrum track: .）"
      else
        track_banner="当前 Scrum 轨道：$__rtrack（所有 scrum/ 操作均按 $__scrum_prefix/ 解析；勿读写仓根或其他产品的 scrum/ 及仓根 ScrumBoard.html；跨会话 start_session 须带 Active Scrum track: $__rtrack）"
      fi
      ;;
    *)
      head_line="Commitments from this project's logs (verbatim):"
      colon=': ' open=' (' close=')'
      dod_hint="(See $__scrum_prefix/ProductBacklog.md §1.3 for full DoD guardrail signals and standards.)"
      risk_label='Sprint Risks'
      many_sprints_pre='' many_sprints_post=' Sprints are open; see the board'
      if [ "$__rtrack" = "." ]; then
        track_banner="Active Scrum track: . (resolve all scrum/ operations under scrum/; do not read or write sibling sub-products' scrum/; include Active Scrum track: . on start_session)"
      else
        track_banner="Active Scrum track: $__rtrack (resolve all scrum/ operations under $__scrum_prefix/; do not read or write root or other products' scrum/ or root ScrumBoard.html; include Active Scrum track: $__rtrack on start_session)"
      fi
      ;;
  esac

  if [ "$__rmulti" = 1 ]; then
    out=$track_banner$nl$head_line
  else
    out=$head_line
  fi
  [ -n "$product" ] && out=$out${nl}Product$colon$product
  [ -n "$goal" ] && out=$out${nl}Product\ Goal$colon$goal
  [ -n "$outcome_list" ] && out=$out${nl}Outcome\ Done$colon$outcome_list
  [ -n "$output_list" ] && out=$out${nl}Output\ Done$colon$output_list
  [ -n "$dod_list" ] && out=$out${nl}DoD$colon$dod_list
  [ -n "$has_dod" ] && out=$out$nl$dod_hint
  if [ "$n_sprints" -eq 1 ]; then
    __dir=${sprint_file%/*}
    __sname=${__dir##*/}
    [ -n "$sprint" ] && out=$out${nl}Sprint\ Goal$open$__sname$close$colon$sprint
    [ -n "$risk_list" ] && out=$out${nl}$risk_label$open$__sname$close$colon$risk_list
  elif [ "$n_sprints" -gt 1 ]; then
    out=$out$nl$many_sprints_pre$n_sprints$many_sprints_post
  fi
  rendered_out=$out
  return 0
}

# ---------- output emitters ----------

hook_out_buf=
append_out() {
  if [ -z "$hook_out_buf" ]; then hook_out_buf=$1
  else hook_out_buf=$hook_out_buf$nl$1; fi
}

emit_json_user_block() {
  __esc_reason=$(json_escape "$1")
  hook_out_buf="{\"decision\":\"block\",\"reason\":\"$__esc_reason\"}"
}

emit_json_pretool_deny() {
  __esc_reason=$(json_escape "$1")
  hook_out_buf="{\"hookSpecificOutput\":{\"hookEventName\":\"PreToolUse\",\"permissionDecision\":\"deny\",\"permissionDecisionReason\":\"$__esc_reason\"}}"
}

emit_json_additional_context() {
  __ev_name=$1 __ctx_text=$2
  __esc_ctx=$(json_escape "$__ctx_text")
  hook_out_buf="{\"hookSpecificOutput\":{\"hookEventName\":\"$__ev_name\",\"additionalContext\":\"$__esc_ctx\"}}"
}

emit_json_posttool_reject() {
  __esc_reason=$(json_escape "$1")
  hook_out_buf="{\"decision\":\"block\",\"reason\":\"$__esc_reason\",\"hookSpecificOutput\":{\"hookEventName\":\"PostToolUse\",\"additionalContext\":\"$__esc_reason\"}}"
}

flush_output() {
  if [ -n "$hook_out_buf" ]; then
    printf '%s\n' "$hook_out_buf"
  fi
}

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

# ---------- event handlers ----------

handle_session_start() {
  # /clear reusing session_id clears .track, .fp, and .pending before re-evaluating.
  if [ "$source" = "clear" ] && [ -n "$session" ]; then
    check_state_dir && rm -f "$state_dir/$session.track" "$state_dir/$session.fp" "$state_dir/$session.pending" 2>/dev/null
  fi

  resolve_live_repo
  __repo_rc=$?

  # Hard Invariant #1, R-02 & R-15a: check established or corrupted .track lock BEFORE any non-git fallback!
  if read_track_lock; then
    if [ "$__repo_rc" -ne 0 ] || [ "$in_git" -eq 0 ] || [ "$locked_git" != "$common_git_dir" ]; then
      __umsg=$(locked_track_unavailable_msg "$locked_track")
      write_fp_file "$state_dir/$session.fp" "$__umsg" || :
      append_out "$__umsg"
      return 0
    fi
    __lm=0
    [ "$locked_mode" = "multi" ] && __lm=1
    if ! is_locked_track_valid "$checkout_root" "$locked_track"; then
      __umsg=$(locked_track_unavailable_msg "$locked_track")
      write_fp_file "$state_dir/$session.fp" "$__umsg" || :
      append_out "$__umsg"
      return 0
    fi
    render_commitments_for_track "$checkout_root" "$locked_track" "$__lm" || return 0
    if [ -n "$rendered_out" ]; then
      write_fp_file "$state_dir/$session.fp" "$rendered_out" || :
      append_out "$rendered_out"
    else
      check_state_dir && rm -f "$state_dir/$session.fp" 2>/dev/null
    fi
    return 0
  elif [ "$track_lock_corrupt" -eq 1 ]; then
    __cmsg=$(corrupt_track_lock_msg)
    write_fp_file "$state_dir/$session.fp" "$__cmsg" || :
    append_out "$__cmsg"
    return 0
  fi

  [ "$__repo_rc" -eq 0 ] || return 0

  # Non-git legacy single-track path (only reached when session holds no .track lock)
  if [ "$in_git" -eq 0 ]; then
    render_commitments_for_track "$checkout_root" "." 0 || return 0
    if [ -n "$rendered_out" ]; then
      [ -n "$session" ] && write_fp_file "$state_dir/$session.fp" "$rendered_out" || :
      append_out "$rendered_out"
    fi
    return 0
  fi

  # No established lock yet: discover tracks.
  discover_tracks "$checkout_root"
  if [ "$manifest_state" = "invalid" ]; then
    build_multitrack_session_card "$checkout_root"
    append_out "$card_out"
    return 0
  fi
  if [ "$n_tracks" -eq 0 ]; then
    if [ "$scan_complete" -eq 0 ]; then
      build_multitrack_session_card "$checkout_root"
      append_out "$card_out"
    fi
    return 0
  fi

  # Single-root fast path: ONLY when scan_complete==1 && manifest_state!=invalid && manifest_invalid==0 && n_tracks==1 && first_track=="."
  if [ "$scan_complete" -eq 1 ] && [ "$manifest_invalid" -eq 0 ] && [ "$n_tracks" -eq 1 ] && [ "$first_track" = "." ]; then
    persist_single_root_lock SessionStart || return 0
    render_commitments_for_track "$checkout_root" "." 0 || return 0
    if [ -n "$rendered_out" ]; then
      [ -n "$session" ] && write_fp_file "$state_dir/$session.fp" "$rendered_out" || :
      append_out "$rendered_out"
    fi
    return 0
  fi

  # Multi-track (or single non-root sub-product, or incomplete scan): emit neutral card ONLY (zero Goal/DoD).
  build_multitrack_session_card "$checkout_root"
  append_out "$card_out"
  [ -n "$session" ] && [ "$source" = "startup" ] && prune_ext "$state_dir" track 1000
  [ -n "$session" ] && [ "$source" = "startup" ] && prune_ext "$state_dir" fp 200
  return 0
}

handle_user_prompt_submit() {
  resolve_live_repo
  __repo_rc=$?

  # Case 1 (Hard Invariant #1, R-02 & R-15a): check established or corrupted .track lock BEFORE non-git fallback!
  if read_track_lock; then
    if [ "$__repo_rc" -ne 0 ] || [ "$in_git" -eq 0 ] || [ "$locked_git" != "$common_git_dir" ]; then
      __umsg=$(locked_track_unavailable_msg "$locked_track")
      __fp=$state_dir/$session.fp
      if ! read_state_file "$__fp" || [ "$__umsg" != "$__state_val" ]; then
        write_fp_file "$__fp" "$__umsg" || :
        append_out "$__umsg"
      fi
      return 0
    fi
    __lm=0
    [ "$locked_mode" = "multi" ] && __lm=1

    # Validate locked track is still available in live checkout in O(depth) without full BFS (Hard Invariant #1 & #3).
    if ! is_locked_track_valid "$checkout_root" "$locked_track"; then
      __umsg=$(locked_track_unavailable_msg "$locked_track")
      parse_slash_role_prompt
      if [ -n "$slash_role" ] && [ -n "$slash_rest" ] && ! check_locked_arg_switch "$slash_rest"; then
        emit_json_user_block "当前会话已锁定 Scrum 轨道 $locked_track（当前不可用），单会话禁止切换至其他轨道（$__switch_target）。请先恢复 $locked_track 或使用 /clear 重置会话。"
        return 0
      fi
      __fp=$state_dir/$session.fp
      if ! read_state_file "$__fp" || [ "$__umsg" != "$__state_val" ]; then
        write_fp_file "$__fp" "$__umsg" || :
        append_out "$__umsg"
      fi
      return 0
    fi

    # Guard slash role command attempts to switch to another track in O(depth) (zero BFS, prose-safe).
    parse_slash_role_prompt
    if [ -n "$slash_role" ] && [ -n "$slash_rest" ]; then
      if ! check_locked_arg_switch "$slash_rest"; then
        emit_json_user_block "当前会话已锁定 Scrum 轨道 $locked_track，单会话禁止切换至其他轨道或路径（$__switch_target）。如需换角色继续当前轨道，请直接敲 /ideo-scrum:$slash_role（免重传路径）；如需处理其他产品，请新建会话或使用 /clear。"
        return 0
      fi
    fi

    render_commitments_for_track "$checkout_root" "$locked_track" "$__lm" || return 0
    __fp=$state_dir/$session.fp
    if [ -z "$rendered_out" ]; then
      [ -f "$__fp" ] && check_state_dir && rm -f "$__fp" 2>/dev/null
      return 0
    fi
    if read_state_file "$__fp"; then
      if [ "$rendered_out" != "$__state_val" ]; then
        write_fp_file "$__fp" "$rendered_out" || :
        append_out "$rendered_out"
      fi
    elif write_fp_file "$__fp" "$rendered_out"; then
      append_out "$rendered_out"
    fi
    return 0
  elif [ "$track_lock_corrupt" -eq 1 ]; then
    __cmsg=$(corrupt_track_lock_msg)
    parse_slash_role_prompt
    if [ -n "$slash_role" ]; then
      emit_json_user_block "$__cmsg"
      return 0
    fi
    __fp=$state_dir/$session.fp
    if ! read_state_file "$__fp" || [ "$__cmsg" != "$__state_val" ]; then
      write_fp_file "$__fp" "$__cmsg" || :
      append_out "$__cmsg"
    fi
    return 0
  fi

  [ "$__repo_rc" -eq 0 ] || return 0

  # Non-git legacy single-track path (only when unlocked and no corrupt .track exists)
  if [ "$in_git" -eq 0 ]; then
    render_commitments_for_track "$checkout_root" "." 0 || return 0
    if [ -n "$session" ]; then
      __fp=$state_dir/$session.fp
      if [ -z "$rendered_out" ]; then
        [ -f "$__fp" ] && check_state_dir && rm -f "$__fp" 2>/dev/null
        return 0
      fi
      if read_state_file "$__fp"; then
        if [ "$rendered_out" != "$__state_val" ]; then
          write_fp_file "$__fp" "$rendered_out" || :
          append_out "$rendered_out"
        fi
      elif write_fp_file "$__fp" "$rendered_out"; then
        append_out "$rendered_out"
      fi
    fi
    return 0
  fi

  # Case 2: No .track lock yet. Discover tracks.
  discover_tracks "$checkout_root"

  # R-05: Invalid/symlink/empty .ideo-scrum-tracks blocks Scrum slash commands while leaving ordinary chat free to fix it.
  if [ "$manifest_state" = "invalid" ]; then
    parse_slash_role_prompt
    [ -n "$slash_role" ] || return 0
    emit_json_user_block "$(manifest_invalid_msg)"
    return 0
  fi

  if [ "$n_tracks" -eq 0 ]; then
    # R-04: Incomplete scan with 0 discovered tracks still guides Scrum entrypoints (or locks an explicitly passed valid deep path).
    if [ "$scan_complete" -eq 0 ]; then
      parse_slash_role_prompt
      [ -n "$slash_role" ] || return 0
      resolve_unlocked_slash_arg
      if [ -z "$__matched_slash_arg" ]; then
        emit_json_user_block "$(incomplete_zero_tracks_msg)"
        return 0
      fi
    else
      return 0
    fi
  fi

  # Single-root fast path
  if [ "$scan_complete" -eq 1 ] && [ "$manifest_invalid" -eq 0 ] && [ "$n_tracks" -eq 1 ] && [ "$first_track" = "." ]; then
    persist_single_root_lock UserPromptSubmit || return 0
    render_commitments_for_track "$checkout_root" "." 0 || return 0
    if [ -n "$session" ]; then
      __fp=$state_dir/$session.fp
      if [ -z "$rendered_out" ]; then
        [ -f "$__fp" ] && check_state_dir && rm -f "$__fp" 2>/dev/null
        return 0
      fi
      if read_state_file "$__fp"; then
        if [ "$rendered_out" != "$__state_val" ]; then
          write_fp_file "$__fp" "$rendered_out" || :
          append_out "$rendered_out"
        fi
      elif write_fp_file "$__fp" "$rendered_out"; then
        append_out "$rendered_out"
      fi
    fi
    return 0
  fi

  # Multi-track (or incomplete scan) unlocked: NEVER scan ordinary chat for "Active Scrum track:".
  # ONLY act on leading slash role commands /ideo-scrum:(master|developer|supporter).
  parse_slash_role_prompt
  [ -n "$slash_role" ] || return 0

  build_track_cards_text "$checkout_root"
  resolve_unlocked_slash_arg

  if [ -n "$__matched_slash_arg" ] && normalize_track_arg "$__matched_slash_arg" && is_track_eligible_now "$checkout_root" "$__norm_track"; then
    __target=$__norm_track
    if [ -z "$session" ]; then
      emit_json_user_block "未能取得有效 session_id，无法持久化写入轨道锁，已按硬不变量中止锁轨。"
      return 0
    fi
    __trec="common_git_dir=$common_git_dir${nl}product_root=$__target${nl}mode=multi"
    create_track_lock_once "$state_dir/$session.track" "$__trec"
    __lrc=$?
    if [ "$__lrc" -eq 1 ]; then
      emit_json_user_block "无法持久化写入仓外轨道锁文件，已按硬不变量拒绝宣告锁轨（请检查状态目录权限）。"
      return 0
    elif [ "$__lrc" -eq 2 ]; then
      # R-01: Concurrent writer or pre-existing .track — fail closed if unreadable/incomplete/mismatched!
      if ! read_track_lock || [ -z "$locked_track" ] || [ "$locked_git" != "$common_git_dir" ]; then
        emit_json_user_block "并发锁轨校验失败：仓外轨道锁文件未就绪或归属其他仓库，已按硬不变量中止锁轨。"
        return 0
      fi
      if [ "$locked_track" != "$__target" ]; then
        emit_json_user_block "并发锁轨冲突：本会话已被先写者锁定至 $locked_track，拒绝切换至 $__target。"
        return 0
      fi
      __target=$locked_track
    fi
    render_commitments_for_track "$checkout_root" "$__target" 1 || return 0
    if [ -n "$rendered_out" ]; then
      write_fp_file "$state_dir/$session.fp" "$rendered_out" || :
      append_out "$rendered_out"
    fi
    return 0
  fi

  # R-12: Explicit guidance when user passed an existing safe directory that has no scrum/ProductBacklog.md yet.
  if [ -n "$__matched_slash_arg" ] && is_uninitialized_safe_dir "$checkout_root" "$__matched_slash_arg"; then
    if [ "$n_tracks" -gt 0 ]; then
      emit_json_user_block "该目录尚无 $__missing_pb，请先按模板创建产品日志后再锁轨（或改选已有产品轨道：$__list_inline）。"
    else
      emit_json_user_block "该目录尚无 $__missing_pb，请先按模板创建产品日志后再锁轨。"
    fi
    return 0
  fi

  if [ "$n_tracks" -eq 0 ] && [ "$scan_complete" -eq 0 ]; then
    emit_json_user_block "$(incomplete_zero_tracks_msg)"
    return 0
  fi

  # Two-Lane Hard Cut: block missing or invalid track path immediately before expanding role prompt.
  emit_json_user_block "本仓有 $n_tracks 个独立产品，敲角色命令须显式传入轨道路径（如 /ideo-scrum:$slash_role $__example_track_fmt）。可选轨道：$__list_inline。"
  return 0
}

handle_pre_tool_use() {
  resolve_live_repo
  __repo_rc=$?

  case $tool_name in
    Skill)
      is_gated_scrum_skill "$ti_skill" || return 0
      if [ -z "$agent_id" ] && [ -n "$session" ] && check_state_dir; then
        rm -f "$state_dir/$session.pending" 2>/dev/null
      fi

      # Locked session (both main session AND subagents, across both mode=multi and mode=single — R-08, R-09 & R-15a):
      if read_track_lock; then
        if [ "$__repo_rc" -ne 0 ] || [ "$in_git" -eq 0 ] || [ "$locked_git" != "$common_git_dir" ] || ! is_locked_track_valid "$checkout_root" "$locked_track"; then
          emit_json_pretool_deny "$(locked_track_unavailable_msg "$locked_track")"
          return 0
        fi
        if ! check_locked_arg_switch "$ti_args"; then
          if [ -n "$agent_id" ]; then
            emit_json_pretool_deny "父会话已锁定 Scrum 轨道 $locked_track，子代理调用 $ti_skill 禁止传入其他轨道参数（$__switch_target）；请省略 args 或传入 $locked_track。"
          else
            emit_json_pretool_deny "当前会话已锁定 Scrum 轨道 $locked_track，单会话禁止切换至 $__switch_target。继续当前轨道（含换角色或加载核心核）请省略 args 或传入 $locked_track；如需切换产品，请新建会话或使用 /clear。"
          fi
        fi
        return 0
      elif [ "$track_lock_corrupt" -eq 1 ]; then
        emit_json_pretool_deny "$(corrupt_track_lock_msg)"
        return 0
      fi

      # Unlocked subagent: never locks parent; allow through if repo is valid (or let invalid manifest block).
      [ "$__repo_rc" -eq 0 ] && [ "$in_git" -eq 1 ] || return 0

      discover_tracks "$checkout_root"
      if [ "$manifest_state" = "invalid" ]; then
        emit_json_pretool_deny "$(manifest_invalid_msg)"
        return 0
      fi

      if [ -n "$agent_id" ]; then
        return 0
      fi

      if [ "$n_tracks" -eq 0 ]; then
        if [ "$scan_complete" -eq 0 ]; then
          resolve_skill_arg "$ti_args"
          __arg1=$__skill_arg
          if [ -n "$__arg1" ] && normalize_track_arg "$__arg1" && is_track_eligible_now "$checkout_root" "$__norm_track"; then
            [ -n "$session" ] && write_state_file "$state_dir/$session.pending" "$__norm_track" && prune_ext "$state_dir" pending 200 || :
            return 0
          fi
          if [ -n "$__arg1" ] && is_uninitialized_safe_dir "$checkout_root" "$__arg1"; then
            emit_json_pretool_deny "该目录尚无 $__missing_pb，请先按模板创建产品日志后再锁轨。"
            return 0
          fi
          emit_json_pretool_deny "$(incomplete_zero_tracks_msg)"
        fi
        return 0
      fi

      # Single-root fast path: establish implicit single-root identity (validated via R-03) and allow silently.
      if [ "$scan_complete" -eq 1 ] && [ "$manifest_invalid" -eq 0 ] && [ "$n_tracks" -eq 1 ] && [ "$first_track" = "." ]; then
        persist_single_root_lock PreToolUse || return 0
        return 0
      fi

      # Multi-track unlocked: require valid track path in args.
      build_track_cards_text "$checkout_root"
      resolve_skill_arg "$ti_args"
      __arg1=$__skill_arg
      if [ -z "$__arg1" ]; then
        emit_json_pretool_deny "本仓包含多个独立产品（当前未锁轨），调用 $ti_skill 须在 args 中传入目标轨道路径（例如 args=\"$__example_track\"；用户未指明具体产品前请先询问确认，切勿猜测锁轨）。可选产品：$nl$__cards"
        return 0
      fi
      if ! normalize_track_arg "$__arg1" || ! is_track_eligible_now "$checkout_root" "$__norm_track"; then
        if is_uninitialized_safe_dir "$checkout_root" "$__arg1"; then
          emit_json_pretool_deny "该目录尚无 $__missing_pb，请先按模板创建产品日志后再锁轨（或改传以下已有可选轨道之一）：$nl$__cards"
          return 0
        fi
        emit_json_pretool_deny "轨道路径 \"$__arg1\" 无效或不符合资格（禁越界、符号链接、嵌套 .git 及测试夹具）。请改传以下可选轨道之一：$nl$__cards"
        return 0
      fi
      # R-15c: Record pending validated target so PostToolUse never mis-locks root "." if a non-root Unicode track vanishes mid-Skill.
      [ -n "$session" ] && write_state_file "$state_dir/$session.pending" "$__norm_track" && prune_ext "$state_dir" pending 200 || :
      # Valid track path: allow Skill tool to run (PostToolUse will lock & inject).
      return 0
      ;;

    mcp__ccd_session__start_session)
      # Only guard when parent session is locked in multi-track mode (or fail closed if .track is corrupt — R-15a).
      if ! read_track_lock; then
        if [ "$track_lock_corrupt" -eq 1 ]; then
          emit_json_pretool_deny "$(corrupt_track_lock_msg)"
        fi
        return 0
      fi
      [ "$locked_mode" = "multi" ] || return 0

      # Allow offer proposal cards that carry neither prompt nor background (Seam C).
      if [ "$ti_initiation" = "offer" ] && [ -z "$ti_prompt" ] && [ -z "$ti_background" ]; then
        return 0
      fi

      __combined_text=$ti_prompt$nl$ti_background
      __dirs=$(extract_active_track_directives "$__combined_text")

      # Pre-scan directives so unambiguous `Active Scrum track: none` (non-Scrum helper without leading Scrum slash cmd)
      # remains allowed even when the parent's locked Scrum track is unavailable in the current checkout (R-08).
      __only_none=0
      if [ -n "$__dirs" ]; then
        __tmp_none=0 __tmp_other=0
        while IFS='	' read -r __dc0 __dt0; do
          [ -n "$__dc0$__dt0" ] || continue
          if [ "$__dc0" = "none" ] || { [ -z "$__dc0" ] && [ "$__dt0" = "none" ]; }; then
            __tmp_none=1
          else
            __tmp_other=1
          fi
        done <<EOF
$__dirs
EOF
        if [ "$__tmp_none" -eq 1 ] && [ "$__tmp_other" -eq 0 ]; then
          parse_slash_role_prompt_text "$ti_prompt"
          if [ -z "$slash_role" ]; then
            __only_none=1
          fi
        fi
      fi
      if [ "$__only_none" -eq 1 ]; then
        return 0
      fi

      # R-08: Verify parent locked track is live & valid in the current checkout before spawning Scrum child sessions.
      if [ "$__repo_rc" -ne 0 ] || [ "$in_git" -eq 0 ] || [ "$locked_git" != "$common_git_dir" ] || ! is_locked_track_valid "$checkout_root" "$locked_track"; then
        emit_json_pretool_deny "$(locked_track_unavailable_msg "$locked_track")"
        return 0
      fi

      # R-10: Prevent child session turn-0 self-lock when prompt begins with a bare/mismatched /ideo-scrum:<role>.
      if ! check_child_prompt_leading_slash; then
        __fmt_lt=$(format_track_example "$locked_track")
        emit_json_pretool_deny "start_session 子会话首轮防自锁：prompt 首行使用了 /ideo-scrum:$__child_slash_role，但未紧跟当前锁定轨道路径（子会话为全新 session_id，裸敲角色命令会在第 0 轮被拦回）。请改为 \"/ideo-scrum:$__child_slash_role $__fmt_lt ...\" 或改用纯自然语言派工并附上 \"Active Scrum track: $locked_track\"。"
        return 0
      fi

      if [ -z "$__dirs" ]; then
        emit_json_pretool_deny "当前父会话已锁定 Scrum 轨道 $locked_track。调用 start_session 派发独立会话时，请在 prompt 或 background 中明确写入 \"Active Scrum track: $locked_track\"（若为非 Scrum 辅助会话，请写入 \"Active Scrum track: none\"）。"
        return 0
      fi

      __saw_match=0 __saw_none=0 __saw_bad=
      while IFS='	' read -r __dclause __dtok; do
        [ -n "$__dclause$__dtok" ] || continue
        if [ "$__dclause" = "<EMPTY>" ] || [ "$__dtok" = "<EMPTY>" ]; then
          __saw_bad="<空值>"
          continue
        fi
        if [ "$__dclause" = "none" ]; then
          __saw_none=1
        elif [ -n "$__dclause" ] && normalize_track_arg "$__dclause" && [ "$__norm_track" = "$locked_track" ]; then
          __saw_match=1
        elif [ -n "$__dclause" ] && normalize_track_arg "$__dclause" && { validate_track_rel "$checkout_root" "$__norm_track" 1 || [ -d "$checkout_root/$__norm_track" ]; }; then
          __saw_bad=$__dclause
        elif [ "$__dtok" = "none" ]; then
          __saw_none=1
        elif [ -n "$__dtok" ] && normalize_track_arg "$__dtok" && [ "$__norm_track" = "$locked_track" ]; then
          __saw_match=1
        else
          __saw_bad=${__dtok:-$__dclause}
        fi
      done <<EOF
$__dirs
EOF
      if [ -n "$__saw_bad" ]; then
        emit_json_pretool_deny "start_session 派工轨道冲突：父会话已锁定 $locked_track，但 prompt/background 中声明了 \"$__saw_bad\"。请统一为 \"Active Scrum track: $locked_track\"（或非 Scrum 辅助会话写 \"Active Scrum track: none\"）。"
        return 0
      fi
      if [ "$__saw_match" -eq 1 ] && [ "$__saw_none" -eq 1 ]; then
        emit_json_pretool_deny "start_session 派工轨道自相矛盾：同时出现 \"$locked_track\" 与 \"none\"，请只保留一个。"
        return 0
      fi
      if [ "$__saw_match" -eq 1 ] || [ "$__saw_none" -eq 1 ]; then
        return 0
      fi
      emit_json_pretool_deny "当前父会话已锁定 Scrum 轨道 $locked_track，请写入 \"Active Scrum track: $locked_track\" 或 \"Active Scrum track: none\"。"
      return 0
      ;;
  esac
  return 0
}

handle_post_tool_use() {
  [ "$tool_name" = "Skill" ] || return 0
  is_gated_scrum_skill "$ti_skill" || return 0

  # Hard rule: subagent Skill invocation NEVER modifies parent .track or .fp!
  [ -z "$agent_id" ] || return 0

  __pending_track=
  if [ -n "$session" ] && check_state_dir; then
    if read_state_file "$state_dir/$session.pending"; then
      __pending_track=$__state_val
    fi
    rm -f "$state_dir/$session.pending" 2>/dev/null
  fi

  resolve_live_repo
  __repo_rc=$?

  # If already locked (R-08 & R-15a: unified liveness + corrupt check + .fp deduplication):
  if read_track_lock; then
    if [ "$__repo_rc" -ne 0 ] || [ "$in_git" -eq 0 ] || [ "$locked_git" != "$common_git_dir" ] || ! is_locked_track_valid "$checkout_root" "$locked_track"; then
      __umsg=$(locked_track_unavailable_msg "$locked_track")
      __fp=$state_dir/$session.fp
      if ! read_state_file "$__fp" || [ "$__umsg" != "$__state_val" ]; then
        write_fp_file "$__fp" "$__umsg" || :
        emit_json_additional_context "PostToolUse" "$__umsg"
      fi
      return 0
    fi
    [ "$locked_mode" = "multi" ] || return 0
    render_commitments_for_track "$checkout_root" "$locked_track" 1 || return 0
    [ -n "$rendered_out" ] || return 0
    __fp=$state_dir/$session.fp
    if read_state_file "$__fp" && [ "$rendered_out" = "$__state_val" ]; then
      return 0
    fi
    write_fp_file "$__fp" "$rendered_out" || :
    emit_json_additional_context "PostToolUse" "$rendered_out"
    return 0
  elif [ "$track_lock_corrupt" -eq 1 ]; then
    emit_json_posttool_reject "$(corrupt_track_lock_msg)"
    return 0
  fi

  [ "$__repo_rc" -eq 0 ] && [ "$in_git" -eq 1 ] || return 0

  # Not locked yet: discover tracks.
  discover_tracks "$checkout_root"
  if [ "$manifest_state" = "invalid" ]; then
    emit_json_posttool_reject "$(manifest_invalid_msg)"
    return 0
  fi

  # R-07 & R-15c: Never allow implicit mode=single fast path when PreToolUse approved a non-root .pending track or ti_args requested a non-root path!
  __want_nonroot=0
  if [ -n "$__pending_track" ] && [ "$__pending_track" != "." ]; then
    __want_nonroot=1
  elif has_explicit_nonroot_skill_arg "$ti_args"; then
    __want_nonroot=1
  fi

  if [ "$scan_complete" -eq 1 ] && [ "$manifest_invalid" -eq 0 ] && [ "$n_tracks" -eq 1 ] && [ "$first_track" = "." ]; then
    if [ "$__want_nonroot" -eq 0 ]; then
      persist_single_root_lock PostToolUse || return 0
      return 0
    fi
  fi

  # Multi-track (or vanished non-root target on PostToolUse): validate args and atomically persist .track.
  resolve_skill_arg "$ti_args"
  __arg1=$__skill_arg
  if [ -z "$__arg1" ] || ! normalize_track_arg "$__arg1" || ! is_track_eligible_now "$checkout_root" "$__norm_track"; then
    if [ "$n_tracks" -eq 0 ] && [ "$scan_complete" -eq 1 ] && [ "$__want_nonroot" -eq 0 ]; then
      return 0
    fi
    __vdisp=$__pending_track
    if [ -z "$__vdisp" ] && [ -n "$ti_args" ]; then
      if normalize_track_arg "$ti_args"; then
        __vdisp=$__norm_track
      fi
    fi
    [ -z "$__vdisp" ] && __vdisp=${__arg1:-<未指定>}
    __vmsg="警告：目标 Scrum 轨道 $__vdisp 在锁轨前已失效或不可用，当前会话保持未锁轨状态（绝不静默回退仓根）；请确认轨道目录与 scrum/ProductBacklog.md 实存后重新锁轨。"
    if [ -n "$session" ]; then
      __fp=$state_dir/$session.fp
      if read_state_file "$__fp" && [ "$__vmsg" = "$__state_val" ]; then
        return 0
      fi
      write_fp_file "$__fp" "$__vmsg" || :
    fi
    emit_json_posttool_reject "$__vmsg"
    return 0
  fi
  __target=$__norm_track

  if [ -z "$session" ]; then
    emit_json_posttool_reject "警告：未能取得有效 session_id，无法持久化写入轨道锁，当前会话尚未锁轨（已按硬不变量拒绝宣告锁轨）。"
    return 0
  fi

  __trec="common_git_dir=$common_git_dir${nl}product_root=$__target${nl}mode=multi"
  create_track_lock_once "$state_dir/$session.track" "$__trec"
  __lrc=$?
  if [ "$__lrc" -eq 1 ]; then
    emit_json_posttool_reject "警告：仓外轨道锁持久化写入失败，当前会话未锁轨（已按硬不变量拒绝宣告锁轨，请检查状态目录权限）。"
    return 0
  elif [ "$__lrc" -eq 2 ]; then
    # R-01: Concurrent writer or pre-existing .track — fail closed if unreadable, empty, or mismatched!
    if ! read_track_lock || [ -z "$locked_track" ] || [ "$locked_git" != "$common_git_dir" ]; then
      emit_json_posttool_reject "并发锁轨校验失败：仓外轨道锁文件未就绪或归属其他仓库，当前会话未锁轨（绝不回退仓根）。"
      return 0
    fi
    if [ "$locked_track" != "$__target" ]; then
      emit_json_posttool_reject "并发锁轨冲突：本会话已被先写者锁定至 $locked_track，拒绝切换至 $__target。"
      return 0
    fi
    __target=$locked_track
  fi

  render_commitments_for_track "$checkout_root" "$__target" 1 || return 0
  [ -n "$rendered_out" ] || return 0
  # Synchronously write .fp so the next UserPromptSubmit does NOT double-inject.
  write_fp_file "$state_dir/$session.fp" "$rendered_out" || :
  emit_json_additional_context "PostToolUse" "$rendered_out"
  return 0
}

handle_subagent_start() {
  # Seam B & R-12 filter: skip advisor, pure search, built-in docs, statusline, blind-test stranger/reader personas, and empty internal agent_type.
  case $agent_type in
    '' | Explore | claude-code-guide | statusline-setup | *:advisor | advisor | \
    first-time-* | *stranger* | *reader*)
      return 0
      ;;
  esac

  resolve_live_repo
  __repo_rc=$?

  if ! read_track_lock; then
    if [ "$track_lock_corrupt" -eq 1 ]; then
      emit_json_additional_context "SubagentStart" "$(corrupt_track_lock_msg)"
    fi
    return 0
  fi
  [ "$locked_mode" = "multi" ] || return 0

  if [ "$__repo_rc" -ne 0 ] || [ "$in_git" -eq 0 ] || [ "$locked_git" != "$common_git_dir" ] || ! is_locked_track_valid "$checkout_root" "$locked_track"; then
    emit_json_additional_context "SubagentStart" "$(locked_track_unavailable_msg "$locked_track")"
    return 0
  fi

  render_commitments_for_track "$checkout_root" "$locked_track" 1 || return 0
  [ -n "$rendered_out" ] || return 0
  emit_json_additional_context "SubagentStart" "$rendered_out"
  return 0
}

# ---------- main ----------

main() {
  nl='
'
  raw_stdin=$(cat 2>/dev/null || true)
  parse_hook_json
  case $event in
    SessionStart | UserPromptSubmit | PreToolUse | PostToolUse | SubagentStart) ;;
    *) return 0 ;;
  esac

  state_base=${CLAUDE_PLUGIN_DATA:-${TMPDIR:-${TEMP:-/tmp}}}
  state_dir=$state_base/ideo-scrum-commitments

  __comm_flag=$(printf '%s' "${IDEO_SCRUM_COMMITMENTS:-}" | LC_ALL=C awk '
    { buf = (NR == 1 ? $0 : buf "\n" $0) }
    END {
      sub(/^[ \t\r\n]+/, "", buf)
      sub(/[ \t\r\n]+$/, "", buf)
      printf "%s", buf
    }
  ')
  if [ "$__comm_flag" != "off" ]; then
    case $event in
      SessionStart) handle_session_start ;;
      UserPromptSubmit) handle_user_prompt_submit ;;
      PreToolUse) handle_pre_tool_use ;;
      PostToolUse) handle_post_tool_use ;;
      SubagentStart) handle_subagent_start ;;
    esac
  fi

  # Compact role hint stays active even when IDEO_SCRUM_COMMITMENTS=off (unchanged contract).
  if [ "$event" = SessionStart ] && [ "$source" = compact ]; then
    __hint=$(emit_compact_role_hint)
    [ -n "$__hint" ] && append_out "$__hint"
  fi

  flush_output
  return 0
}

main 2>/dev/null
exit 0
