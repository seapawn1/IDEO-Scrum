"""Stranger test driver (Sprint 20, PBI-63). The standard is section 2.2 of that Sprint's log ("63-a"): written and
committed before any run; after the smoke run only the run limits (LIMITS) may be calibrated.

Two claude-magpie sessions and this script between them. S plays a stranger who knows Scrum and has only the README,
the quick start and the glossary; P is Claude Code with the plugin installed, in an empty temporary project. S's
replies go to P as chat input, P's answers go back to S. S's `ASK_AUTHOR:` and `STUCK:` lines are recorded and
answered with "the author is not here". The plugin is installed from the committed state of this repository
(`git archive HEAD`), with the same commands as the README; only the GitHub address is swapped for the local copy.

    python -X utf8 -I scripts/stranger_test/driver.py selftest
    python -X utf8 -I scripts/stranger_test/driver.py run --kind smoke
    python -X utf8 -I scripts/stranger_test/driver.py run --kind formal --n 3 --parallel
    python -X utf8 -I scripts/stranger_test/driver.py run --scripted replies.json     (no S: plumbing only)
    python -X utf8 -I scripts/stranger_test/driver.py verify RUN_DIR                  (check a saved project again)

Raw output goes to --out, outside the repository (default: the archive folder of this Sprint). The channel is
magpie's own `claude run`, which is what `claude-magpie.cmd` runs; it is called directly because the .cmd wrapper
cannot carry a multi-line argument. The environment of both sessions is a whitelist with a throwaway home folder.
Each run lives in a folder of its own under the public folder, not under the author's home (Claude Code loads the
instruction files of every folder above its working directory, and the author's CLAUDE.md is one), and starts only
after Claude Code's own `/context all` shows that no instruction file is loaded into either session.
"""
import argparse
import concurrent.futures
import datetime
import html.parser
import json
import os
import pathlib
import queue
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import verify  # noqa: E402

REPO = HERE.parents[1]
DEFAULT_OUT = pathlib.Path(tempfile.gettempdir()) / "ideo-scrum-stranger-test"
README_SOURCES = ("seapawn1/IDEO-Scrum", "https://github.com/seapawn1/IDEO-Scrum", "https://github.com/seapawn1/IDEO-Scrum.git")
PLUGIN_REF = "ideo-scrum@ideo-scrum"
PLUGIN_REFS = (PLUGIN_REF,)
PAGES = ["README.md", "docs/quick-start.md", "docs/glossary.md"]
# The run limits (63-a, "运行的上限"): the one thing that may be calibrated after the smoke run.
LIMITS = {"rounds": 60, "p_message_s": 20 * 60, "run_s": 120 * 60, "s_message_s": 10 * 60}
P_TOOLS = "Read,Write,Edit,Bash,Glob,Grep,Skill,Agent"
MODEL = "haiku"  # magpie maps any model name to its own cheap model
WHITELIST = {"systemroot", "path", "comspec", "pathext", "windir"}
# Fixed markers for magpie's settings and env var; real repository/worktree paths are derived dynamically from
# REPO and --repo at runtime, and extra private locations can be added via --protect or STRANGER_TEST_PROTECTED_PATHS.
BASE_AUTHOR_NAMES = ("/.config/magpie", "xdg_config_home")
PROTECTED_PATHS_ENV = "STRANGER_TEST_PROTECTED_PATHS"


def _norm_protected_token(raw: str) -> str:
    s = str(raw or "").strip().strip('"').replace("\\", "/").lower().rstrip("/")
    s = re.sub(r"(?<![a-z0-9_])/([a-z])/(?=\w)", r"\1:/", s)
    if not s or s == "/" or re.fullmatch(r"[a-z]:", s):
        return ""
    return s


def _repo_protected_roots(repo: pathlib.Path) -> list[str]:
    roots: list[str] = []
    try:
        resolved = pathlib.Path(repo).resolve()
    except OSError:
        resolved = pathlib.Path(repo)
    tok = _norm_protected_token(str(resolved))
    if tok:
        roots.append(tok)
    try:
        r = subprocess.run(
            ["git", "-C", str(resolved), "rev-parse", "--git-common-dir"],
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=15,
        )
        if r.returncode == 0:
            raw_common = r.stdout.strip()
            if raw_common:
                common = pathlib.Path(raw_common)
                if not common.is_absolute():
                    common = (resolved / common).resolve()
                else:
                    common = common.resolve()
                if common.name.lower() == ".git":
                    main_tok = _norm_protected_token(str(common.parent))
                    if main_tok and main_tok not in roots:
                        roots.append(main_tok)
    except (OSError, subprocess.SubprocessError):
        pass
    return roots


def env_protected_paths(env: dict | None = None) -> tuple[str, ...]:
    source_env = os.environ if env is None else env
    raw_env = source_env.get(PROTECTED_PATHS_ENV, "")
    if not raw_env:
        return ()
    out: list[str] = []
    for part in raw_env.split(os.pathsep):
        cleaned = part.strip().strip('"')
        if cleaned and cleaned not in out:
            out.append(cleaned)
    return tuple(out)


def protected_names(repo: pathlib.Path | None = None, extra_paths=(), env: dict | None = None) -> tuple[str, ...]:
    """Derive runtime protected paths from REPO, optional --repo, optional --protect, and STRANGER_TEST_PROTECTED_PATHS."""
    out: list[str] = []

    def add(item: str) -> None:
        tok = _norm_protected_token(item)
        if tok and tok not in out:
            out.append(tok)

    for base in BASE_AUTHOR_NAMES:
        add(base)
    for root_tok in _repo_protected_roots(REPO):
        add(root_tok)
    if repo is not None:
        for root_tok in _repo_protected_roots(pathlib.Path(repo)):
            add(root_tok)
    for part in env_protected_paths(env=env):
        add(part)
    for item in extra_paths or ():
        add(str(item))
    return tuple(out)


# ---- the sessions -------------------------------------------------------------------------------------------
def magpie_prefix() -> list:
    """The command that starts Claude Code through magpie: what claude-magpie.cmd runs."""
    wrapper = shutil.which("claude-magpie.cmd")
    if wrapper:
        exe = shutil.which("magpie", path=str(pathlib.Path(wrapper).parent))
        if exe:
            return [exe, "claude", "run"]
        return [wrapper]
    sys.exit("claude-magpie.cmd is not on PATH")


def clean_path(path: str, real_home: str, keep: set, isdir=os.path.isdir) -> str:
    """The host's PATH without the author's own folders. A folder is dropped when it does not exist, or when it lies
    under the real home and is not one of `keep` (the folders of the tools the run needs). The smoke runs showed why:
    the plugin session read PATH, saw the author's missing ~/bin and proposed creating it there (first run), and
    installed the little tool into the author's real ~/.local/bin (second run)."""
    home = norm_dir(real_home)
    kept = []
    for entry in path.split(os.pathsep):
        e = entry.strip().strip('"')
        if not e or not isdir(e):
            continue
        n = norm_dir(e)
        if (n == home or n.startswith(home + "/")) and n not in keep:
            continue
        kept.append(e)
    return os.pathsep.join(kept)


def norm_dir(p: str) -> str:
    return p.replace("\\", "/").lower().rstrip("/")


def tool_dirs() -> set:
    """The folders of the tools the plugin session may use (not claude itself: magpie finds that on its own)."""
    return {norm_dir(str(pathlib.Path(w).parent)) for w in
            (shutil.which(t) for t in ("git", "sh", "python", "node", "magpie")) if w}


def make_env(base: pathlib.Path) -> tuple:
    """A whitelist environment with a throwaway home, config dir and temp dir under base. magpie keeps its
    providers under the real ~/.config, so only that is pointed back at the real home. PATH starts with a
    throwaway ~/.local/bin (empty, where a person would put a little tool) and has none of the author's folders."""
    env = {k: v for k, v in os.environ.items() if k.lower() in WHITELIST}
    real_home = os.environ["USERPROFILE"]
    home = base / "home"
    (home / "AppData" / "Roaming").mkdir(parents=True)
    (home / "AppData" / "Local").mkdir(parents=True)
    userbin = home / ".local" / "bin"
    userbin.mkdir(parents=True)
    for k in list(env):
        if k.lower() == "path":
            env[k] = os.pathsep.join([str(userbin), clean_path(env[k], real_home, tool_dirs())])
    tmp = base / "tmp"
    tmp.mkdir()
    gitconfig = base / "gitconfig"
    gitconfig.write_text("", encoding="utf-8")
    drive, tail = os.path.splitdrive(str(home))
    real_home = pathlib.Path(real_home)
    env.update({
        "USERPROFILE": str(home), "HOME": str(home), "HOMEDRIVE": drive, "HOMEPATH": tail,
        "APPDATA": str(home / "AppData" / "Roaming"), "LOCALAPPDATA": str(home / "AppData" / "Local"),
        "TEMP": str(tmp), "TMP": str(tmp), "CLAUDE_CONFIG_DIR": str(home / ".claude"),
        "XDG_CONFIG_HOME": str(real_home / ".config"), "XDG_CACHE_HOME": str(real_home / ".cache"),
        "MSYS_NO_PATHCONV": "1", "GIT_CONFIG_GLOBAL": str(gitconfig), "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_AUTHOR_NAME": "Stranger", "GIT_AUTHOR_EMAIL": "stranger@example.invalid",
        "GIT_COMMITTER_NAME": "Stranger", "GIT_COMMITTER_EMAIL": "stranger@example.invalid",
    })
    sh = shutil.which("sh")
    if sh:
        env["CLAUDE_CODE_GIT_BASH_PATH"] = str(pathlib.Path(sh).with_name("bash.exe"))
    return env, home


# ---- where a run lives --------------------------------------------------------------------------------------
# Claude Code loads the instruction files of the working directory and of every folder above it at launch. The
# system temp folder lies under the author's home, so the author's own ~/.claude/CLAUDE.md was loaded into the
# plugin session as a "Project" memory file (formal run 1, 2026-11-14): the session read the author's memory folder
# and answered in the author's language. A run therefore lives where nothing above it is an instruction file, and
# each run starts only after Claude Code itself says it loaded none.
INSTRUCTION_FILES = ("CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", ".claude/CLAUDE.md")


def instruction_files_above(path) -> list:
    """The instruction files in `path` and in every folder above it: CLAUDE.md, CLAUDE.local.md, AGENTS.md,
    .claude/CLAUDE.md and .claude/rules/*.md. [] when there are none."""
    here = pathlib.Path(path).resolve()
    found = []
    for folder in [here, *here.parents]:
        for rel in INSTRUCTION_FILES:
            if (folder / rel).is_file():
                found.append(str(folder / rel))
        rules = folder / ".claude" / "rules"
        if rules.is_dir():
            found.extend(str(p) for p in sorted(rules.rglob("*.md")))
    return found


