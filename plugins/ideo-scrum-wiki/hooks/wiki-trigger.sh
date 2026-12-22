#!/bin/sh
# IDEO-Scrum Wiki companion trigger:
# - PostToolUse(Skill): when scrum-kernel or sprint-kernel is loaded, emit PostToolUse additionalContext
#   telling Claude to load ideo-scrum-wiki:wiki next (zero output on unrelated Skill calls).
# - SessionStart: when IDEO_SCRUM_RULES=off, instruct headless control runs not to invoke ideo-scrum-wiki:wiki;
#   on source=="compact", scan transcript_path (two-stage LC_ALL=C awk) and emit a conditional check reminder
#   only when the session activated an ideo-scrum role, invoked scrum-kernel/sprint-kernel/wiki, or modified
#   scrum/ files via Edit/Write/NotebookEdit (silent otherwise).
# Always exits 0.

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

input=$(cat 2>/dev/null || true)
[ -z "$input" ] && exit 0

ev= src= sk= tp=
parsed=$(printf '%s' "$input" | LC_ALL=C awk '
  function is_top_key(k) {
    return (k == "hook_event_name" || k == "source" || k == "transcript_path")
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
        want = ((depth == 1 && (mode == "key" || (mode == "val_str" && is_top_key(key)))) || (in_ti && depth == 2 && (ti_mode == "key" || (ti_mode == "val_str" && ti_key == "skill"))))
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
            if (is_top_key(key)) {
              gsub(/[\t\r\n]/, "?", cur)
              print key "\t=" cur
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
              print "tool_input.skill\t=" cur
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
  __val=
  case $__v in
    =*) __val=${__v#=} ;;
    *) __val= ;;
  esac
  case $__k in
    hook_event_name) ev=$__val ;;
    source) src=$__val ;;
    transcript_path) tp=$__val ;;
    tool_input.skill) sk=$__val ;;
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
  [ -n "$tp" ] || exit 0
  norm_file "$tp"
  __tp=$__path
  [ -n "$__tp" ] && [ -f "$__tp" ] && [ ! -L "$__tp" ] && [ -r "$__tp" ] || exit 0

  hit=$(LC_ALL=C awk '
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
    function is_wiki_skill(sk) {
      return (sk == "ideo-scrum:master" || sk == "master" || sk == "ideo-scrum:developer" || sk == "developer" || sk == "ideo-scrum:supporter" || sk == "supporter" || sk == "ideo-scrum:scrum-kernel" || sk == "scrum-kernel" || sk == "ideo-scrum:sprint-kernel" || sk == "sprint-kernel" || sk == "ideo-scrum-wiki:wiki" || sk == "wiki")
    }
    function is_scrum_path(p,    s) {
      if (p == "") return 0
      s = p
      gsub(/\\/, "/", s)
      return (s ~ /(^|\/)scrum(\/|$)/) ? 1 : 0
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
        else if (ckey == "message") { msg_role = ""; line_user_role = ""; line_asst_hit = 0 }
      } else if (cctx == "msg") {
        if (ckey == "role") msg_role = ""
        else if (ckey == "content") { line_user_role = ""; line_asst_hit = 0 }
      } else if (cctx == "blk") {
        if (ckey == "type") blk_type = ""
        else if (ckey == "name") blk_name = ""
        else if (ckey == "input") { inp_skill = ""; inp_file_path = ""; inp_notebook_path = "" }
      } else if (cctx == "blk_input") {
        if (ckey == "skill") inp_skill = ""
        else if (ckey == "file_path") inp_file_path = ""
        else if (ckey == "notebook_path") inp_notebook_path = ""
      }
    }
    {
      sub(/\r$/, "")
      # Stage 1: coarse C-speed substring pre-filter (skips >99.9% of non-candidate lines on multi-MB transcripts).
      # Real CC transcripts do not \uXXXX-escape ASCII tool/command literals.
      cand_skill = ((index($0, "command-name") > 0 || index($0, "\"Skill\"") > 0) && (index($0, "master") > 0 || index($0, "developer") > 0 || index($0, "supporter") > 0 || index($0, "scrum-kernel") > 0 || index($0, "sprint-kernel") > 0 || index($0, "wiki") > 0))
      cand_write = ((index($0, "\"Edit\"") > 0 || index($0, "\"Write\"") > 0 || index($0, "\"NotebookEdit\"") > 0) && index($0, "scrum") > 0)
      if (!cand_skill && !cand_write) next

      # Stage 2: strict character-level JSON object parser on candidate lines.
      n = length($0)
      depth = 0; in_str = 0; esc = 0; in_prim = 0; prim = ""; done_root = 0; json_err = 0
      top_type = ""; top_is_meta = 0; top_is_sidechain = 0; top_is_compact_summary = 0
      msg_role = ""; line_user_role = ""; line_asst_hit = 0
      blk_type = ""; blk_name = ""; inp_skill = ""; inp_file_path = ""; inp_notebook_path = ""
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
                  line_asst_hit = 0
                }
              } else if (ctx[depth] == "blk") {
                if (key[depth] == "type") blk_type = val
                else if (key[depth] == "name") blk_name = val
                else clear_for_non_str("blk", key[depth])
              } else if (ctx[depth] == "blk_input") {
                if (key[depth] == "skill") inp_skill = val
                else if (key[depth] == "file_path") inp_file_path = val
                else if (key[depth] == "notebook_path") inp_notebook_path = val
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
            nctx = "msg"; msg_role = ""; line_user_role = ""; line_asst_hit = 0
          } else if (ctx[depth] == "msg_content_arr") {
            nctx = "blk"; blk_type = ""; blk_name = ""; inp_skill = ""; inp_file_path = ""; inp_notebook_path = ""
          } else if (ctx[depth] == "blk" && key[depth] == "input") {
            nctx = "blk_input"; inp_skill = ""; inp_file_path = ""; inp_notebook_path = ""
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
            nctx = "msg_content_arr"; line_user_role = ""; line_asst_hit = 0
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
          if (ctx[depth] == "blk" && blk_type == "tool_use") {
            if (blk_name == "Skill" && is_wiki_skill(inp_skill)) {
              line_asst_hit = 1
            } else if ((blk_name == "Edit" || blk_name == "Write") && is_scrum_path(inp_file_path)) {
              line_asst_hit = 1
            } else if (blk_name == "NotebookEdit" && (is_scrum_path(inp_notebook_path) || is_scrum_path(inp_file_path))) {
              line_asst_hit = 1
            }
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
            } else if ((ctx[depth] == "top" && key[depth] == "type") || (ctx[depth] == "msg" && key[depth] == "role") || (ctx[depth] == "blk" && (key[depth] == "type" || key[depth] == "name")) || (ctx[depth] == "blk_input" && (key[depth] == "skill" || key[depth] == "file_path" || key[depth] == "notebook_path"))) {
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
          if ((top_type == "user" && (msg_role == "" || msg_role == "user") && line_user_role != "") || (top_type == "assistant" && (msg_role == "" || msg_role == "assistant") && line_asst_hit)) {
            hit = 1
            exit
          }
        }
      }
    }
    END {
      if (hit) print "1"
    }
  ' < "$__tp" 2>/dev/null)

  if [ "$hit" = "1" ]; then
    printf '%s\n' 'ideo-scrum-wiki (compact): check whether the full instructions of `ideo-scrum-wiki:wiki` remain intact in your compacted context. A summary or prior invocation record does not count as the full body. Skip reloading if its full body is already present; invoke `Skill` for `ideo-scrum-wiki:wiki` only if it is missing or truncated, and re-read `_index.md` and any previously Read topic nodes on demand before acting.'
  fi
fi

exit 0
