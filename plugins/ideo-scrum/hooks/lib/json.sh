# IDEO-Scrum hook library: json.sh (pure POSIX sh, LF-only; sourced by ../commitments.sh)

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
