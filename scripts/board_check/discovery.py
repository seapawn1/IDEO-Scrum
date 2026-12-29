"""Git and workspace log discovery with symlink/junction safety guards."""
import os
import pathlib
import re
import stat
import subprocess

from board_check.constants import (
    LEGACY_DOCS_DIR,
    LEGACY_SPRINT_ARCHIVE_DIR,
    LOG_FILES,
    PATHS,
    PRODUCT_LOG,
    REPARSE_LINK_TAGS,
    UNSAFE_FOLDER_RE,
)

def _clean_git_env(home_dir=None):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    if home_dir is not None:
        h = str(home_dir)
        env["HOME"] = h
        env["USERPROFILE"] = h
        env["XDG_CONFIG_HOME"] = h
        env["GIT_CONFIG_NOSYSTEM"] = "1"
        env["GIT_CONFIG_GLOBAL"] = os.devnull
    return env


def git(root, *args):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, encoding="utf-8", env=_clean_git_env())
    return r.stdout if r.returncode == 0 else None


def git_raw(root, *args):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, env=_clean_git_env())
    return r.stdout if r.returncode == 0 else None


def norm_nl(text):
    return text.replace("\r\n", "\n")


def _reject_json_constant(val):
    raise ValueError("non-standard JSON constant %r is not allowed" % val)


def _is_link_or_junction(path, st):
    if stat.S_ISLNK(st.st_mode):
        return True
    if getattr(st, "st_reparse_tag", 0) in REPARSE_LINK_TAGS:
        return True
    isj = getattr(os.path, "isjunction", None)
    return bool(isj and isj(path))


def inspect_workspace_path(root, rel_path, expect_dir=False):
    """Validate that every component under `root` is a real non-symlink/non-junction directory/file inside `root`.
    Returns `(resolved_path, err_msg)`: `(None, None)` when simply absent; `(None, reason)` on link/junction/escape."""
    root_path = pathlib.Path(root)
    try:
        root_real = root_path.resolve(strict=True)
    except OSError:
        return None, None
    if not root_real.is_dir():
        return None, None
    parts = pathlib.PurePosixPath(rel_path).parts if isinstance(rel_path, str) else tuple(rel_path)
    if not parts or any(p in ("", ".", "..") or "/" in p or "\\" in p for p in parts):
        return None, "invalid workspace relative path: %r" % (rel_path,)
    cur = root_path
    for idx, part in enumerate(parts):
        cur = cur / part
        rel_str = "/".join(parts[:idx + 1])
        try:
            st = os.lstat(cur)
        except (FileNotFoundError, NotADirectoryError):
            return None, None
        except OSError as e:
            return None, "unreadable workspace path %s: %s" % (rel_str, e)
        if _is_link_or_junction(cur, st):
            return None, "unsafe symlink or junction in working copy: %s" % rel_str
        if idx < len(parts) - 1:
            if not stat.S_ISDIR(st.st_mode):
                return None, None
        elif expect_dir:
            if not stat.S_ISDIR(st.st_mode):
                return None, None
        else:
            if not stat.S_ISREG(st.st_mode):
                return None, "non-regular file at log path: %s" % rel_str
    try:
        resolved = cur.resolve(strict=True)
    except OSError as e:
        return None, "unresolvable workspace path %s: %s" % ("/".join(parts), e)
    if not resolved.is_relative_to(root_real):
        return None, "workspace path escapes project root: %s" % ("/".join(parts))
    return resolved, None


def is_safe_folder_id(ident, prefix):
    if not isinstance(ident, str) or not ident.startswith(prefix):
        return False
    if ident in (".", "..") or ".." in ident or UNSAFE_FOLDER_RE.search(ident):
        return False
    return len(ident) > len(prefix)


def is_safe_ideo_id(ident):
    if not isinstance(ident, str):
        return False
    parts = ident.split("/")
    if len(parts) == 1:
        return is_safe_folder_id(parts[0], "ideo-")
    return len(parts) == 2 and is_safe_folder_id(parts[0], "sprint-") and is_safe_folder_id(parts[1], "ideo-")


