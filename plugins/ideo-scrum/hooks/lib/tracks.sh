# IDEO-Scrum hook library: tracks.sh (pure POSIX sh, LF-only; sourced by ../commitments.sh)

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
        if (low_h ~ /^(context|architecture|stakeholders|product[ \t]+backlog[ \t]+items|backlog[ \t]+items)[ \t]*($|[:(\/-]|\357\274\232|\357\274\210|\342\200\224|\342\200\223)/) return 1
        if (htext ~ /^(背景|上下文|架构|利益相关者|产品待办(事项|列表)?|产品日志条目|待办(事项|列表)?)[ \t]*($|[:(\/-]|\357\274\232|\357\274\210|\342\200\224|\342\200\223)/) return 1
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
      fence_ch = ""; fence_len = 0; past_ch1 = 0; ch1_lvl = 0; in_prod = 0; prod_lvl = 0; seen_prod_tbl = 0; done_prod = 0; found = ""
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
        if (in_prod) {
          if (prod_lvl == 2 && __lvl == 3 && !seen_prod_tbl) {
            if (is_strict_product_heading(__htext)) {
              prod_lvl = 3
              next
            }
            in_prod = 0; prod_lvl = 0; next
          }
          in_prod = 0; done_prod = 1; next
        }
        if (is_past_ch1(__htext, __lvl, ch1_lvl)) { past_ch1 = 1; in_prod = 0; next }
        if (ch1_lvl == 0 && is_ch1_heading(__htext, __lvl)) ch1_lvl = __lvl
        if ((__lvl == 2 || __lvl == 3) && is_strict_product_heading(__htext)) { in_prod = 1; prod_lvl = __lvl }
        else { in_prod = 0; prod_lvl = 0 }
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
