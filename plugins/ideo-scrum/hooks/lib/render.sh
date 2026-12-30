# IDEO-Scrum hook library: render.sh (pure POSIX sh, LF-only; sourced by ../commitments.sh)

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
          if (low_h ~ /^(refinement|what|how|increment|test)($|[^a-z])/) return 1
          if (htext ~ /^(精化|做什么|如何做|增量|测试)($|[ \t:(]|\357\274\232|\357\274\210)/) return 1
        } else {
          if (low_h ~ /^(context|architecture|stakeholders|product[ \t]+backlog[ \t]+items|backlog[ \t]+items)[ \t]*($|[:(\/-]|\357\274\232|\357\274\210|\342\200\224|\342\200\223)/) return 1
          if (htext ~ /^(背景|上下文|架构|利益相关者|产品待办(事项|列表)?|产品日志条目|待办(事项|列表)?)[ \t]*($|[:(\/-]|\357\274\232|\357\274\210|\342\200\224|\342\200\223)/) return 1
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
        else if (low !~ /product backlog/ && __htext !~ /产品待办|产品日志/ && (low ~ /product/ || __htext ~ /产品/)) { section = "product"; sub_kind = ""; tbl = "" }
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
      dod_hint="（DoD 护栏的信号与标准细则见 $__scrum_prefix/ProductBacklog.md）"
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
      dod_hint="(See $__scrum_prefix/ProductBacklog.md for full DoD guardrail signals and standards.)"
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