def _git_branches(root):
    raw = git_raw(root, "for-each-ref", "--sort=refname", "--format=%(refname)%09%(objectname)%00", "refs/heads")
    if not raw:
        return []
    out = []
    for rec in raw.split(b"\0"):
        rec = rec.lstrip(b"\r\n")
        if not rec or b"\t" not in rec:
            continue
        raw_ref, raw_sha = rec.split(b"\t", 1)
        try:
            full_ref = raw_ref.decode("utf-8")
            sha = raw_sha.decode("ascii").strip()
        except UnicodeDecodeError:
            continue
        if not full_ref.startswith("refs/heads/") or not re.fullmatch(r"[0-9a-f]{40}", sha):
            continue
        branch = full_ref[len("refs/heads/"):]
        if branch:
            out.append((branch, sha))
    return out


def discover(root, security_errors=None):
    """Open Sprint and IDEO logs: in the working copy, else on a branch (newest commit wins; ties break lexicographically).
    Ignores legacy uncleaned archive folders and legacy scrum/design-*/."""
    root = pathlib.Path(root)
    found = {}
    blocked = set()
    scrum_list_failed = False
    failed_nested_sprints = set()
    scrum_dir, err = inspect_workspace_path(root, "scrum", expect_dir=True)
    if err:
        if security_errors is not None:
            security_errors.append(err)
        return found
    if scrum_dir is not None:
        try:
            entries = sorted(os.listdir(scrum_dir))
        except OSError as e:
            entries = []
            scrum_list_failed = True
            if security_errors is not None:
                security_errors.append("unreadable workspace directory scrum: %s" % e)
        for entry in entries:
            if entry in ("sprint", LEGACY_DOCS_DIR):
                continue
            kind = "sprint" if entry.startswith("sprint-") else "ideo" if entry.startswith("ideo-") else ""
            if not kind or not is_safe_folder_id(entry, kind + "-"):
                continue
            sub_dir, sub_err = inspect_workspace_path(root, ("scrum", entry), expect_dir=True)
            if sub_err:
                blocked.add((kind, entry))
                if security_errors is not None:
                    security_errors.append(sub_err)
                continue
            if sub_dir is None:
                continue
            log_name = LOG_FILES[kind]
            log_file, file_err = inspect_workspace_path(root, ("scrum", entry, log_name), expect_dir=False)
            if file_err:
                blocked.add((kind, entry))
                if security_errors is not None:
                    security_errors.append(file_err)
                continue
            if log_file is not None:
                rel = "scrum/%s/%s" % (entry, log_name)
                found[(kind, entry)] = {"path": rel, "source": "working copy", "commit": ""}
            if kind == "sprint":
                try:
                    nested_entries = sorted(os.listdir(sub_dir))
                except OSError as e:
                    nested_entries = []
                    failed_nested_sprints.add(entry)
                    if security_errors is not None:
                        security_errors.append("unreadable workspace directory scrum/%s: %s" % (entry, e))
                for nested in nested_entries:
                    if not is_safe_folder_id(nested, "ideo-"):
                        continue
                    nested_dir, nested_err = inspect_workspace_path(root, ("scrum", entry, nested), expect_dir=True)
                    if nested_err:
                        blocked.add(("ideo", "%s/%s" % (entry, nested)))
                        if security_errors is not None:
                            security_errors.append(nested_err)
                        continue
                    if nested_dir is None:
                        continue
                    nested_file, nested_file_err = inspect_workspace_path(
                        root, ("scrum", entry, nested, "IdeoBacklog.md"), expect_dir=False
                    )
                    if nested_file_err:
                        blocked.add(("ideo", "%s/%s" % (entry, nested)))
                        if security_errors is not None:
                            security_errors.append(nested_file_err)
                        continue
                    if nested_file is not None:
                        nested_id = "%s/%s" % (entry, nested)
                        found[("ideo", nested_id)] = {
                            "path": "scrum/%s/%s/IdeoBacklog.md" % (entry, nested),
                            "source": "working copy",
                            "commit": "",
                        }
    if (root / ".git").exists():
        best = {}
        for branch, sha in _git_branches(root):
            stamp = int((git(root, "log", "-1", "--format=%ct", sha) or "0").strip() or 0)
            tree_raw = git_raw(root, "ls-tree", "-r", "--name-only", "-z", sha, "--", "scrum")
            for raw_entry in (tree_raw or b"").split(b"\0"):
                if not raw_entry:
                    continue
                try:
                    rel = raw_entry.decode("utf-8")
                except UnicodeDecodeError:
                    continue
                for kind, pat in PATHS.items():
                    m = pat.match(rel)
                    ident = m.group(1) if m else ""
                    safe = is_safe_ideo_id(ident) if kind == "ideo" else is_safe_folder_id(ident, "sprint-")
                    if m and safe:
                        key = (kind, ident)
                        if key in found or key in blocked:
                            continue
                        if scrum_list_failed or (
                            kind == "ideo" and "/" in ident and ident.split("/", 1)[0] in failed_nested_sprints
                        ):
                            continue
                        if key not in best or stamp > best[key][0] or (stamp == best[key][0] and branch < best[key][1]):
                            best[key] = (stamp, branch, sha, rel)
        for key, (stamp, branch, sha, rel) in best.items():
            found[key] = {"path": rel, "source": "branch %s @ %s" % (branch, sha[:7]), "commit": sha}
    return found