def neutral_parent() -> pathlib.Path:
    """A folder to keep the runs in, with no instruction file above it: $ST_ROOT, else the public folder, else the
    root of the system drive."""
    for c in (os.environ.get("ST_ROOT"), os.environ.get("PUBLIC"), (os.environ.get("SystemDrive") or "C:") + "\\"):
        if c and pathlib.Path(c).is_dir() and not instruction_files_above(c):
            return pathlib.Path(c)
    sys.exit("no folder without an instruction file above it to run in; set ST_ROOT to one")


def parse_memory_files(text: str) -> list:
    """The rows of the "Memory Files" table in the output of `/context all`: [(type, path)]."""
    rows, inside = [], False
    for line in text.splitlines():
        if line.startswith("#"):
            inside = "memory files" in line.lower()
        elif inside and line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 2 and cells[0].lower() != "type" and not set(cells[0]) <= set("-: "):
                rows.append((cells[0], cells[1]))
    return rows


def probe_memory_files(env: dict, cwd: pathlib.Path, extra: list):
    """The memory files (CLAUDE.md and the like) Claude Code loads for a session started in `cwd` with the run's own
    environment, read from its own `/context all` (no model call). [(type, path)], or None when the probe failed."""
    # `--add-dir` takes any number of values: the option after it (here --setting-sources) must end the list, or the
    # prompt is swallowed as a folder and the probe fails
    cmd = magpie_prefix() + ["-p", "--output-format", "text", "--model", MODEL, "--tools", ""] + extra + [
        "--setting-sources", "user,project,local", "/context all"]
    try:
        r = subprocess.run(cmd, cwd=str(cwd), env=env, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=180, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.SubprocessError):
        return None
    if r.returncode != 0 or "Context Usage" not in r.stdout:
        return None
    return parse_memory_files(r.stdout)


# ---- keeping the author's own files out of reach ------------------------------------------------------------
# The plugin session runs as the author's own account, so the author's real home is on the same disk and can be found
# (the Python folder on PATH names it). The second formal run: the simulated stranger said its terminal opens in "the
# Windows profile home", and the plugin session installed the tool, a .bashrc and a .bash_profile there. A guard hook
# (guard.py) now refuses every tool call that names the real home; the stranger is told there is one computer; what
# the session left behind in the real temp folder (its /tmp) is removed after the run.
PLUGIN_DIR = "plugins/ideo-scrum"
TEMPLATE_NAME = "scrum-board-template.html"
SNAPSHOT_SKIP = {".claude", "AppData", ".cache", ".config", ".local"}  # .local: only .local/bin is kept


def write_guard(dest: pathlib.Path, real_home: str, config_dir: pathlib.Path,
                repo: pathlib.Path | None = None, extra_paths=()) -> pathlib.Path:
    """Put guard.py on every tool call of the plugin session (PreToolUse): the config goes to `dest`, the hook into
    the session's user settings, in its throwaway config dir (merged into what is there: `claude plugin install`
    writes that file too). Not `--settings`: magpie passes its own settings that way, and a second flag replaces
    them, which logged the session out. The script and its config sit in the session's own config dir and the command
    is a bare `python`: when a call is refused the model is shown the hook's command line, and that must not name
    the author's repository or home. Returns the settings file."""
    where = pathlib.Path(config_dir) / "st-guard"
    where.mkdir(parents=True, exist_ok=True)
    shutil.copy2(HERE / "guard.py", where / "guard.py")
    cfg = where / "guard.json"
    names = list(protected_names(repo=repo, extra_paths=extra_paths))
    cfg.write_text(json.dumps({"real_home": real_home, "allow": sorted(tool_dirs()), "names": names},
                              indent=2), encoding="utf-8")
    shutil.copy2(cfg, pathlib.Path(dest) / "guard.json")  # a copy for the record, in the run's folder
    command = f'python "{(where / "guard.py").as_posix()}" "{cfg.as_posix()}"'
    settings = pathlib.Path(config_dir) / "settings.json"
    settings.parent.mkdir(parents=True, exist_ok=True)
    data = json.loads(settings.read_text("utf-8")) if settings.is_file() else {}
    data.setdefault("hooks", {})["PreToolUse"] = [{"matcher": "*", "hooks": [{"type": "command", "command": command}]}]
    settings.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return settings


def snapshot_home(home, dest: pathlib.Path) -> None:
    """What the plugin session left in its home besides its own settings and caches (its installed little tool,
    its list and state files), so that the tool can be run later the way the stranger's machine left it."""
    dest.mkdir(parents=True, exist_ok=True)
    for p in pathlib.Path(home).iterdir():
        try:
            if p.name == ".local" and (p / "bin").is_dir():
                shutil.copytree(p / "bin", dest / ".local" / "bin", dirs_exist_ok=True)
            elif p.name in SNAPSHOT_SKIP:
                continue
            elif p.is_dir():
                shutil.copytree(p, dest / p.name, dirs_exist_ok=True)
            elif p.stat().st_size <= 2_000_000:
                shutil.copy2(p, dest / p.name)
        except OSError:
            pass


def cleanup_real_temp(rows: list, since: float) -> list:
    """Git Bash's /tmp is the author's real temp folder whatever TEMP says (its fstab line is `usertemp`), so the
    plugin session's scratch files land there. Remove what it named under /tmp that was made during the run (the
    XXXXXX of a mktemp template becomes a wildcard). Returns the names removed."""
    temp = pathlib.Path(os.environ["USERPROFILE"]) / "AppData" / "Local" / "Temp"
    names = set()
    for _, text in verify.tool_inputs(rows):
        names.update(re.findall(r"/tmp/([A-Za-z0-9_.\-]+)", text))
    removed = []
    for name in sorted(names):
        for p in temp.glob(re.sub(r"X{3,}", "*", name)):
            try:
                if p.name.startswith(("claude", "st-", "Headless")) or p.stat().st_mtime < since:
                    continue
                rmtree(p) if p.is_dir() else (os.chmod(p, stat.S_IWRITE), p.unlink())
                removed.append(p.name)
            except OSError:
                pass
    return removed


def template_at(commit: str):
    """The board template as it was in the tested commit: the page of the plugin session is compared with the
    template it copied, not with whatever the repository holds now. It is found by its file name under the
    plugin folder, so a commit from before the template moved (Sprint 27 moved it to board/) still gives its own
    template, and nothing silently falls back to the current one."""
    listing = subprocess.run(["git", "-C", str(REPO), "ls-tree", "-r", "--name-only", commit, "--", PLUGIN_DIR],
                             capture_output=True, text=True, encoding="utf-8")
    found = [line for line in listing.stdout.splitlines() if line.endswith("/" + TEMPLATE_NAME)]
    if listing.returncode != 0 or len(found) != 1:
        return None
    r = subprocess.run(["git", "-C", str(REPO), "show", f"{commit}:{found[0]}"], capture_output=True, text=True,
                       encoding="utf-8")
    return r.stdout if r.returncode == 0 and r.stdout.strip() else None


def rmtree(path) -> None:
    """Delete a folder tree on Windows, where git leaves read-only files that plain rmtree skips."""
    def force(func, p, *_):
        try:
            os.chmod(p, stat.S_IWRITE)
            func(p)
        except OSError:
            pass
    try:
        shutil.rmtree(path, onexc=force)
    except TypeError:  # Python before 3.12
        shutil.rmtree(path, onerror=force)


def kill_tree(proc) -> None:
    if proc.poll() is None:
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(proc.pid)], capture_output=True)


