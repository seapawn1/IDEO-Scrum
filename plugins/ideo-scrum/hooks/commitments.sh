#!/bin/sh
# IDEO-Scrum: put the commitments written in this project's logs (Product, Product Goal, section 1.3 DoD
# guardrails, the open Sprint Goal, and section 1.2 Sprint Risks) into Claude's context, enforce single-session
# Scrum track locking across multi-product Git monorepos and worktrees, and on SessionStart(compact) remind
# active roles (detected from transcript_path) to verify and reload only missing or truncated core skills.
#
# Runs on SessionStart, UserPromptSubmit, PreToolUse(Skill|start_session), PostToolUse(Skill), and SubagentStart.
# Pure POSIX sh + LC_ALL=C awk (zero `find`, LF-only); prints nothing on unexpected error and always exits 0.

# Resolve this entrypoint's directory with 0 forks (folding Windows backslashes when present).
__self=$0
__fold_self=0
if [ "${OS:-}" = "Windows_NT" ] || [ -n "${MSYSTEM:-}" ]; then
  __fold_self=1
else
  case $__self in
    [A-Za-z]:* | '\\'*) __fold_self=1 ;;
  esac
fi
if [ "$__fold_self" = 1 ]; then
  while :; do
    case $__self in
      *\\*) __self=${__self%%\\*}/${__self#*\\} ;;
      *) break ;;
    esac
  done
fi
case $__self in
  */*)
    HOOK_DIR=${__self%/*}
    [ -n "$HOOK_DIR" ] || HOOK_DIR=/
    ;;
  *) HOOK_DIR=. ;;
esac

# Load all 8 cohesive library modules in order; fail closed silently (exit 0, empty stdout/stderr) if any is absent.
for __mod in path json compact state tracks render routing handlers; do
  __lib=${HOOK_DIR%/}/lib/$__mod.sh
  [ -f "$__lib" ] && [ -r "$__lib" ] || exit 0
  command . "$__lib" 2>/dev/null || exit 0
done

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
