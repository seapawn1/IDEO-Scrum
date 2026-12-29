# IDEO-Scrum hook library: state.sh (pure POSIX sh, LF-only; sourced by ../commitments.sh)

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
