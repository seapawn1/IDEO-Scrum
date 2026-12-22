#!/bin/sh
# IDEO-Scrum: put the commitments written in this project's logs (Product, Product Goal, section 1.3 DoD
# guardrails, the open Sprint Goal, and section 1.2 Sprint Risks) into Claude's context, and on
# SessionStart(compact) remind the active role (detected from transcript_path) to check and reload only
# missing or truncated core skills.
#
# Runs on SessionStart and UserPromptSubmit (see hooks.json):
#   - top-level hook JSON fields (hook_event_name, session_id, source, transcript_path) are decoded in one
#     LC_ALL=C awk pass regardless of key order or prompt content;
#   - commitments are read in one LC_ALL=C awk pass over scrum/ProductBacklog.md and any single open
#     scrum/sprint-*/SprintBacklog.md. Switch commitments off with IDEO_SCRUM_COMMITMENTS=off;
#   - SessionStart(compact) role detection scans transcript_path in a two-stage LC_ALL=C awk pass and prints
#     its conditional reminder outside the commitments fingerprint (.fp) so UserPromptSubmit is unaffected.
#
# It prints nothing on error and always exits 0.

# Normalize directory path $1 into __path: fold backslashes only on Windows or drive/UNC paths.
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

# Walk up from $1 until a directory holds scrum/ProductBacklog.md; put it in __root.
# Returns 0 when found, 2 when starting directory $1 is unavailable, or 1 when an inner .git boundary
# or filesystem root is reached without finding it. Does not follow symlinks.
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
    if [ -d "$__base/scrum" ] && [ ! -L "$__base/scrum" ] && [ -f "$__base/scrum/ProductBacklog.md" ] && [ ! -L "$__base/scrum/ProductBacklog.md" ]; then
      __root=$__base
      return 0
    fi
    if [ -e "$__base/.git" ] || [ -L "$__base/.git" ]; then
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

# Normalize file path $1 into __path: fold backslashes only on Windows or drive/UNC paths (preserve trailing slash).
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

# Decode depth-1 JSON fields hook_event_name, session_id, source, and transcript_path from stdin (last value wins).
parse_hook_json() {
  event= session= source= transcript_path=
  __meta=$(LC_ALL=C awk '
    function is_meta_key(k) {
      return (k == "hook_event_name" || k == "session_id" || k == "source" || k == "transcript_path")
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
      n = length(buf); depth = 0; in_str = 0; esc = 0; mode = ""; cur = ""; key = ""
      for (i = 1; i <= n; i++) {
        c = substr(buf, i, 1)
        if (in_str) {
          want = (depth == 1 && (mode == "key" || (mode == "val_str" && is_meta_key(key))))
          if (esc) {
            if (want) {
              if (c == "\"" || c == "\\" || c == "/") cur = cur c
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
              key = cur
              mode = "colon"
            } else if (depth == 1 && mode == "val_str") {
              if (is_meta_key(key)) {
                gsub(/[\t\r\n]/, "?", cur)
                print key "\t=" cur
              }
              mode = "after"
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
          continue
        }
        if (c == "{") {
          if (depth == 1 && mode == "val") {
            if (is_meta_key(key)) print key "\t!"
            mode = "other"
          }
          depth++
          if (depth == 1) mode = "key"
          continue
        }
        if (c == "}") { if (depth == 1) mode = "done"; depth--; continue }
        if (c == "[") {
          if (depth == 1 && mode == "val") {
            if (is_meta_key(key)) print key "\t!"
            mode = "other"
          }
          depth++
          continue
        }
        if (c == "]") { depth--; continue }
        if (depth == 1) {
          if (mode == "colon" && c == ":") { mode = "val"; continue }
          if (c == ",") { mode = "key"; key = ""; continue }
          if (mode == "val") {
            if (is_meta_key(key)) print key "\t!"
            mode = "other"
            continue
          }
        }
      }
    }
  ')
  while IFS='	' read -r __k __v; do
    __val=
    case $__v in
      =*) __val=${__v#=} ;;
      *) __val= ;;
    esac
    case $__k in
      hook_event_name)
        event=
        case $__val in
          '' | *[!A-Za-z]*) ;;
          *) event=$__val ;;
        esac
        ;;
      session_id)
        session=
        case $__val in
          '' | .* | *[!A-Za-z0-9._-]*) ;;
          *)
            if [ "${#__val}" -le 128 ]; then
              session=$__val
            fi
            ;;
        esac
        ;;
      source)
        source=
        case $__val in
          '' | *[!a-z_]*) ;;
          *) source=$__val ;;
        esac
        ;;
      transcript_path)
        transcript_path=$__val
        ;;
    esac
  done <<EOF
