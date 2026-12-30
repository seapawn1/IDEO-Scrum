"""Shared path constants, regex patterns, and line matchers for board_check."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
TEMPLATE = REPO / "plugins/ideo-scrum/board/scrum-board-template.html"
PLACEHOLDER = '{"todo": "Replace this line with the board JSON data object."}'
LEGACY_DOCS_DIR = "docu" + "ments"
LEGACY_SPRINT_ARCHIVE_DIR = "scrum/" + "sprint"
# the data block runs to the next script, so a stray </script> inside the data cannot hide itself
BLOCK_RE = re.compile(r'(<script type="application/json" id="board-data">)(.*?)(</script>\s*<script>)', re.S)
LOG_FILES = {"sprint": "SprintBacklog.md", "ideo": "IdeoBacklog.md"}
PRODUCT_LOG = "scrum/ProductBacklog.md"
PATHS = {
    "sprint": re.compile(r"^scrum/(sprint-[^/]+)/SprintBacklog\.md$"),
    "ideo": re.compile(r"^scrum/((?:sprint-[^/]+/)?ideo-[^/]+)/IdeoBacklog\.md$"),
}
GROUPS = ("sprint", "next", "later")
LATER_STATUS_RE = re.compile(r"以后|\blater\b", re.I)
WORK_ITEM_COL_RE = re.compile(r"^(?:work[ \t]+item|工作项)$", re.I)
DONE_WHEN_COL_RE = re.compile(r"^(?:done[ \t]+when|完成条件)$", re.I)
DONE_COL_RE = re.compile(r"^(?:done|完成)$", re.I)
SLICE_COL_RE = re.compile(r"^(?:slice|切片)$", re.I)
PLAN_COL_RE = re.compile(r"^(?:actionable[ \t]+plan|plan|行动计划|可执行计划)$", re.I)
SEP_CELL_RE = re.compile(r"^:?-+:?$")
CELL_PIPE_RE = re.compile(r"(?<!\\)(?:\\\\)*\|")
TRAILING_OUTER_PIPE_RE = re.compile(r"(?<!\\)(?:\\\\)*\|$")
INLINE_CODE_SPAN_RE = re.compile(r"(`+)(?!`)(.*?)(?<!`)\1(?!`)")
LIST_MARKER_RE = re.compile(r"^(?:[-*+]|\d+[.)])[ \t]")
GATE_LEAD_RE = re.compile(r"^(?:[-*+][ \t]+\[[ xX]\][ \t]+)?\*{0,2}(?:Gate|阶段门)\s*[（(]", re.I)
HOW_SECTION_RE = re.compile(
    r"^##[ \t]+(?:"
    r"(?:[34]\.[ \t]*)?How(?=[ \t]*(?:$|[^A-Za-z0-9 \t-])|[ \t]+-(?![A-Za-z0-9]))"
    r"|(?:[34]\.[ \t]*)?(?:如何做|方案)(?=$|[ \t:：(（—–/-])"
    r"|3\.(?![ \t]*(?:What|Refinement|HMW)(?:$|[^A-Za-z])|[ \t]*How(?:[ \t]+[A-Za-z]|-))"
    r")",
    re.M | re.I,
)
REFINEMENT_SECTION_RE = re.compile(
    r"^##[ \t]+(?:(?:2(?:\.[ \t]*|[ \t]+))?(?:Refinement(?=[ \t]*(?:$|[^A-Za-z0-9 \t]))|精化(?=$|[ \t:：(（])))",
    re.I,
)
WHAT_OR_CH2_SECTION_RE = re.compile(
    r"^##[ \t]+(?:(?:[23]\.[ \t]*)?What(?=[ \t]*(?:$|[^A-Za-z0-9 \t]))|2(?:\b|\.))",
    re.I,
)
NUMERIC_PAREN_PBI_RE = re.compile(r"(?<![A-Za-z0-9_])\(\s*(\d+(?:[ \t]*[,/，、;；][ \t]*\d+)*)\s*\)")
COL2_LEGACY_TICK_RE = re.compile(
    r"^(?:(?:\([^)\n]+\)|\[[^\]\n]+\])[ \t,;/，、；]*)*\*{0,2}(?:✓|✔|✅|☑|\[[xX ]\])\*{0,2}"
)
PLACEHOLDER_VAL_RE = re.compile(r"^<[^>\n]+>$")
PRODUCT_NAME_SPLIT_RE = re.compile(r"——| — |：|: ")
PBI_PLACEHOLDER_HEADING_RE = re.compile(
    r"^<[^>\n]+>(?:[ \t]*[:：][ \t]*<[^>\n]+>|[ \t]+(?:——|[—–-])[ \t]+<[^>\n]+>|[ \t]+<[^>\n]+>)?$"
)
LEGACY_SUBSEC_HEADING_RE = re.compile(
    r"^(?:current\s+(?:items|pbis?)|done\s+and\s+closed|archived?\s+items|当前的\s*pbi|当前条目|现有条目|已完成与已关闭)\b",
    re.I,
)
UNPROMOTED_PBI_RE = re.compile(
    r"^(?:`?[A-Za-z]+-\d+`?|`?#\d+`?|`?\d+`?)(?:[ \t]*[:：][ \t]*|[ \t]+(?:——|[—–-])[ \t]+)"
)
CHAPTER3_HEADING_RE = re.compile(
    r"^(#{1,2})[ \t]*(?:"
    r"3(?:\.|[ \t]|、|$)|三(?:、|\.|[ \t]|$)|"
    r"Product[ \t]+Backlog[ \t]+Items(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$)|"
    r"(?<=##)[ \t]+(?:Backlog[ \t]+Items(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$)|"
    r"产品日志条目(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$)|"
    r"产品待办(?:事项|列表)?(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$)|"
    r"待办(?:事项|列表)?(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$))"
    r")",
    re.I,
)
ARCHITECTURE_HEADING_RE = re.compile(
    r"^#{2,3}[ \t]+(?:2\.2\b|(?:Architecture|架构)(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$))",
    re.I,
)
PBI_HEADING_RE = re.compile(
    r"^(?:"
    r"`?([A-Za-z][A-Za-z0-9_-]*)`?(?:[ \t]*[:：][ \t]*|[ \t]+(?:——|[—–-])[ \t]+|[ \t]+)"
    r"|"
    r"`?(#?\d+)`?(?:[ \t]*[:：][ \t]*|[ \t]+(?:——|[—–-])[ \t]+)"
    r")(.+?)\s*$"
)
_PBI_KEYS_PAT = (
    r"(Status|状态|当前状态|Size|规模|大小|Place|位置|架构定位|"
    r"User[ \t]+story|用户故事|Refinement|精化)"
)
PBI_FIELD_RES = (
    re.compile(r"^[-*][ \t]+\*\*" + _PBI_KEYS_PAT + r"\*\*[ \t]*[:：][ \t]*(.*)$", re.I),
    re.compile(r"^[-*][ \t]+\*\*" + _PBI_KEYS_PAT + r"[ \t]*[:：]\*\*[ \t]*(.*)$", re.I),
    re.compile(r"^[-*][ \t]+" + _PBI_KEYS_PAT + r"[ \t]*[:：][ \t]*(.*)$", re.I),
)
PBI_FIELD_CANON = {
    "status": "status", "状态": "status", "当前状态": "status",
    "size": "size", "规模": "size", "大小": "size",
    "place": "place", "位置": "place", "架构定位": "place",
    "user story": "user_story", "用户故事": "user_story",
    "refinement": "refinement", "精化": "refinement",
}
SPRINT_GATE_SPECS = (
    ("refinement-what", "refinement", "what"),
    ("what-how", "what", "how"),
    ("how-increment", "how", "increment"),
    ("increment-test", "increment", "test"),
    ("test-close", "test", "close"),
)
SPRINT_GATE_MAP = {
    **{(a, b): gid for gid, a, b in SPRINT_GATE_SPECS},
    ("why", "what"): "why-what",
}
_SPRINT_GATE_CORE = (
    r"(?:Gate|阶段门)[ \t]*[（(][ \t]*"
    r"(Refinement|Why|What|How|Increment|Test)[ \t]*(?:→|->)[ \t]*(What|How|Increment|Test|Close)"
    r"[ \t]*[）)]"
)
_GATE_CHECKBOX_LEAD = r"^[-*+][ \t]+\[([ xX])\][ \t]+"
_GATE_OPT_SEP_TAIL = (
    r"(?:[ \t]*(?:[:：][ \t]*(?:[—–-]+[ \t]*)?|[—–-]+[ \t]*(?:[:：][ \t]*)?)(.*)|[ \t]*)$"
)
SPRINT_CHECKBOX_GATE_RES = (
    re.compile(_GATE_CHECKBOX_LEAD + r"\*\*" + _SPRINT_GATE_CORE + r"\*\*" + _GATE_OPT_SEP_TAIL, re.I),
    re.compile(_GATE_CHECKBOX_LEAD + r"\*\*" + _SPRINT_GATE_CORE + r"[ \t]*[:：]\*\*[ \t]*(?:[—–-]+[ \t]*)?(.*)$", re.I),
    re.compile(_GATE_CHECKBOX_LEAD + _SPRINT_GATE_CORE + _GATE_OPT_SEP_TAIL, re.I),
)
SPRINT_GATE_LINE_RES = (
    re.compile(r"^(?:[-*>][ \t]*)?\*\*" + _SPRINT_GATE_CORE + r"\*\*[ \t]*[:：][ \t]*(.*)$", re.I),
    re.compile(r"^(?:[-*>][ \t]*)?\*\*" + _SPRINT_GATE_CORE + r"[ \t]*[:：]\*\*[ \t]*(.*)$", re.I),
    re.compile(r"^(?:[-*>][ \t]*)?" + _SPRINT_GATE_CORE + r"[ \t]*[:：][ \t]*(.*)$", re.I),
)
IDEO_MODES = ("Empathize", "Define", "Ideate", "Prototype", "Test")
IDEO_MODE_MAP = {m.lower(): m for m in IDEO_MODES}
_PENDING_PREFIX_RE = re.compile(r"^(?:p|pe|pen|pend|pendi|pendin)$", re.I)
_IDEO_GATE_CORE = (
    r"(?:Gate|阶段门)[ \t]*[（(][ \t]*"
    r"(Empathize|Define|Ideate|Prototype|Test)[ \t]*(?:→|->)[ \t]*([^）)\n]+?)"
    r"[ \t]*[）)]"
)
IDEO_CHECKBOX_GATE_RES = (
    re.compile(_GATE_CHECKBOX_LEAD + r"\*\*" + _IDEO_GATE_CORE + r"\*\*" + _GATE_OPT_SEP_TAIL, re.I),
    re.compile(_GATE_CHECKBOX_LEAD + r"\*\*" + _IDEO_GATE_CORE + r"[ \t]*[:：]\*\*[ \t]*(?:[—–-]+[ \t]*)?(.*)$", re.I),
    re.compile(_GATE_CHECKBOX_LEAD + _IDEO_GATE_CORE + _GATE_OPT_SEP_TAIL, re.I),
)
IDEO_GATE_LINE_RES = (
    re.compile(r"^(?:[-*>][ \t]*)?\*\*" + _IDEO_GATE_CORE + r"\*\*[ \t]*[:：][ \t]*(.*)$", re.I),
    re.compile(r"^(?:[-*>][ \t]*)?\*\*" + _IDEO_GATE_CORE + r"[ \t]*[:：]\*\*[ \t]*(.*)$", re.I),
    re.compile(r"^(?:[-*>][ \t]*)?" + _IDEO_GATE_CORE + r"[ \t]*[:：][ \t]*(.*)$", re.I),
)
GATE_ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2})?(?:Z|[+-]\d{2}:\d{2})?)?")
GATE_HAS_WORD_RE = re.compile(r"[A-Za-z0-9一-龥]")
GATE_REFUSE_LEAD_RE = re.compile(
    r"^(?:(?:PO|Product[ \t]+Owner|Master|SM|Scrum[ \t]+Master)(?:[ \t]*[:：][ \t]*|[ \t]+|(?=[一-龥])))?(?:"
    r"pending|tbd|todo|none|n/?a|no(?:\b|[\s,.:;—–-])|no[-\s]+go|"
    r"denied|rejected|declined|refused|withheld|blocked|unapproved|unauthorized|returned|rework\b|"
    r"not\s+(?:yet(?:\s+[a-z]+)?|approved|authorized|granted|given)|"
    r"(?:still\s+)?awaiting|(?<!timed-)waiting|hold\b|"
    r"待定|待签|待放行|待批准|待授权|待审|待\s*po\b|"
    r"尚未(?:放行|批准|授权|签发)?|暂未(?:放行|批准|授权|签发)?|未获?(?:放行|批准|授权|签发)|未通过|"
    r"暂缓|暂无(?:决定)?|拒绝|驳回|打回|退回|返工|否决|不(?:予)?(?:放行|批准|同意)|"
    r"(?<!限时)等待|(?:无|否)(?:$|[\s，,、。：:（(—–-])"
    r")",
    re.I,
)


def match_pbi_field(line):
    for rx in PBI_FIELD_RES:
        m = rx.match(line)
        if m:
            return m.group(1), m.group(2)
    return None


def _parse_sprint_gate(line):
    for rx in SPRINT_CHECKBOX_GATE_RES:
        m = rx.match(line)
        if m:
            return m.group(2), m.group(3), (m.group(4) or ""), (m.group(1).lower() == "x")
    for rx in SPRINT_GATE_LINE_RES:
        m = rx.match(line)
        if m:
            return m.group(1), m.group(2), m.group(3), None
    return None


def _parse_ideo_gate(line):
    for rx in IDEO_CHECKBOX_GATE_RES:
        m = rx.match(line)
        if m:
            return m.group(2), m.group(3), (m.group(4) or ""), (m.group(1).lower() == "x")
    for rx in IDEO_GATE_LINE_RES:
        m = rx.match(line)
        if m:
            return m.group(1), m.group(2), m.group(3), None
    return None


def match_sprint_gate(line):
    m = _parse_sprint_gate(line)
    return (m[0], m[1], m[2]) if m else None


def match_ideo_gate(line):
    m = _parse_ideo_gate(line)
    return (m[0], m[1], m[2]) if m else None
HEADER_META_KEY_RE = re.compile(
    r"^(?:(?:Question|For|Now|Opened|Started|Closed|Archived|Updated|Status|Branch|"
    r"Product Owner|PO|Scrum Master|SM|Developers?|Owner|Author|Facilitator|Participants|"
    r"Waiting for PO|Full Definition of Done)\s*:(?!//)|"
    r"Closes when\b|Opened\s+\d)"
)
FULLWIDTH_HEADER_KEY_RE = re.compile(r"^(Question|For|Now|Waiting for PO)\s*：")
UNSAFE_FOLDER_RE = re.compile(r"[/\\\x00-\x1f\x7f]")
REPARSE_LINK_TAGS = (0xA000000C, 0xA0000003)
BROWSERS = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe"]
PBI_COL_RE = re.compile(r"^pbi$", re.I)
PURE_DASH_RE = re.compile(r"^[-—–]+$")
UNREGISTERED_NEW_RE = re.compile(r"^new(?:-\d+)?$", re.I)
SELECTED_PBIS_LINE_RE = re.compile(
    r"^(?:[-*>]\s*)?(?:\*\*)?(?:selected\s+pbis?|选中条目|本期选中条目|入选条目)(?:\*\*)?\s*[:：]\s*(?:\*\*)?\s*(.+)$",
    re.I,
)