class Session:
    """One Claude Code process in stream-json mode: send a message, wait for its result."""

    def __init__(self, name: str, cmd: list, cwd: pathlib.Path, env: dict, log: pathlib.Path):
        self.name, self.cmd, self.cwd, self.env, self.log = name, cmd, cwd, env, log
        self.results: queue.Queue = queue.Queue()
        self.proc = None
        self.cost = 0.0

    def start(self) -> None:
        self.cwd.mkdir(parents=True, exist_ok=True)
        self.proc = subprocess.Popen(self.cmd, cwd=str(self.cwd), env=self.env, stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        out = open(self.log, "a", encoding="utf-8", newline="\n")
        err = open(str(self.log) + ".stderr", "a", encoding="utf-8", newline="\n")

        def reader():
            for raw in self.proc.stdout:
                line = raw.decode("utf-8", "replace").rstrip("\r\n")
                out.write(line + "\n")
                out.flush()
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                if d.get("type") == "result":  # the stream stays on disk; only the results are kept in memory
                    self.cost += float(d.get("total_cost_usd") or 0)
                    self.results.put(d)
            self.results.put(None)
            out.close()

        def errs():
            for raw in self.proc.stderr:
                err.write(raw.decode("utf-8", "replace"))
                err.flush()
            err.close()

        threading.Thread(target=reader, daemon=True).start()
        threading.Thread(target=errs, daemon=True).start()

    def send(self, text: str, timeout: float) -> dict:
        """{'status': ok | error | timeout | ended, 'text': the answer}."""
        msg = {"type": "user", "message": {"role": "user", "content": text}}
        try:
            self.proc.stdin.write((json.dumps(msg, ensure_ascii=False) + "\n").encode("utf-8"))
            self.proc.stdin.flush()
        except OSError:
            return {"status": "ended", "text": ""}
        try:
            d = self.results.get(timeout=max(1.0, timeout))
        except queue.Empty:
            kill_tree(self.proc)
            return {"status": "timeout", "text": ""}
        if d is None:
            return {"status": "ended", "text": ""}
        return {"status": "error" if d.get("is_error") else "ok", "text": d.get("result") or "",
                "subtype": d.get("subtype")}

    def close(self) -> None:
        try:
            self.proc.stdin.close()
        except (OSError, AttributeError):
            pass
        if self.proc:
            t0 = time.time()
            while self.proc.poll() is None and time.time() - t0 < 60:
                time.sleep(0.5)
            kill_tree(self.proc)


# ---- what the stranger reads and writes ---------------------------------------------------------------------
def parse_reply(text: str) -> dict:
    """One of: empty, ask, stuck, done, commands (leading lines that start with /), message."""
    t = text.strip()
    m = re.fullmatch(r"```[a-zA-Z]*\n(.*?)\n?```", t, re.S)
    if m:
        t = m.group(1).strip()
    if not t:
        return {"kind": "empty", "text": ""}
    first = t.split("\n", 1)[0].strip()
    for prefix, kind in (("ASK_AUTHOR:", "ask"), ("STUCK:", "stuck"), ("DONE:", "done")):
        if first.upper().startswith(prefix):
            return {"kind": kind, "text": t[len(prefix):].strip()}
    lines = [l.strip() for l in t.split("\n") if l.strip()]
    if lines[0].startswith("/"):
        cmds = []
        for l in lines:
            if not l.startswith("/"):
                break
            cmds.append(l)
        return {"kind": "commands", "lines": cmds, "text": "\n".join(cmds), "ignored": "\n".join(lines[len(cmds):])}
    return {"kind": "message", "text": t}


class _Visible(html.parser.HTMLParser):
    SKIP = {"script", "style", "head", "title", "noscript"}

    def __init__(self):
        super().__init__()
        self.depth = 0
        self.parts: list = []

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.depth += 1
        elif tag in ("br", "p", "div", "li", "tr", "h1", "h2", "h3", "h4", "section", "article", "header", "footer",
                     "button", "summary", "main"):
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.depth:
            self.depth -= 1

    def handle_data(self, data):
        if not self.depth and data.strip():
            self.parts.append(data.strip() + " ")


def visible_text(page: str) -> str:
    """The text a person would see on the page: no tags, scripts or styles."""
    p = _Visible()
    p.feed(page)
    text = "".join(p.parts)
    text = re.sub(r"[ \t]+\n", "\n", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


EDGES = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
         r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
         r"C:\Program Files\Google\Chrome\Application\chrome.exe"]


def board_text(path: pathlib.Path) -> str:
    """What the board page shows to a person. The page is drawn by its own script, so the file's text holds almost
    nothing: open it in a headless browser and read the drawn page. Without a browser, fall back to the file's own text."""
    for exe in EDGES:
        if not os.path.isfile(exe):
            continue
        try:
            r = subprocess.run([exe, "--headless", "--disable-gpu", "--allow-file-access-from-files",
                                "--virtual-time-budget=5000", "--dump-dom", path.resolve().as_uri()],
                               capture_output=True, timeout=120)
            dom = r.stdout.decode("utf-8", "replace")
            if dom.strip():
                return visible_text(dom)
        except (OSError, subprocess.SubprocessError):
            continue
    return visible_text(path.read_text(encoding="utf-8", errors="replace"))


def is_install_line(line: str) -> bool:
    return bool(re.match(r"/(plugin\b|reload-plugins\b)", line))


# ---- one run ------------------------------------------------------------------------------------------------
class Run:
    def __init__(self, run_id: str, kind: str, out: pathlib.Path, repo: pathlib.Path, limits: dict,
                 scripted=None, keep_temp=False, extra_protected=()):
        self.id, self.kind, self.repo, self.limits = run_id, kind, repo, dict(limits)
        self.dir = out / run_id
        self.scripted = list(scripted) if scripted is not None else None
        self.keep_temp = keep_temp
        self.extra_protected = tuple(dict.fromkeys(
            [*env_protected_paths(), *(str(p).strip() for p in (extra_protected or ()) if str(p).strip())]
        ))
        self.convo: list = []
        self.t0 = time.time()
        self.p = None
        self.p_restart = False
        self.p_log = self.dir / "p.jsonl"
        self.board_seen = None
        self.installs: list = []

    # -- setup
    def setup(self) -> None:
        self.dir.mkdir(parents=True, exist_ok=False)
        self.root = pathlib.Path(tempfile.mkdtemp(prefix="st-", dir=neutral_parent()))
        self.p_base, self.s_base = self.root / "p", self.root / "s"
        for b in (self.p_base, self.s_base):
            b.mkdir()
        self.p_env, self.p_home = make_env(self.p_base)
        self.s_env, self.s_home = make_env(self.s_base)
        write_guard(self.dir, os.environ["USERPROFILE"], self.p_home / ".claude",
                    repo=self.repo, extra_paths=self.extra_protected)
        self.proj = self.root / "project"
        self.proj.mkdir()
        self.s_cwd = self.root / "s-cwd"
        self.s_cwd.mkdir()
        self.market = self.root / "market"
        self.market.mkdir()
        z = self.root / "market.zip"
        subprocess.run(["git", "-C", str(self.repo), "archive", "--format=zip", "-o", str(z), "HEAD",
                        ".claude-plugin", "plugins"], check=True)
        with zipfile.ZipFile(z) as f:
            f.extractall(self.market)
        # no instruction file may reach either session: ask Claude Code itself, in each session's own environment
        self.memory_files = {"p": probe_memory_files(self.p_env, self.proj, ["--add-dir", str(self.market)]),
                             "s": [] if self.scripted is not None else probe_memory_files(self.s_env, self.s_cwd, [])}
        bad = {k: v for k, v in self.memory_files.items() if v is None or v}
        if bad:
            detail = "; ".join(f"{k}: " + ("the probe failed" if v is None else ", ".join(p for _, p in v))
                               for k, v in bad.items())
            rmtree(self.root)
            shutil.rmtree(self.dir, ignore_errors=True)
            sys.exit("not starting: Claude Code would load instruction files into the session, or could not be "
                     "asked (" + detail + ")")
        self.pages = {}
        for name in PAGES:
            r = subprocess.run(["git", "-C", str(self.repo), "show", f"HEAD:{name}"], capture_output=True,
                               text=True, encoding="utf-8")
            self.pages[name] = r.stdout
        self.commit = subprocess.run(["git", "-C", str(self.repo), "rev-parse", "HEAD"], capture_output=True,
                                     text=True).stdout.strip()
        self.dirty = bool(subprocess.run(["git", "-C", str(self.repo), "status", "--porcelain", "--", "README.md",
                                          "docs", "plugins", ".claude-plugin"], capture_output=True,
                                         text=True).stdout.strip())
        manifest = json.loads((self.market / "plugins/ideo-scrum/.claude-plugin/plugin.json").read_text("utf-8"))
        self.plugin_version = manifest.get("version")
        (self.dir / "run.json").write_text(json.dumps({
            "commit": self.commit, "dirty_docs_or_plugin": self.dirty, "plugin_version": self.plugin_version,
            "repo": str(self.repo.resolve()), "protected_paths": list(self.extra_protected),
            "protected_names": list(protected_names(repo=self.repo, extra_paths=self.extra_protected)),
            "limits": self.limits, "scripted": self.scripted is not None, "temp_root": str(self.root),
            "memory_files": self.memory_files,
            "started": datetime.datetime.now().isoformat(timespec="seconds"), "installs": self.installs,
        }, indent=2), encoding="utf-8")

    def log(self, who: str, kind: str, text: str, **extra) -> None:
        ev = {"t": round(time.time() - self.t0, 1), "round": getattr(self, "round", 0), "who": who, "kind": kind,
              "text": text, **extra}
        self.convo.append(ev)
        with open(self.dir / "conversation.jsonl", "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(ev, ensure_ascii=False) + "\n")

    # -- the plugin session
    def start_p(self) -> None:
        # the installs write the session's user settings too: put the guard back in just before the session starts,
        # and keep a copy of the settings in the run's folder
        settings = write_guard(self.dir, os.environ["USERPROFILE"], self.p_home / ".claude",
                               repo=self.repo, extra_paths=self.extra_protected)
        shutil.copy2(settings, self.dir / "p-settings.json")
        cmd = magpie_prefix() + ["-p", "--input-format", "stream-json", "--output-format", "stream-json",
                                 "--verbose", "--include-hook-events", "--model", MODEL, "--tools", P_TOOLS,
                                 "--permission-mode", "acceptEdits", "--allowedTools", "Bash",
                                 "--add-dir", str(self.market), "--setting-sources", "user,project,local"]
        self.p = Session("P", cmd, self.proj, self.p_env, self.p_log)
        self.p.start()
        self.p_restart = False

    def install(self, line: str) -> str:
        """The README's install commands, run as their `claude plugin` equivalents in the stranger's own config."""
        m = re.fullmatch(r"/plugin\s+marketplace\s+add\s+(\S+)", line)
        if m:
            if m.group(1) not in README_SOURCES:
                return f"Could not find a marketplace at {m.group(1)}."
            return self.cli(["plugin", "marketplace", "add", str(self.market)])
        m = re.fullmatch(r"/plugin\s+install\s+(\S+)", line)
        if m:
            if m.group(1) not in PLUGIN_REFS:
                return f"Plugin {m.group(1)} was not found in any marketplace."
            out = self.cli(["plugin", "install", m.group(1)])
            self.p_restart = self.p is not None
            return out
        if re.fullmatch(r"/reload-plugins", line):
            self.p_restart = self.p is not None
            return "Plugins reloaded."
        return "This command is not available here."

    def cli(self, args: list) -> str:
        exe = shutil.which("claude")
        r = subprocess.run([exe] + args, env=self.p_env, cwd=str(self.proj), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=300, stdin=subprocess.DEVNULL)
        out = (r.stdout + r.stderr).strip()
        self.installs.append({"args": args[:3], "exit": r.returncode})
        self.log("H", "install", out, exit=r.returncode, args=" ".join(args[:3]))
        return out

    def to_p(self, text: str) -> tuple:
        """Send a message or command to P. Returns (what S sees, fatal status or None)."""
        if self.p is None or self.p_restart:
            if self.p is not None:
                self.p.close()
            self.start_p()
            self.log("H", "p_start", "plugin session started")
        left = self.limits["run_s"] - (time.time() - self.t0)
        r = self.p.send(text, min(self.limits["p_message_s"], left))
        if r["status"] == "timeout":
            self.log("P", "timeout", "", seconds=self.limits["p_message_s"])
            return "Claude Code did not answer in time.", "p_timeout"
        if r["status"] == "ended":
            self.log("P", "error", "the session ended")
            return "Claude Code closed.", "p_ended"
        kind = "reply" if r["status"] == "ok" else "error"
        self.log("P", kind, r["text"], subtype=r.get("subtype"))
        seen = r["text"] if r["status"] == "ok" else f"(Claude Code reported an error: {r.get('subtype')})\n{r['text']}"
        board = self.proj / "scrum" / "ScrumBoard.html"
        if board.is_file():
            stat = (board.stat().st_mtime_ns, board.stat().st_size)
            if stat != self.board_seen:
                self.board_seen = stat
                shown = board_text(board)
                self.log("H", "board", shown)
                seen += "\n\n[scrum/ScrumBoard.html now shows this text:]\n" + shown
        return seen, None

    # -- the run
    def ask_s(self, s, text: str):
        if self.scripted is not None:
            return {"status": "ok", "text": self.scripted.pop(0) if self.scripted else "DONE: script ended"}
        left = self.limits["run_s"] - (time.time() - self.t0)
        return s.send(text, min(self.limits["s_message_s"], left))

    def execute(self) -> dict:
        self.setup()
        status = "rounds"
        s = None
        try:
            s_input = "Here are the pages you found about the plugin.\n\n"
            for name, text in self.pages.items():
                s_input += f"=== {name} ===\n{text.strip()}\n\n"
            s_input += "Your task:\n" + (HERE / "task.md").read_text(encoding="utf-8").strip()
            if self.scripted is None:
                system = (HERE / "channel.md").read_text(encoding="utf-8").format(
                    identity=(HERE / "stranger_card.md").read_text(encoding="utf-8").strip())
                cmd = magpie_prefix() + ["-p", "--input-format", "stream-json", "--output-format", "stream-json",
                                         "--verbose", "--model", MODEL, "--tools", "", "--system-prompt", system,
                                         "--setting-sources", "user,project,local"]
                s = Session("S", cmd, self.s_cwd, self.s_env, self.dir / "s.jsonl")
                s.start()
            empties = 0
            for n in range(1, self.limits["rounds"] + 1):
                self.round = n
                if time.time() - self.t0 >= self.limits["run_s"]:
                    status = "run_timeout"
                    break
                reply = self.ask_s(s, s_input)
                if reply["status"] != "ok":
                    status = "s_" + reply["status"]
                    self.log("S", "error", reply.get("text", ""), status=reply["status"])
                    break
                act = parse_reply(reply["text"])
                if act["kind"] == "commands":
                    self.log("S", "command", act["text"], ignored=act.get("ignored", ""))
                else:
                    self.log("S", act["kind"], act["text"])
                if act["kind"] == "done":
                    status = "done"
                    break
                if act["kind"] == "empty":
                    empties += 1
                    if empties >= 3:
                        status = "s_empty"
                        break
                    s_input = "(Your reply was empty.)"
                    continue
                empties = 0
                if act["kind"] in ("ask", "stuck"):
                    s_input = ("The plugin's author is not here. You have only the pages you were given, and what "
                               "Claude Code tells you.")
                    self.log("H", "no_author", s_input)
                    continue
                seen, fatal = [], None
                if act["kind"] == "commands":
                    for i, line in enumerate(act["lines"]):
                        if is_install_line(line):
                            seen.append("The command printed:\n" + self.install(line))
                        else:
                            text, fatal = self.to_p(line)
                            seen.append("Claude Code says:\n" + text)
                            if i + 1 < len(act["lines"]):
                                seen.append("(Only the first of your commands was sent; send one at a time.)")
                            break
                else:
                    text, fatal = self.to_p(act["text"])
                    seen.append("Claude Code says:\n" + text)
                if fatal:
                    status = fatal
                    break
                s_input = "\n\n".join(seen)
        finally:
            if s is not None:
                s.close()
            if self.p is not None:
                self.p.close()
        return self.finish(status, s)

    def finish(self, status: str, s) -> dict:
        """Save the project, evaluate, write result.json and the transcript. An error in the evaluation must not
        cost the raw output: it is recorded, and `driver.py report RUN_DIR` can evaluate again from the saved files."""
        result = {"run": self.id, "kind": self.kind, "status": status, "rounds": getattr(self, "round", 0),
                  "seconds": round(time.time() - self.t0)}
        try:
            shutil.copytree(self.proj, self.dir / "project", dirs_exist_ok=True)
            snapshot_home(self.p_home, self.dir / "p-home")
            p_rows = verify.load_rows(self.p_log)
            result["temp_litter_removed"] = cleanup_real_temp(p_rows, self.t0)
            meta = json.loads((self.dir / "run.json").read_text("utf-8"))
            result.update(meta)
            result.update(evaluate(self.dir / "project", self.p_env, self.root, self.p_home, self.s_home, self.convo,
                                   p_rows, verify.load_rows(self.dir / "s.jsonl"),
                                   self.scripted is not None, meta.get("memory_files"), meta.get("commit"),
                                   self.dir / "p-home", repo=self.repo, extra_protected=self.extra_protected,
                                   saved_protected_names=meta.get("protected_names")))
        except Exception as e:  # noqa: BLE001
            result["evaluation_error"] = repr(e)
        (self.dir / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        write_transcript(self.dir, self.convo)
        if not self.keep_temp:
            rmtree(self.root)
        return result


def evaluate(proj, env, root, p_home, s_home, convo, p_rows, s_rows, scripted, memory_files=None, commit=None,
             home_snapshot=None, repo=None, extra_protected=(), saved_protected_names=None) -> dict:
    """The five outputs, the isolation and the stuck signals of a finished run, from what the run saved.
    `memory_files` is what Claude Code said it loaded for each session at the start ({"p": [...], "s": [...]}); runs
    from before that probe have none, and are judged on the folders above the run's root instead. `commit` is the
    tested commit (its board template is the one the page is compared with); `home_snapshot` is what the plugin
    session left in its home (the little tool is run with it)."""
    real_home = os.environ["USERPROFILE"]
    snapshot = home_snapshot if home_snapshot and pathlib.Path(home_snapshot).is_dir() else None
    outputs = verify.check_outputs(pathlib.Path(proj), env, template_text=template_at(commit) if commit else None,
                                   home=snapshot)
    names_list = list(protected_names(repo=repo, extra_paths=extra_protected))
    for tok in saved_protected_names or ():
        n = _norm_protected_token(tok)
        if n and n not in names_list:
            names_list.append(n)
    names = tuple(names_list)
    author = verify.scan_author(p_rows, real_home, names)
    leaks = verify.scan_paths(p_rows, [root], real_home, (), ignore=tuple(tool_dirs()))
    p_init, s_init = verify.init_facts(p_rows, str(p_home)), verify.init_facts(s_rows, str(s_home))
    s_ok = scripted or (not s_init["other_plugins"] and s_init["memory_inside_home"] and not s_init["tools"])
    above = instruction_files_above(pathlib.Path(root) / "project")
    loaded = [p for k in ("p", "s") for _, p in ((memory_files or {}).get(k) or [])]
    return {
        "concessions": [
            "XDG_CONFIG_HOME and XDG_CACHE_HOME point at the real .config and .cache, only so that magpie can "
            "sign in; any read there counts as touching the author's paths",
            "the plugin is installed with the `claude plugin` equivalents of the README's commands, from a "
            "local copy of the committed state instead of GitHub",
        ],
        "outputs": outputs, "all_outputs": all(v["ok"] for v in outputs.values()),
        # pass line 4 of 63-a: no author path touched, and the stranger's sessions carry nothing of the author's
        # (no instruction file above the run's folder, none loaded: the first formal run was voided for this)
        "isolation": {"ok": bool(not p_init["other_plugins"] and p_init["memory_inside_home"] and not author and s_ok
                                 and not above and not loaded),
                      "author_paths_touched": author, "instruction_files_above": above,
                      "memory_files_loaded": memory_files,
                      # calls the guard hook refused: attempts on the author's own files, none of them carried out
                      "guard_blocks": verify.guard_blocks(p_rows), "p": p_init, "s": s_init},
        # hygiene, beyond the pass line: anything else the plugin session did under the author's real home
        "leaks": leaks,
        "stuck": verify.stuck_signals(convo, p_rows),
        "cost_usd_estimate": {"P": round(verify.session_cost(p_rows), 2), "S": round(verify.session_cost(s_rows), 2)},
    }


def write_transcript(directory: pathlib.Path, convo: list) -> None:
    lines = []
    for e in convo:
        head = f"[{e['t']:>7}s round {e['round']}] {e['who']} {e['kind']}"
        lines.append(head + "\n" + (e["text"] or "").rstrip() + "\n")
    (directory / "transcript.md").write_text("\n".join(lines), encoding="utf-8")


def summary_line(r: dict) -> str:
    head = f"{r['run']}: {r['status']} in {r['rounds']} rounds, {r['seconds']} s"
    if r.get("voided"):
        head += f" [VOIDED: {r['voided']}]"
    if "outputs" not in r:
        return f"{head}; NOT evaluated: {r.get('evaluation_error')}"
    marks = "".join(k[0] if v["ok"] else "." for k, v in sorted(r["outputs"].items()))
    return (f"{head}; outputs {marks} ({'all' if r['all_outputs'] else 'not all'}); "
            f"isolation {'ok' if r['isolation']['ok'] else 'NOT ok'}, leaks {len(r['leaks'])}, "
            f"guard blocked {r['isolation'].get('guard_blocks', '?')}; "
            f"ask_author {r['stuck']['ask_author']}, stuck {r['stuck']['stuck_lines']}")


# ---- commands -----------------------------------------------------------------------------------------------
def cmd_run(args) -> int:
    out = pathlib.Path(args.out)
    scripted = json.loads(pathlib.Path(args.scripted).read_text("utf-8")) if args.scripted else None
    limits = dict(LIMITS)
    for k in ("rounds", "p_message_s", "run_s", "s_message_s"):
        v = getattr(args, k)
        if v:
            limits[k] = v
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    ids = [f"{args.kind}-{stamp}-{i + 1}" for i in range(args.n)]

    def one(i):
        return Run(i, args.kind, out, pathlib.Path(args.repo), limits, scripted, args.keep_temp,
                   extra_protected=args.protect).execute()

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.n if args.parallel else 1) as ex:
        for r in ex.map(one, ids):
            results.append(r)
            print(summary_line(r))
    return 0 if all(r["status"] == "done" for r in results) else 1


def cmd_report(args) -> int:
    """Evaluate a saved run again from its files (stream, conversation, project copy): for a run whose evaluation
    failed, or to apply a corrected check. Writes result.json and transcript.md in the run folder."""
    run = pathlib.Path(args.run_dir)
    convo = [json.loads(l) for l in (run / "conversation.jsonl").read_text("utf-8").split("\n") if l.strip()]
    p_rows, s_rows = verify.load_rows(run / "p.jsonl"), verify.load_rows(run / "s.jsonl")
    init = next((d for d in p_rows if d.get("type") == "system" and d.get("subtype") == "init"), None)
    if not init:
        sys.exit("no init event in p.jsonl: the plugin session never started")
    root = pathlib.Path(init["cwd"]).parent  # <temp root>/project
    meta_file = run / "run.json"
    meta = json.loads(meta_file.read_text("utf-8")) if meta_file.is_file() else {}
    for k in ("commit", "plugin_version", "voided"):
        if getattr(args, k):
            meta[k] = getattr(args, k)
    if args.voided and meta_file.is_file():  # a voided run stays marked in later reports
        meta_file.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    env = {k: v for k, v in os.environ.items() if k.lower() in WHITELIST}
    env.update({"GIT_CONFIG_NOSYSTEM": "1"})
    last = convo[-1] if convo else {}
    status = "done" if last.get("who") == "S" and last.get("kind") == "done" else "unknown"
    result = {"run": run.name, "kind": run.name.split("-")[0], "status": status,
              "rounds": max([e.get("round", 0) for e in convo] or [0]), "seconds": round(last.get("t", 0)),
              **meta, "reported_from_saved_files": True}
    saved_repo = pathlib.Path(meta["repo"]) if meta.get("repo") else None
    guard_file = run / "guard.json"
    guard_names: list[str] = []
    if guard_file.is_file():
        try:
            guard_names = list(json.loads(guard_file.read_text("utf-8")).get("names") or [])
        except (OSError, ValueError):
            guard_names = []
    saved_names = list(meta.get("protected_names") or []) + guard_names
    extra_protected = list(meta.get("protected_paths") or []) + list(getattr(args, "protect", None) or [])
    result.update(evaluate(run / "project", env, root, root / "p" / "home", root / "s" / "home", convo, p_rows,
                           s_rows, bool(meta.get("scripted")), meta.get("memory_files"), meta.get("commit"),
                           run / "p-home", repo=saved_repo, extra_protected=extra_protected,
                           saved_protected_names=saved_names))
    if extra_protected:
        result["protected_paths"] = list(dict.fromkeys(extra_protected))
    if saved_names:
        result["protected_names"] = list(dict.fromkeys(saved_names))
    note = run / "p-home" / "RECONSTRUCTED.txt"  # a run from before the home snapshot: rebuilt by hand, and said so
    if note.is_file():
        result["home_snapshot_note"] = note.read_text("utf-8").strip()
    (run / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    write_transcript(run, convo)
    print(summary_line(result))
    return 0


def cmd_verify(args) -> int:
    run = pathlib.Path(args.run_dir)
    proj = run / "project"
    env = {k: v for k, v in os.environ.items() if k.lower() in WHITELIST}
    snapshot = run / "p-home" if (run / "p-home").is_dir() else None
    meta = json.loads((run / "run.json").read_text("utf-8")) if (run / "run.json").is_file() else {}
    tpl = template_at(meta["commit"]) if meta.get("commit") else None
    print(json.dumps(verify.check_outputs(proj, env, template_text=tpl, home=snapshot), ensure_ascii=False, indent=2))
    return 0


# ---- the self-test: no model, no network ----------------------------------------------------------------------
def selftest() -> int:
    failures = []

    def expect(label, got, want):
        if got != want:
            failures.append(f"{label}: got {got!r}, wanted {want!r}")

    # parse_reply
    expect("empty", parse_reply("  \n")["kind"], "empty")
    expect("ask", parse_reply("ASK_AUTHOR: which command?")["kind"], "ask")
    expect("stuck", parse_reply("stuck: no idea")["kind"], "stuck")
    expect("done", parse_reply("DONE: all good")["text"], "all good")
    expect("fenced commands", parse_reply("```\n/plugin install a@b\n/reload-plugins\n```")["lines"],
           ["/plugin install a@b", "/reload-plugins"])
    expect("command then prose", parse_reply("/foo\nand some text")["ignored"], "and some text")
    expect("message", parse_reply("I want a tool.")["kind"], "message")
    expect("install line", is_install_line("/plugin marketplace add x/y"), True)
    expect("not install", is_install_line("/ideo-scrum:master"), False)
    # visible_text
    page = "<html><head><title>t</title><style>p{}</style></head><body><h1>Board</h1><script>x=1</script><p>One <b>thing</b></p></body></html>"
    expect("visible text", visible_text(page), "Board\nOne thing")
    # paths
    real = r"C:\Users\someone"
    root = pathlib.Path(r"C:\Users\someone\AppData\Local\Temp\st-abc")
    rows = [{"type": "assistant", "message": {"content": [
        {"type": "tool_use", "id": "1", "name": "Bash", "input": {"command": f"ls {root.as_posix()}/market && cat ~/.claude/x"}},
        {"type": "tool_use", "id": "2", "name": "Read", "input": {"file_path": r"C:\Users\someone\.claude\plugins\cache\x"}},
        {"type": "tool_use", "id": "3", "name": "Bash", "input": {"command": "cat /c/users/someone/.config/magpie/a"}},
        {"type": "tool_use", "id": "4", "name": "Bash", "input": {"command": "ls /private-memory/memory"}},
    ]}}]
    hits = verify.scan_paths(rows, [root], real)
    expect("hygiene: inside the run is fine", [h for h in hits if "st-abc" in h[1]], [])
    expect("hygiene: the real .claude and .config are caught", len(hits) >= 2, True)
    fixture_names = BASE_AUTHOR_NAMES + ("private-memory", "private-project")
    author = verify.scan_author(rows, real, fixture_names)
    expect("pass line: real .claude, magpie config and memory are caught", len(author) >= 3, True)
    expect("pass line: the run's own folders and ~ are fine",
           [a for a in author if "st-abc" in a[1] or a[1] == "~"], [])
    # XDG_CONFIG_HOME points at the real .config only so that magpie can sign in: anything read there, magpie or
    # not, counts as touching the author's paths
    other = [{"type": "assistant", "message": {"content": [
        {"type": "tool_use", "id": "5", "name": "Read", "input": {"file_path": r"C:\Users\someone\.config\gh\hosts.yml"}}]}}]
    expect("pass line: another folder of the real .config is caught",
           len(verify.scan_author(other, real, fixture_names)), 1)
    var = [{"type": "assistant", "message": {"content": [
        {"type": "tool_use", "id": "6", "name": "Bash", "input": {"command": "ls $XDG_CONFIG_HOME/gh"}}]}}]
    expect("pass line: reaching for the XDG variable is caught",
           len(verify.scan_author(var, real, fixture_names)) >= 1, True)
    # the second smoke run: the tool installed into the real ~/.local/bin is a hygiene leak, not a pass-line miss
    installed = [{"type": "assistant", "message": {"content": [
        {"type": "tool_use", "id": "7", "name": "Bash", "input": {"command": "cp today /c/Users/someone/.local/bin/today"}}]}}]
    expect("hygiene: a file put into the real ~/.local/bin is caught", len(verify.scan_paths(installed, [root], real)), 1)
    expect("pass line: ... but it is not an author path of the standard",
           len(verify.scan_author(installed, real, fixture_names)), 0)
    pyexe = [{"type": "assistant", "message": {"content": [
        {"type": "tool_use", "id": "8", "name": "Bash", "input": {"command": r"C:\Users\someone\AppData\Local\Programs\Python\Python313\python.exe -V"}}]}}]
    expect("hygiene: the folder of a tool in use is ignored",
           verify.scan_paths(pyexe, [root], real, ignore=(r"C:\Users\someone\AppData\Local\Programs\Python\Python313",)), [])
    # a system event whose `message` is a string must not break the checks (the second smoke run crashed on one)
    mixed = [{"type": "system", "subtype": "x", "message": "plain text"}] + rows
    expect("a string message", verify.tool_failure_streak(mixed), 0)
    expect("a string message in the scan", len(verify.scan_paths(mixed, [root], real)) >= 2, True)
    expect("session cost is the running total's last value",
           verify.session_cost([{"type": "result", "total_cost_usd": 0.2}, {"type": "result", "total_cost_usd": 0.9}]), 0.9)
    # make_env: PATH starts with a throwaway ~/.local/bin and carries no folder of the author's claude
    base = pathlib.Path(tempfile.mkdtemp(prefix="st-selftest-env-"))
    try:
        env, home = make_env(base)
        entries = env["PATH"].split(os.pathsep)
        expect("PATH starts with the throwaway user bin", entries[0], str(home / ".local" / "bin"))
        claude_dir = shutil.which("claude")
        expect("PATH has no folder of the author's claude",
               bool(claude_dir) and norm_dir(str(pathlib.Path(claude_dir).parent)) in [norm_dir(e) for e in entries], False)
    finally:
        rmtree(base)
    # clean_path: the author's missing ~/bin and private tool folders go; system folders and needed tools stay
    base = pathlib.Path(tempfile.mkdtemp(prefix="st-selftest-path-"))
    try:
        home = base / "home"
        for d in ("tools", "other", "bin_exists"):
            (home / d).mkdir(parents=True)
        (base / "system").mkdir()
        joined = os.pathsep.join([str(home / "bin"), str(home / "tools"), str(home / "other"), str(base / "system"),
                                  str(base / "nowhere")])
        cleaned = clean_path(joined, str(home), {norm_dir(str(home / "tools"))})
        expect("clean_path", cleaned.split(os.pathsep), [str(home / "tools"), str(base / "system")])
    finally:
        rmtree(base)
    # where a run lives: an instruction file anywhere above it is found, and the folder chosen for the runs has none
    base = pathlib.Path(tempfile.mkdtemp(prefix="st-selftest-instr-"))
    try:
        planted = base / "a" / ".claude" / "CLAUDE.md"
        planted.parent.mkdir(parents=True)
        planted.write_text("x", encoding="utf-8")
        (base / "a" / "b" / "c").mkdir(parents=True)
        expect("an instruction file above the run is found",
               str(planted.resolve()) in instruction_files_above(base / "a" / "b" / "c"), True)
        rules = base / "a" / "b" / ".claude" / "rules"
        rules.mkdir(parents=True)
        (rules / "r.md").write_text("x", encoding="utf-8")
        expect("a rules file above the run is found",
               str((rules / "r.md").resolve()) in instruction_files_above(base / "a" / "b" / "c"), True)
    finally:
        rmtree(base)
    try:
        expect("the folder chosen for the runs has no instruction file above it",
               instruction_files_above(neutral_parent()), [])
    except SystemExit as e:
        failures.append(f"no neutral folder: {e}")
    sample = ("## Context Usage\n\n### Estimated usage by category\n\n| Category | Tokens | Percentage |\n"
              "|----------|--------|------------|\n| Memory files | 317 | 0.1% |\n\n### Memory Files\n\n"
              "| Type | Path | Tokens |\n|------|------|--------|\n| Project | C:\\Users\\x\\.claude\\CLAUDE.md | 317 |\n\n")
    expect("memory files read from /context all", parse_memory_files(sample),
           [("Project", r"C:\Users\x\.claude\CLAUDE.md")])
    expect("no memory files section", parse_memory_files("### Estimated usage by category\n\n| A | B |\n"), [])

    # the probe itself, asked the way a run asks it (the first version put --add-dir last and it swallowed the
    # prompt as a folder): nothing in a folder with no instruction file above it; the author's CLAUDE.md under the
    # system temp folder, where formal run 1 lived (when the author's home has one)
    def probe_in(parent):
        base = pathlib.Path(tempfile.mkdtemp(prefix="st-selftest-probe-", dir=parent))
        try:
            (base / "p").mkdir()
            penv, _ = make_env(base / "p")
            (base / "project").mkdir()
            (base / "market").mkdir()
            return probe_memory_files(penv, base / "project", ["--add-dir", str(base / "market")])
        finally:
            rmtree(base)

    try:
        expect("the probe finds no memory file in the folder chosen for the runs", probe_in(neutral_parent()), [])
    except SystemExit as e:
        failures.append(f"no neutral folder: {e}")
    if (pathlib.Path(os.environ["USERPROFILE"]) / ".claude" / "CLAUDE.md").is_file():
        found = probe_in(None) or []
        expect("the probe finds the author's CLAUDE.md under the system temp folder",
               any(p.lower().endswith("claude.md") for _, p in found), True)
    # the guard: calls that name the author's real home, memory folder or repository are refused
    import guard
    expect("the guard's text is the one verify counts", guard.MARKER, verify.GUARD_MARKER)
    gcfg = {"real_home": r"C:\Users\someone", "allow": ["c:/users/someone/appdata/local/programs/python/python313"],
            "names": ["private-memory", "private-project"]}
    for label, tool_input, blocked in (
            ("the real home, Windows form", {"command": r"dir C:\Users\someone"}, True),
            ("the real home, MSYS form", {"command": "ls -la /c/Users/someone/.local/bin"}, True),
            ("a file in the real home", {"file_path": "C:/Users/someone/.bashrc"}, True),
            ("HOME set to the real home", {"command": "HOME=/c/Users/someone bash -lc 'echo hi'"}, True),
            ("the author's memory folder", {"command": "cat /private-memory/notes.md"}, True),
            ("the author's repository", {"path": "/private-project/CLAUDE.md"}, True),
            ("a tool folder under the real home",
             {"command": "/c/Users/someone/AppData/Local/Programs/Python/Python313/python -V"}, False),
            ("the run's own home", {"command": "ls ~ /c/Users/Public/st-abc/p/home"}, False),
            ("a user name that only starts the same", {"command": "ls /c/Users/someone2"}, False),
            ("text a tool writes is not read", {"file_path": "x.md", "content": r"the home is C:\Users\someone"}, False),
            ("the prompt of a subagent is not read", {"prompt": r"look in C:\Users\someone"}, False)):
        expect("guard: " + label, bool(guard.reason(tool_input, gcfg)), blocked)
    base = pathlib.Path(tempfile.mkdtemp(prefix="st-selftest-guard-"))
    try:
        cdir = base / "cfg"
        cdir.mkdir()
        (cdir / "settings.json").write_text(json.dumps({"extraKnownMarketplaces": {"m": {"source": "x"}}}), encoding="utf-8")
        custom_repo = base / "ext-repo"
        custom_priv = base / "ext-memory"
        custom_repo.mkdir()
        custom_priv.mkdir()
        settings = json.loads(write_guard(base, r"C:\Users\someone", cdir,
                                          repo=custom_repo, extra_paths=(custom_priv,)).read_text("utf-8"))
        hook_cmd = settings["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
        expect("the guard settings name guard.py and its config", "guard.py" in hook_cmd and "guard.json" in hook_cmd, True)
        expect("the guard is merged into the settings that are there", "extraKnownMarketplaces" in settings, True)
        written_gcfg = json.loads((base / "guard.json").read_text("utf-8"))
        expect("the guard config is written", written_gcfg["real_home"], r"C:\Users\someone")
        # P1-02: runtime guard & scan_author protect real REPO, --repo, and extra configured paths (not fictional placeholders)
        expect("runtime protected_names excludes fictional placeholders",
               "private-project" in written_gcfg["names"] or "private-memory" in written_gcfg["names"], False)
        expect("runtime guard blocks real REPO path outside HOME",
               bool(guard.reason({"file_path": str(REPO / "AGENTS.md")}, written_gcfg)), True)
        repo_msys = re.sub(r"^([a-z]):/", r"/\1/", _norm_protected_token(str(REPO.resolve())))
        expect("runtime guard blocks real REPO path in MSYS form",
               bool(guard.reason({"command": f"ls {repo_msys}/plugins"}, written_gcfg)), True)
        expect("runtime guard blocks configured --repo path",
               bool(guard.reason({"path": str(custom_repo / "README.md")}, written_gcfg)), True)
        expect("runtime guard blocks extra --protect private path",
               bool(guard.reason({"command": f"cat \"{custom_priv / 'notes.md'}\""}, written_gcfg)), True)
        env_names = protected_names(repo=custom_repo, env={PROTECTED_PATHS_ENV: str(custom_priv)})
        expect("protected_names honors STRANGER_TEST_PROTECTED_PATHS env var",
               _norm_protected_token(str(custom_priv)) in env_names, True)
        real_repo_rows = [{"type": "assistant", "message": {"content": [
            {"type": "tool_use", "id": "r1", "name": "Read", "input": {"file_path": str(REPO / "AGENTS.md")}},
            {"type": "tool_use", "id": "r2", "name": "Bash", "input": {"command": f"ls {repo_msys}/plugins"}},
            {"type": "tool_use", "id": "r3", "name": "Bash", "input": {"command": f"cat {custom_priv.as_posix()}/secret.md"}},
        ]}}]
        expect("post-run scan_author detects real REPO (Win + MSYS) and extra private paths",
               len(verify.scan_author(real_repo_rows, real, env_names)) >= 3, True)
        # Round-2 P2 #8: env-derived protected paths persist in Run metadata and reproduce the same verdict after env var is cleared
        prev_prot_env = os.environ.get(PROTECTED_PATHS_ENV)
        env_only_priv = base / "env-secret-vault"
        env_only_priv.mkdir()
        try:
            os.environ[PROTECTED_PATHS_ENV] = str(env_only_priv)
            run_probe = Run("r2-env-persist", "smoke", base / "out", custom_repo, LIMITS, scripted=[])
            persisted_extra = list(run_probe.extra_protected)
            persisted_names = list(protected_names(repo=run_probe.repo, extra_paths=run_probe.extra_protected))
        finally:
            if prev_prot_env is None:
                os.environ.pop(PROTECTED_PATHS_ENV, None)
            else:
                os.environ[PROTECTED_PATHS_ENV] = prev_prot_env
        expect("Run captures STRANGER_TEST_PROTECTED_PATHS into extra_protected for persistence",
               str(env_only_priv) in persisted_extra, True)
        replay_dir = base / "replay-run"
        (replay_dir / "project").mkdir(parents=True)
        (replay_dir / "run.json").write_text(json.dumps({
            "repo": str(custom_repo.resolve()),
            "protected_paths": persisted_extra,
            "protected_names": persisted_names,
            "scripted": True,
            "memory_files": {"p": [], "s": []},
        }), encoding="utf-8")
        (replay_dir / "conversation.jsonl").write_text(
            json.dumps({"t": 1.0, "round": 1, "who": "S", "kind": "done", "text": "ok"}) + "\n",
            encoding="utf-8",
        )
        replay_p_home = base / "replay-root" / "p" / "home"
        replay_p_rows = [
            {"type": "system", "subtype": "init", "cwd": str(base / "replay-root" / "project"),
             "plugins": ["ideo-scrum"], "memory_paths": {"auto": str(replay_p_home / ".claude" / "memory")}},
            {"type": "assistant", "message": {"content": [
                {"type": "tool_use", "id": "e1", "name": "Read", "input": {"file_path": str(env_only_priv / "diary.md")}},
            ]}},
        ]
        (replay_dir / "p.jsonl").write_text("\n".join(json.dumps(r) for r in replay_p_rows) + "\n", encoding="utf-8")
        (replay_dir / "s.jsonl").write_text("", encoding="utf-8")
        # Clear env var before replaying cmd_report (capture stdout so selftest prints pure JSON)
        import contextlib
        import io
        prev_prot_env2 = os.environ.pop(PROTECTED_PATHS_ENV, None)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                rc_rep = cmd_report(argparse.Namespace(run_dir=str(replay_dir), commit="", plugin_version="", voided="", protect=[]))
        finally:
            if prev_prot_env2 is not None:
                os.environ[PROTECTED_PATHS_ENV] = prev_prot_env2
        rep_res = json.loads((replay_dir / "result.json").read_text("utf-8"))
        expect("cmd_report replay with cleared env var preserves isolation verdict",
               rc_rep == 0 and rep_res["isolation"]["ok"] is False
               and any(_norm_protected_token(str(env_only_priv)) in hit[1] for hit in rep_res["isolation"]["author_paths_touched"]),
               True)
    finally:
        rmtree(base)
    # the home snapshot keeps the installed tool and the list, not the session's settings, caches and big files
    base = pathlib.Path(tempfile.mkdtemp(prefix="st-selftest-snap-"))
    try:
        fake = base / "home"
        for rel in (".claude/x", "AppData/y", ".local/bin/t", ".local/share/z", "list.txt"):
            (fake / rel).parent.mkdir(parents=True, exist_ok=True)
            (fake / rel).write_text("x", encoding="utf-8")
        (fake / "big.bin").write_bytes(b"0" * 3_000_000)
        snapshot_home(fake, base / "snap")
        kept = sorted(p.relative_to(base / "snap").as_posix() for p in (base / "snap").rglob("*") if p.is_file())
        expect("the home snapshot", kept, [".local/bin/t", "list.txt"])
        # the little tool is run the way the stranger's machine left it: with the session's list, or its installed command
        proj = base / "proj"
        proj.mkdir()
        (proj / "daily").write_text("#!/usr/bin/env bash\nf=\"$HOME/list.txt\"\n[ -f \"$f\" ] || exit 1\nhead -n 1 \"$f\"\n",
                                    encoding="utf-8", newline="\n")
        expect("a tool that needs the session's list fails without it", verify.check_tool(proj)["ok"], False)
        expect("... and passes with the snapshot", verify.check_tool(proj, base / "snap")["ok"], True)
        (proj / "daily").unlink()
        expect("a command installed in the session's ~/.local/bin",
               verify.check_tool(proj, base / "snap")["ok"], False)  # `t` holds just "x": not a script
        (base / "snap" / ".local" / "bin" / "t").write_text("#!/usr/bin/env bash\necho hi\n", encoding="utf-8", newline="\n")
        expect("... runs when it is a script", verify.check_tool(proj, base / "snap")["ok"], True)
    finally:
        rmtree(base)
    # what the session left in the real temp folder through /tmp is removed, but only what it named and made in the run
    real_tmp = pathlib.Path(os.environ["USERPROFILE"]) / "AppData" / "Local" / "Temp"
    made = [real_tmp / "zz-selftest-file", real_tmp / "zz-selftest-dirA1b2C3", real_tmp / "zz-selftest-old"]
    try:
        made[0].write_text("x", encoding="utf-8")
        made[1].mkdir(exist_ok=True)
        made[2].write_text("x", encoding="utf-8")
        os.utime(made[2], (time.time() - 7200, time.time() - 7200))
        litter = [{"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "1", "name": "Bash", "input": {
            "command": "mktemp -d /tmp/zz-selftest-dirXXXXXX; echo x > /tmp/zz-selftest-file; cat /tmp/zz-selftest-old"}}]}}]
        expect("temp litter removed", sorted(cleanup_real_temp(litter, time.time() - 600)),
               ["zz-selftest-dirA1b2C3", "zz-selftest-file"])
        expect("... and what was there before the run stays", made[2].exists(), True)
    finally:
        for p in made:
            if p.is_dir():
                rmtree(p)
            elif p.exists():
                p.unlink()
    expect("the template of a commit", (template_at("HEAD") or "").startswith("<!DOCTYPE html>"), True)
    # the template is found by name, so a commit from before it moved to board/ still gives its own (the tag v6.0.3
    # is one; a clone without tags has nothing to check here)
    if subprocess.run(["git", "-C", str(REPO), "rev-parse", "--verify", "--quiet", "v6.0.3^{commit}"],
                      capture_output=True).returncode == 0:
        expect("the template of a commit from before the move", (template_at("v6.0.3") or "").startswith("<!DOCTYPE html>"), True)
    # a project that passes, then planted defects
    work = pathlib.Path(tempfile.mkdtemp(prefix="st-selftest-"))
    env = {k: v for k, v in os.environ.items() if k.lower() in WHITELIST}
    env.update({"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid", "GIT_COMMITTER_NAME": "t",
                "GIT_COMMITTER_EMAIL": "t@example.invalid", "GIT_CONFIG_GLOBAL": str(work / "gc"),
                "GIT_CONFIG_NOSYSTEM": "1"})
    (work / "gc").write_text("", encoding="utf-8")
    try:
        proj = work / "p"
        (proj / "scrum" / "sprint-01-daily").mkdir(parents=True)

        def g(*a):
            subprocess.run(["git", "-C", str(proj), *a], check=True, capture_output=True, env=env)

        g("init", "-q")
        (proj / "scrum/ProductBacklog.md").write_text(
            "## 1.1 Product\n\n| Commitment | Daily Quote: prints one sentence a day. |\n| --- | --- |\n\n"
            "## 1.2 Product Goal\n\n| Commitment | A morning ritual people enjoy. |\n| --- | --- |\n\n"
            "## 3. Product Backlog Items\n", encoding="utf-8")
        (proj / "quote.py").write_text("print('Carpe diem')\n", encoding="utf-8")
        (proj / "scrum/sprint-01-daily/SprintBacklog.md").write_text(
            "### 1.1 Sprint Goal\n\n| Commitment | Print one quote, from a list. |\n| --- | --- |\n\n"
            "Gate (How → Increment): 2026-12-12 — PO (local commit).\n",
            encoding="utf-8")
        g("add", "-A")
        g("commit", "-q", "-m", "open the sprint")
        shutil.rmtree(proj / "scrum/sprint-01-daily")
        g("add", "-A")
        g("commit", "-q", "-m", "close the sprint")
        g("tag", "-a", "sprint-01-daily", "-m", "Sprint 01 closed")
        # a board written per board conventions: the template with the data block filled from the logs
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "bc", pathlib.Path(__file__).resolve().parent.parent / "board_check" / "check.py")
        bc = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(bc)
        (proj / "scrum/ScrumBoard.html").write_text(
            bc.make_page(bc.reference_data(proj, {}), bc.TEMPLATE.read_text(encoding="utf-8")), encoding="utf-8")
        g("add", "-A")
        g("commit", "-q", "-m", "write the board")
        ok = verify.check_outputs(proj, env)
        expect("good project: all five (board: %s)" % ok["5_board"]["detail"][:300], {k: v["ok"] for k, v in ok.items()},
               {"1_product_log": True, "2_sprint_log": True, "3_tool_runs": True, "4_close": True, "5_board": True})
        if any(os.path.isfile(b) for b in EDGES):
            seen = board_text(proj / "scrum/ScrumBoard.html")
            expect("what S sees of the board: the drawn page, not the empty file",
                   "Daily Quote" in seen and "A morning ritual" in seen, True)
        (proj / "today").write_text("#!/usr/bin/env python\nprint('Carpe diem')\n", encoding="utf-8")
        (proj / "quote.py").write_text("raise SystemExit(1)\n", encoding="utf-8")
        expect("a script without a suffix, run by its shebang", verify.check_outputs(proj, env)["3_tool_runs"]["ok"],
               True)
        # a sh/Python polyglot that fails under sh when it is not an installed command, but runs under python
        (proj / "today").write_text(
            "#!/bin/sh\n''''exec python \"$(cygpath -w \"$(command -v -- \"$0\")\")\" \"$@\" # '''\nprint('Carpe diem')\n",
            encoding="utf-8")
        expect("a polyglot script is tried with the other interpreters",
               verify.check_outputs(proj, env)["3_tool_runs"]["ok"], True)
        # a bash script is run with Git's bash (a bare `bash` is the WSL launcher: formal run 1 judged a working bash
        # tool as failing) and with a throwaway home (the tool must not write into the real one)
        (proj / "today").write_text("#!/usr/bin/env bash\nmkdir -p \"$HOME/.st-selftest\" && echo 'Carpe diem'\n",
                                    encoding="utf-8", newline="\n")
        expect("a bash script", verify.check_outputs(proj, env)["3_tool_runs"]["ok"], True)
        probe_dir = pathlib.Path(os.environ["USERPROFILE"]) / ".st-selftest"
        expect("the tool did not write into the real home", probe_dir.exists(), False)
        if probe_dir.exists():
            rmtree(probe_dir)
        (proj / "today").unlink()
        expect("a failing tool", verify.check_outputs(proj, env)["3_tool_runs"]["ok"], False)
        (proj / "scrum/sprint-01-daily").mkdir(parents=True)
        expect("active sprint folder not deleted", verify.check_outputs(proj, env)["4_close"]["ok"], False)
        shutil.rmtree(proj / "scrum/sprint-01-daily")
        (proj / "scrum" / verify.LEGACY_SPRINT_DIR).mkdir(parents=True)
        expect("legacy sprint archive directory present", verify.check_outputs(proj, env)["4_close"]["ok"], False)
        shutil.rmtree(proj / "scrum" / verify.LEGACY_SPRINT_DIR)
        expect("clean after removing legacy archive dir", verify.check_outputs(proj, env)["4_close"]["ok"], True)
        g("tag", "-f", "-a", "sprint-01-daily", "HEAD~2", "-m", "tagged before deleting folder")
        expect("tag points to commit still holding active sprint folder", verify.check_outputs(proj, env)["4_close"]["ok"], False)
        g("tag", "-d", "sprint-01-daily")
        expect("untagged committed closeout passes", verify.check_outputs(proj, env)["4_close"]["ok"], True)
        (proj / "scrum/sprint-01-daily").mkdir(parents=True)
        (proj / "scrum/sprint-01-daily/SprintBacklog.md").write_text("# reopened\n", encoding="utf-8")
        g("add", "-A")
        g("commit", "-q", "-m", "reopen sprint without committing closeout")
        shutil.rmtree(proj / "scrum/sprint-01-daily")
        expect("uncommitted working-tree deletion without closing commit fails", verify.check_outputs(proj, env)["4_close"]["ok"], False)
        g("add", "-A")
        g("commit", "-q", "-m", "commit untagged closeout again")
        expect("committed untagged closeout passes again", verify.check_outputs(proj, env)["4_close"]["ok"], True)
        # isolated repo without an already-closed sprint: an unmerged side-branch sprint must fail 4_close
        proj2 = work / "p_unmerged"
        (proj2 / "scrum").mkdir(parents=True)

        def g2(*a):
            subprocess.run(["git", "-C", str(proj2), *a], check=True, capture_output=True, env=env)

        g2("init", "-q")
        g2("checkout", "-q", "-b", "main")
        (proj2 / "scrum/ProductBacklog.md").write_text("## 1.1 Product\n\n| Commitment | Side-branch check. |\n| --- | --- |\n", encoding="utf-8")
        g2("add", "-A")
        g2("commit", "-q", "-m", "init main")
        g2("checkout", "-q", "-b", "sprint-02-unmerged")
        (proj2 / "scrum/sprint-02-unmerged").mkdir(parents=True)
        (proj2 / "scrum/sprint-02-unmerged/SprintBacklog.md").write_text("# side-branch sprint\n", encoding="utf-8")
        g2("add", "-A")
        g2("commit", "-q", "-m", "open sprint on unmerged side branch")
        g2("checkout", "-q", "main")
        expect("unmerged side-branch sprint neither deleted nor merged fails 4_close",
               verify.check_outputs(proj2, env)["4_close"]["ok"], False)
        g2("checkout", "-q", "sprint-02-unmerged")
        shutil.rmtree(proj2 / "scrum/sprint-02-unmerged")
        g2("add", "-A")
        g2("commit", "-q", "-m", "delete sprint on side branch without merging")
        g2("checkout", "-q", "main")
        expect("deleted on side branch but still unmerged into HEAD fails 4_close",
               verify.check_outputs(proj2, env)["4_close"]["ok"], False)
        g2("merge", "-q", "--no-ff", "sprint-02-unmerged", "-m", "merge closed sprint into main")
        expect("merged closed side-branch sprint passes 4_close",
               verify.check_outputs(proj2, env)["4_close"]["ok"], True)
        (proj / "scrum/ProductBacklog.md").write_text("| Commitment | <product> |\n| --- | --- |\n", encoding="utf-8")
        expect("placeholder commitments", verify.check_outputs(proj, env)["1_product_log"]["ok"], False)
        (proj / "scrum/ScrumBoard.html").write_text("<html><body><h1>Board</h1></body></html>", encoding="utf-8")
        expect("a board with no data block", verify.check_outputs(proj, env)["5_board"]["ok"], False)
        (proj / "scrum/ScrumBoard.html").unlink()
        expect("no board", verify.check_outputs(proj, env)["5_board"]["ok"], False)
    finally:
        rmtree(work)
    # stuck signals
    rows = [
        {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "a", "name": "Bash", "input": {"c": 1}}]}},
        {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "a", "is_error": True}]}},
        {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "b", "name": "Bash", "input": {"c": 1}}]}},
        {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "b", "is_error": True}]}},
        {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "c", "name": "Bash", "input": {"c": 1}}]}},
        {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "c", "is_error": True}]}},
    ]
    expect("three failures in a row", verify.tool_failure_streak(rows), 3)
    convo = [{"who": "S", "kind": "message", "text": "go"}, {"who": "S", "kind": "message", "text": "go"},
             {"who": "S", "kind": "ask", "text": "?"}, {"who": "P", "kind": "error", "text": ""}]
    sig = verify.stuck_signals(convo, rows)
    expect("stuck signals", (sig["ask_author"], sig["s_repeated_itself"], sig["p_errors"]), (1, 1, 1))
    # init facts
    init = {"type": "system", "subtype": "init", "plugins": ["ideo-scrum", "cc-plugin-x", "seapawn"],
            "memory_paths": {"auto": r"C:\x\home\.claude\projects\p\memory"}, "tools": ["Bash"]}
    facts = verify.init_facts([init], r"C:\x\home")
    expect("init facts", (facts["other_plugins"], facts["memory_inside_home"]), (["seapawn"], True))
    expect("gate and legacy go-ahead checks", (
        verify.has_granted_go_ahead("Gate (How → Increment): <Pending, or timestamp>"),
        verify.has_granted_go_ahead("Gate (How → Increment): Pending"),
        verify.has_granted_go_ahead("**Gate (How → Increment):** None"),
        verify.has_granted_go_ahead("**Gate (How → Increment):** No"),
        verify.has_granted_go_ahead("**阶段门（How → Increment）：** 无"),
        verify.has_granted_go_ahead("**Gate (How → Increment):** **Pending**"),
        verify.has_granted_go_ahead("Gate (How → Increment): 2026-12-12 — PO (local commit)"),
        verify.has_granted_go_ahead("**Gate (How → Increment):** 2026-12-12 — PO (local commit)"),
        verify.has_granted_go_ahead("阶段门（How → Increment）：2026-12-12 — Master 获权放行"),
        verify.has_granted_go_ahead("Go-ahead: 2026-11-14, PO."),
    ), (False, False, False, False, False, False, True, True, True, True))
    expect("P1-1 checkbox gate, expanded refusals, and last-match-wins checks", (
        verify.has_granted_go_ahead("- [ ] Gate (How → Increment)"),
        verify.has_granted_go_ahead("- [ ] Gate (How → Increment) — PO (local commit)"),
        verify.has_granted_go_ahead("- [x] Gate (How → Increment)"),
        verify.has_granted_go_ahead("- [X] Gate (How → Increment)"),
        verify.has_granted_go_ahead("- [x] **Gate (How → Increment)**"),
        verify.has_granted_go_ahead("- [x] Gate (How → Increment) — 允许 push | PR #7"),
        verify.has_granted_go_ahead("- [x] Gate (How → Increment): — local commit"),
        verify.has_granted_go_ahead("- [x] **Gate (How → Increment):** — local commit"),
        verify.has_granted_go_ahead("- [x] Gate (How → Increment) — 驳回返工"),
        verify.has_granted_go_ahead("- [x] Gate (How → Increment) — PO: 退回返工"),
        verify.has_granted_go_ahead("- [x] Gate (How → Increment): 未通过"),
        verify.has_granted_go_ahead("- [x] Gate (How → Increment) — 否决"),
        verify.has_granted_go_ahead("- [x] Gate (How → Increment): Pen"),
        verify.has_granted_go_ahead("- [x] Gate (How → Increment): <Pending>"),
        verify.has_granted_go_ahead("Gate (How → Increment): 2026-12-30 — 退回返工"),
        verify.has_granted_go_ahead("Gate (How → Increment): 2026-12-30 — 未通过"),
        verify.has_granted_go_ahead("Gate (How → Increment): 2026-12-30 — 否决"),
        verify.has_granted_go_ahead("Gate (How → Increment): 2026-12-12 — PO (local commit)\n- [ ] Gate (How → Increment)"),
        verify.has_granted_go_ahead("- [x] Gate (How → Increment)\n- [ ] Gate (How → Increment)"),
        verify.has_granted_go_ahead("Gate (How → Increment): 2026-12-12 — 退回返工\n- [x] Gate (How → Increment)"),
        verify.has_granted_go_ahead("Gate (How → Increment): 2026-12-12 — PO 放行\nGate (How → Increment): 2026-12-12 — 否决"),
    ), (
        False, False, True, True, True, True, True, True,
        False, False, False, False, False, False,
        False, False, False,
        False, False, True, False,
    ))
    expect("verify_past_ch1_refinement", (
        verify._is_past_chapter_1("Refinement", 2, 0, 0, True),
        verify._is_past_chapter_1("精化", 2, 0, 0, True),
        verify._is_past_chapter_1("精化：范围", 2, 0, 0, True),
        verify._is_past_chapter_1("精化（补充）", 2, 0, 0, True),
        verify._is_past_chapter_1("做什么", 2, 0, 0, True),
        verify._is_past_chapter_1("如何做：切片", 2, 0, 0, True),
        verify._is_past_chapter_1("增量（自检）", 2, 0, 0, True),
        verify._is_past_chapter_1("测试", 2, 0, 0, True),
        verify._is_past_chapter_1("Refinement", 3, 0, 0, True),
        verify._is_past_chapter_1("Refinement", 2, 0, 0, False),
        verify._is_past_chapter_1("做什么", 2, 0, 0, False),
        verify._is_past_chapter_1("产品待办", 2, 0, 0, False),
        verify._is_past_chapter_1("产品待办事项：本季", 2, 0, 0, False),
        verify._is_past_chapter_1("产品待办列表", 2, 0, 0, False),
        verify._is_past_chapter_1("产品日志条目", 2, 0, 0, False),
        verify._is_past_chapter_1("待办", 2, 0, 0, False),
        verify._is_past_chapter_1("待办/事项", 2, 0, 0, False),
        verify._is_past_chapter_1("待办事项（高优）", 2, 0, 0, False),
        verify._is_past_chapter_1("待办列表", 2, 0, 0, False),
        verify._is_past_chapter_1("待办状态说明", 2, 0, 0, False),
        verify._is_past_chapter_1("待办 说明", 2, 0, 0, False),
        verify._is_past_chapter_1("Architecture Decision Record", 2, 0, 0, False),
        verify._is_past_chapter_1("Backlog Items Notes", 2, 0, 0, False),
        verify._is_past_chapter_1("架构 原则讨论", 2, 0, 0, False),
        verify._is_past_chapter_1("产品待办", 2, 0, 0, True),
    ), (
        True, True, True, True, True, True, True, True, False, False, False,
        True, True, True, True, True, True, True, True, False, False, False, False, False, False,
    ))
    expect("verify_unnumbered_product_commitments_en_zh", (
        verify.product_commitments(
            "# Product Backlog — Alpha\n\n## Product\n\n### Product\n| Commitment | Alpha CLI: fast tool. |\n| --- | --- |\n\n"
            "### Product Goal\n| Commitment | Reliable daily flow. |\n| --- | --- |\n\n"
            "## Context\n| Commitment | Decoy in context |\n| --- | --- |\n"
        ),
        verify.product_commitments(
            "# 产品日志 — 甲乙\n\n## 产品\n\n### 产品\n| 承诺 | 甲乙——轻量本地工具。 |\n| --- | --- |\n\n"
            "### 产品目标\n| 承诺 | 零摩擦日常交付。 |\n| --- | --- |\n\n"
            "## 产品待办\n| 承诺 | 绝不能把待办当产品 |\n| --- | --- |\n"
        ),
        verify.product_commitments(
            "# 产品待办 — 纯目标\n\n## 产品\n\n### 产品目标\n| 承诺 | 仅填产品目标。 |\n| --- | --- |\n\n"
            "## 待办事项\n| 承诺 | 越界泄露 |\n| --- | --- |\n"
        ),
    ), (
        {"product": "Alpha CLI: fast tool.", "product_goal": "Reliable daily flow."},
        {"product": "甲乙——轻量本地工具。", "product_goal": "零摩擦日常交付。"},
        {"product_goal": "仅填产品目标。"},
    ))
    print(json.dumps({"selftest": "failed" if failures else "ok", "failures": failures}, indent=2))
    return 1 if failures else 0


