# IDEO-Scrum hook library: compact.sh (pure POSIX sh, LF-only; sourced by ../commitments.sh)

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
