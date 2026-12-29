# IDEO-Scrum hook library: handlers.sh (pure POSIX sh, LF-only; sourced by ../commitments.sh)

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