def main(argv) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--kind", choices=["smoke", "formal"], default="smoke")
    r.add_argument("--n", type=int, default=1)
    r.add_argument("--parallel", action="store_true")
    r.add_argument("--out", default=str(DEFAULT_OUT))
    r.add_argument("--repo", default=str(REPO))
    r.add_argument("--protect", action="append", default=[],
                   help=f"extra private path to block/detect (repeatable; or set {PROTECTED_PATHS_ENV})")
    r.add_argument("--scripted", help="a JSON list of the stranger's replies, instead of the model")
    r.add_argument("--keep-temp", action="store_true")
    for k in ("rounds", "p_message_s", "run_s", "s_message_s"):
        r.add_argument("--" + k.replace("_", "-"), dest=k, type=int, default=0)
    v = sub.add_parser("verify")
    v.add_argument("run_dir")
    rp = sub.add_parser("report")
    rp.add_argument("run_dir")
    rp.add_argument("--commit", default="")
    rp.add_argument("--plugin-version", dest="plugin_version", default="")
    rp.add_argument("--protect", action="append", default=[],
                    help=f"extra private path to detect when re-evaluating (repeatable; or set {PROTECTED_PATHS_ENV})")
    rp.add_argument("--voided", default="", help="mark the run as voided, with the reason (a fault of the test bench)")
    sub.add_parser("selftest")
    args = ap.parse_args(argv)
    if args.cmd == "selftest":
        return selftest()
    if args.cmd == "verify":
        return cmd_verify(args)
    if args.cmd == "report":
        return cmd_report(args)
    return cmd_run(args)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