$__meta
EOF
}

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

# Non-creating guard: state_dir itself must already exist as a non-symlink directory owned by the current effective user.
check_state_dir() {
  [ -d "$state_dir" ] && [ ! -L "$state_dir" ] && [ -O "$state_dir" ]
}

# Verify state_base is a resolvable directory (allowing system symlinks such as macOS /tmp -> /private/tmp),
# while requiring state_dir itself to be a non-symlink directory owned by the current effective user.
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

# Read a regular non-symlink state file $1 inside verified $state_dir into __state_val (preserving internal newlines).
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

# Atomically write $2 into regular non-symlink state file $1 inside verified $state_dir.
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

# Keep the 200 newest regular non-symlink *.$2 state files of $1 (always preserving the active session's file; ignoring symlinks).
prune_ext() {
  ensure_state_dir || return 0
  __prune_dir=$1 __ext=$2 __keep=${session:+$session.$2}
  __reg_count=0
  for __cand in "$__prune_dir"/*."$__ext"; do
    case ${__cand##*/} in
      .tmp.*) continue ;;
    esac
    if [ -f "$__cand" ] && [ ! -L "$__cand" ]; then
      __reg_count=$((__reg_count + 1))
    fi
  done
  [ "$__reg_count" -le 200 ] && return 0
  __max_other=200
  if [ -n "$__keep" ] && [ -f "$__prune_dir/$__keep" ] && [ ! -L "$__prune_dir/$__keep" ]; then
    __max_other=199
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
    if [ -n "$__keep" ] && [ "$f" = "$__keep" ]; then
      continue
    fi
    __kept=$((__kept + 1))
    if [ "$__kept" -gt "$__max_other" ]; then
      [ -f "$__pf" ] && [ ! -L "$__pf" ] && rm -f "$__pf" 2>/dev/null
    fi
  done
}