def read_log(root, path, source, commit=""):
    root = pathlib.Path(root)
    if source == "working copy":
        safe_p, err = inspect_workspace_path(root, path, expect_dir=False)
        if safe_p is None or err is not None:
            return None
        return norm_nl(safe_p.read_text(encoding="utf-8"))
    rev = commit if re.fullmatch(r"[0-9a-f]{40}", commit or "") else ""
    if not rev:
        m = re.match(r"^branch (\S+) @ ([0-9a-f]{7,40})$", source or "")
        if m:
            rev = m.group(2)
    if rev:
        raw = git_raw(root, "show", "%s:%s" % (rev, path))
        if raw is None:
            return None
        try:
            return norm_nl(raw.decode("utf-8"))
        except UnicodeDecodeError:
            return None
    return None


def find_product_log(root, security_errors=None):
    """(text, source, commit) of the product log: from the working copy when present, else from the newest branch holding it."""
    root = pathlib.Path(root)
    _, scrum_err = inspect_workspace_path(root, "scrum", expect_dir=True)
    if scrum_err:
        if security_errors is not None:
            security_errors.append(scrum_err)
        return None, None, ""
    in_copy, err = inspect_workspace_path(root, PRODUCT_LOG, expect_dir=False)
    if err:
        if security_errors is not None:
            security_errors.append(err)
        return None, None, ""
    if in_copy is not None:
        return norm_nl(in_copy.read_text(encoding="utf-8")), "working copy", ""
    if (root / ".git").exists():
        best = None
        want_bytes = PRODUCT_LOG.encode("utf-8")
        for branch, sha in _git_branches(root):
            tree_raw = git_raw(root, "ls-tree", "--name-only", "-z", sha, "--", PRODUCT_LOG)
            if want_bytes not in (tree_raw or b"").split(b"\0"):
                continue
            stamp = int((git(root, "log", "-1", "--format=%ct", sha) or "0").strip() or 0)
            if best is None or stamp > best[0] or (stamp == best[0] and branch < best[1]):
                best = (stamp, branch, sha)
        if best:
            source = "branch %s @ %s" % (best[1], best[2][:7])
            return read_log(root, PRODUCT_LOG, source, commit=best[2]), source, best[2]
    return None, None, ""
