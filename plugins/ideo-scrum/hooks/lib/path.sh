# IDEO-Scrum hook library: path.sh (pure POSIX sh, LF-only; sourced by ../commitments.sh)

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