emit_commitments() {
  [ "$IDEO_SCRUM_COMMITMENTS" = "off" ] && return 0

  find_root_set "$PWD"
  __rc=$?
  if [ "$__rc" -eq 0 ]; then
    root=$__root
  elif [ "$__rc" -eq 2 ] && find_root_set "$CLAUDE_PROJECT_DIR"; then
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

  # One LC_ALL=C awk pass over the logs: skip code fences, bound commitments to Chapter 1 / §1.3 DoD.
  res=$(LC_ALL=C awk '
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
      rest = line
      sub(/^[ \t]*\*\*/, "", rest)
      if (!match(rest, /^[^*]+\*\*/)) return ""
      inner = trim(substr(rest, 1, RLENGTH - 2))
      tail = trim(substr(rest, RLENGTH + 1))
      low_b = tolower(inner)
      cand = ""
      if (low_b ~ /^outcome done($|[ \t:(-]|\357\274\232|\357\274\210|\342\200\224)/ || inner ~ /^结果完成($|[ \t:(-]|\357\274\232|\357\274\210|\342\200\224)/) {
        cand = "outcome"
      } else if (low_b ~ /^output done($|[ \t:(-]|\357\274\232|\357\274\210|\342\200\224)/ || inner ~ /^产出完成($|[ \t:(-]|\357\274\232|\357\274\210|\342\200\224)/) {
        cand = "output"
      } else {
        return ""
      }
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
        __s = $0
        sub(/^ ? ? ?/, "", __s)
        sub(/[ \t]+$/, "", __s)
        if (length(__s) >= fence_len) {
          if ((fence_ch == "`" && __s ~ /^````*$/) || (fence_ch == "~" && __s ~ /^~~~~*$/)) {
            fence_ch = ""; fence_len = 0
          }
        }
        next
      }
      if (match($0, /^ ? ? ?````*/)) {
        __sp = lead_spaces($0)
        if (RLENGTH - __sp >= 3 && index(substr($0, RLENGTH + 1), "`") == 0) {
          leave_table()
          fence_ch = "`"; fence_len = RLENGTH - __sp
          next
        }
      } else if (match($0, /^ ? ? ?~~~~*/)) {
        __sp = lead_spaces($0)
        if (RLENGTH - __sp >= 3) {
          leave_table()
          fence_ch = "~"; fence_len = RLENGTH - __sp
          next
        }
      }
      if (past_ch1) next
      if (match($0, /^#{1,6}[ \t]+/)) {
        leave_table()
        __hashes = substr($0, 1, RLENGTH)
        sub(/[ \t]+$/, "", __hashes)
        __lvl = length(__hashes)
        __htext = trim(substr($0, RLENGTH + 1))
        sub(/[ \t]+#+[ \t]*$/, "", __htext)
        if (dod_lvl > 0 && __lvl <= dod_lvl) dod_lvl = 0
        if (is_past_ch1(__htext, __lvl, ch1_lvl, dod_lvl, cur == "sprint")) {
          past_ch1 = 1; dod_lvl = 0; section = ""; sub_kind = ""; tbl = ""
          next
        }
        if (ch1_lvl == 0 && is_ch1_heading(__htext, __lvl)) ch1_lvl = __lvl
        low = tolower(__htext)
        if (cur == "sprint") {
          if (low ~ /sprint goal/ || __htext ~ /冲刺目标/) {
            section = "sprint"; sub_kind = ""; tbl = ""; got_row = 0
          } else if (low ~ /(^|[^a-z])(risks?|fear)([^a-z]|$)/ || __htext ~ /风险|恐惧/) {
            section = "risks"; sub_kind = "risks"
            tbl = ("risks" in done_sub) ? "done" : "await_hdr"
            got_row = 0
          } else {
            section = ""; sub_kind = ""; tbl = ""; got_row = 0
          }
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
          if (low ~ /outcome done/ || __htext ~ /结果完成/) {
            section = "dod"; sub_kind = "outcome"
            tbl = ("outcome" in done_sub) ? "done" : "await_hdr"
            got_row = 0
          } else if (low ~ /output done/ || __htext ~ /产出完成/) {
            section = "dod"; sub_kind = "output"
            tbl = ("output" in done_sub) ? "done" : "await_hdr"
            got_row = 0
          } else {
            section = ""; sub_kind = ""; tbl = ""; got_row = 0
          }
        } else if (low ~ /product goal/ || __htext ~ /产品目标/) {
          section = "productgoal"; sub_kind = ""; tbl = ""
        } else if (low !~ /product backlog/ && (low ~ /product/ || __htext ~ /产品/)) {
          section = "product"; sub_kind = ""; tbl = ""
        } else {
          section = ""; sub_kind = ""; tbl = ""
        }
        next
      }
      if (section == "dod") {
        __bkind = match_bold_dod($0)
        if (__bkind != "") {
          leave_table()
          sub_kind = __bkind
          tbl = (__bkind in done_sub) ? "done" : "await_hdr"
          next
        }
        if ($0 !~ /^\|/) {
          if (tbl == "in_rows" || tbl == "await_sep" || tbl == "skip_tbl") leave_table()
          next
        }
        if (tbl == "done" || tbl == "skip_tbl") next
        if (tbl == "await_hdr") {
          if (first_two_cells($0) && __has_c2 && (__c1 == "护栏" || __c1 == "Guardrail")) {
            hdr_key = __c1
            if (sub_kind == "auto") {
              low2 = tolower(__c2)
              if (low2 ~ /signal/ || __c2 ~ /信号/) eff_sub = "outcome"
              else if (low2 ~ /standard/ || __c2 ~ /标准/) eff_sub = "output"
              else eff_sub = "dod"
            } else {
              eff_sub = sub_kind
            }
            if (eff_sub in done_sub) tbl = "skip_tbl"
            else tbl = "await_sep"
          } else {
            tbl = "skip_tbl"
          }
          next
        }
        if (tbl == "await_sep") {
          if ($0 ~ /^\|([ \t]*:?-+:?[ \t]*\|)+[ \t]*$/) {
            tbl = "in_rows"; got_row = 0
          } else {
            tbl = "skip_tbl"
          }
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
        if ($0 !~ /^\|/) {
          if (tbl == "in_rows" || tbl == "await_sep" || tbl == "skip_tbl") leave_table()
          next
        }
        if (tbl == "done" || tbl == "skip_tbl") next
        if (tbl == "await_hdr") {
          if (first_two_cells($0) && __has_c2 && (__c1 == "风险" || __c1 == "Risk") && __c2 != "") {
            hdr_key = __c1
            tbl = ("risks" in done_sub) ? "skip_tbl" : "await_sep"
          } else {
            tbl = "skip_tbl"
          }
          next
        }
        if (tbl == "await_sep") {
          if ($0 ~ /^\|([ \t]*:?-+:?[ \t]*\|)+[ \t]*$/) {
            tbl = "in_rows"; got_row = 0
          } else {
            tbl = "skip_tbl"
          }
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
        key = $0
        sub(/^\|[ \t]*/, "", key)
        sub(/[ \t]*\|.*$/, "", key)
        text = $0
        sub(/^\|[ \t]*(承诺|Commitment)[ \t]*\|[ \t]*/, "", text)
        sub(/[ \t]*\|[ \t]*$/, "", text)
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
      if (n_risk > 0) {
        s = risk_arr[1]
        for (i = 2; i <= n_risk; i++) s = s sep risk_arr[i]
        printf "sprint\trisks\t%s\t%s\n", risk_key, s
      }
    }' "$@")

  product_text= goal_text= product_key= goal_key= dod_key= sprint_text= sprint_key= risk_key= risk_list=
  outcome_list= output_list= dod_list=
  while IFS='	' read -r cur kind key text; do
    case $cur.$kind in
      prod.product) product_text=$text; product_key=$key ;;
      prod.productgoal) goal_text=$text; goal_key=$key ;;
      prod.outcome) dod_key=$key; outcome_list=$text ;;
      prod.output) dod_key=$key; output_list=$text ;;
      prod.dod) dod_key=$key; dod_list=$text ;;
      sprint.sprint) sprint_text=$text; sprint_key=$key ;;
      sprint.risks) risk_key=$key; risk_list=$text ;;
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
  sprint=
  if [ "$n_sprints" -eq 1 ]; then
    case $sprint_text in
      '' | '<'*'>') ;;
      *) sprint=$sprint_text ;;
    esac
  else
    risk_list=
    risk_key=
  fi
  has_dod=
  [ -n "$outcome_list$output_list$dod_list" ] && has_dod=1
  [ -n "$product$goal$has_dod$sprint$risk_list" ] || return 0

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
      dod_hint='（DoD 护栏的信号与标准细则见 scrum/ProductBacklog.md §1.3）'
      risk_label='本期风险'
      many_sprints_pre='有 ' many_sprints_post=' 个冲刺开着，见看板'
      ;;
    *)
      head_line="Commitments from this project's logs (verbatim):"
      colon=': ' open=' (' close=')'
      dod_hint='(See scrum/ProductBacklog.md §1.3 for full DoD guardrail signals and standards.)'
      risk_label='Sprint Risks'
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
    __dir=${sprint_file%/*}
    __sname=${__dir##*/}
    [ -n "$sprint" ] && out=$out${nl}Sprint\ Goal$open$__sname$close$colon$sprint
    [ -n "$risk_list" ] && out=$out$nl$risk_label$open$__sname$close$colon$risk_list
  elif [ "$n_sprints" -gt 1 ]; then
    out=$out$nl$many_sprints_pre$n_sprints$many_sprints_post
  fi

  # SessionStart always injects; UserPromptSubmit injects only when commitments changed since last injection.
  inject=0
  if [ -z "$session" ]; then
    [ "$event" = SessionStart ] && inject=1
  else
    state=$state_dir/$session.fp
    case $event in
      SessionStart)
        inject=1
        write_state_file "$state" "$out" || :
        [ "$source" = startup ] && prune_ext "$state_dir" fp
        ;;
      UserPromptSubmit)
        if read_state_file "$state"; then
          if [ "$out" != "$__state_val" ]; then
            inject=1
            write_state_file "$state" "$out" || :
          fi
        elif write_state_file "$state" "$out"; then
          inject=1
        fi
        ;;
    esac
  fi
  [ "$inject" -eq 1 ] && printf '%s\n' "$out"
  return 0
}

main() {
  nl='
'
  parse_hook_json
  case $event in
    SessionStart | UserPromptSubmit) ;;
    *) return 0 ;;
  esac

  state_base=${CLAUDE_PLUGIN_DATA:-${TMPDIR:-/tmp}}
  state_dir=$state_base/ideo-scrum-commitments

  emit_commitments
  if [ "$event" = SessionStart ] && [ "$source" = compact ]; then
    emit_compact_role_hint
  fi
  return 0
}

main 2>/dev/null
exit 0
