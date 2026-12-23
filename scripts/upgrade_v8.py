#!/usr/bin/env python3
"""DevFlow v7.x or v8.x -> the tag, the file part (UPGRADING.md): stdlib only, no model, all or nothing. From v7.x
it deletes only what CATEGORIES name; from v8.x only the git hooks it breaks, and updates DevFlow's own files. It
never touches product code or tests (PROTECTED). In the project's root:
    git show <tag>:scripts/upgrade_v8.py | python3 - [<tag>]   check, branch, (v7.x: delete,) take the tag's files,
                                                                commit
    python3 scripts/upgrade_v8.py --check                       what is left: old-process terms, product paths changed
First it checks everything and, if anything is wrong, lists every problem with its command and changes nothing. A step
that fails after that (a hook refusing the commit, Ctrl-C, SIGTERM) undoes the run's own changes. Run on the branch an
attempt cut short left (upgrade/v8.*, no commit; v8.0.1's in the field), it undoes that attempt, keeping its working
tree under refs/devflow/, and prints the one next command.
Exit: 0 done, nothing to do, an attempt undone, or the check is clean · 1 refused, undone, or the check found
something."""
import ast
import fnmatch
import hashlib
import io
import json
import os
import re
import shlex
import signal
import subprocess
import sys
import tarfile
import tempfile
import time
from pathlib import Path

VERSION, CHECKLIST = "v8.0.2", "UPGRADE-v8.0.md"          # the tag when none is given; the SessionStart hook's file
URL = "https://github.com/SADCAIVibe/DevFlow.git"
TAG, BRANCH, SUBJECT = VERSION, "", ""                      # set by main()
STOPS = {signal.SIGINT, signal.SIGTERM, getattr(signal, "SIGHUP", signal.SIGTERM)}
DROP: list[str] = []                                        # --drop-hook <path>: the owner's word that a hook goes
HOOK_NAMES = frozenset((  # git's own hook names (githooks(5)): any other file in a hooks folder is not a hook
    "applypatch-msg pre-applypatch post-applypatch pre-commit pre-merge-commit prepare-commit-msg commit-msg "
    "post-commit pre-rebase post-checkout post-merge pre-push pre-receive update proc-receive post-receive post-update "
    "reference-transaction push-to-checkout pre-auto-gc post-rewrite sendemail-validate fsmonitor-watchman "
    "p4-changelist p4-prepare-changelist p4-post-changelist p4-pre-submit post-index-change").split())
NEXT = "Next: quit Claude Code, start it again in this folder, and say: v8.0'a geç"
NEXT8 = "Next: no restart needed -- in Claude Code, say: UPGRADE-v8.0.md'yi uygula"
PROTECTED = ("src/", "tests/", "lib/", "test/", "app/")
HOOKS = "git hooks the upgrade breaks"
CATEGORIES = [  # (what, globs from the root; `.git/` ones from the git directory). `*` spans directories.
    ("v7.x scripts", ["scripts/" + s for s in (
        "bootstrap-check.sh brief_fields.py check_fast.py check_records.py ci_diff.py ci_liveness.py closure_check.py "
        "coverage_floor.py deploy_gate.py deps_accept.py doctor.py gate_stamp.py git_hooks.py net_cache.py "
        "owner_bundle.py post_edit_scope.py pr_check.py provenance_check.py review_need.py run_check.py "
        "session_check.py shell_dialect_check.sh slopsquat_check.py wave_check.py").split()]),
    ("v7.x skills and hooks", [f".claude/skills/{s}/*" for s in ("close-wave", "plan-milestone", "writing-a-control")]
     + [".claude/hooks/guard_pin.py"]),
    ("v7.x conformance suite", ["conformance/*"]),
    ("v7.x templates and documents", [f"docs/{d}.md" for d in ("autonomy-protocol", "closure-checklist",
     "plan.template", "closure-report.template", "fixpack.template", "wave-checklist.template")]
     + ["pipeline-schema.html", "INSTALL-MANIFEST.md"]),
    ("process log", ["docs/process-log.md"]),
    ("ledgers", ["docs/warnings.ledger.md", "docs/control-events.csv"]),
    ("watchlist", ["docs/watchlist.md"]),
    ("closure reports and fixpacks", ["docs/closure-report-*.md", "docs/fixpack-*.md"]),
    ("wave and milestone plans and checklists", ["docs/plans/m[0-9<{]*.md", "docs/plans/run-*.md",
     "docs/plans/assumptions-*.md", "docs/wave-checklist-*.md"]),
    ("review verdicts", ["docs/reviews/*-tester.md", "docs/reviews/*-security.md", "docs/reviews/*-review.md"]),
    ("adoption audit", ["docs/adoption-audit.md"]),
    ("allow files and skip budget", [f".{a}-allow" for a in ("language", "path-refs", "placeholder", "skill-refs")]
     + [".deps-accept", "docs/skip-budget.txt"]),
    ("install lock and record lists", [".install-lock", ".governed-records", ".governed-records-exempt"]),
    ("old marks under .gp/", [".gp/*"]),
    ("gate stamps and session marks under .git/", [".git/devflow-gate-ok*", ".git/devflow-sessions/*"]),
    (HOOKS, []),                               # by the hook rule, not a glob (hooks())
]
# A hook read as shell (shell()): a command word is a line's first word or one after a separator, past these words and
# any VAR=value; a case pattern (`make)`) is none.
STAY = {"then", "do", "else", "elif", "if", "while", "until", "!", "{", "}", "fi", "done", "esac", "time", "exec",
        "command", "env", "nohup", "xargs", "sudo"}
SEPARATORS = {";", "&&", "||", "|", "|&", "&", "(", ")", ";;", ";&", ";;&"}
CLEAN = "check: clean -- no old-process term, no product path changed"
KEEP = {".gp/installed"}                      # v8.0's `make install` rewrites it
TAKE = (".claude/settings.json", ".claude/hooks/bash_guard.py", ".claude/statusline.py", ".claude/skills/",
        ".claude/agents/", ".codex/hooks.json", ".githooks/pre-push", ".agents/rules/", "scripts/", "Makefile",
        "INSTALL.md", "UPGRADING.md", "permission-matrix.md", "Project_Implementation_Prompt.md", ".devflow-version",
        *(f"docs/{d}.md" for d in ("owner-actions", "subagents", "security-baseline", "branch-protection",
          "tool-suitability", "project-brief.template", "run.template", "release.template",
          "license-review.template", "adoption-audit.template")))
SEED = ("docs/later.md", "docs/security-invariants.md", "docs/deliverables-plan.md", "docs/refusals.md")
# Every copy DevFlow shipped of each file the upgrade overwrites (tools/shipped_blobs.py), read from the tag and never
# installed: a file whose bytes are none of them is a DevFlow file the project had changed.
SHIPPED_LIST = "scripts/upgrade_v8.shipped"
# The old process's words. A fresh v8.0 install has none; v8.0's own "no process log" sentences are not hits.
TERMS = re.compile(r"(?i)(?<!no )process[- ]log|warnings[ .]ledger|(?<!no )\bledgers\b|control[- ]events|watchlist"
                   r"|closure[-_ ](?:report|checklist|check)|close[-_ ]wave|plan[-_ ]milestone|wave[-_ ]check"
                   r"|\bmilestones?\b|(?<!per-)\bwaves?\b(?! through)|heavy mode|light mode|heavy/light|working mode"
                   r"|review[-_ ]need|(?<!no )deploy[-_ ](?:gate|check)|devflow-gate-ok|gate[-_ ]stamp|\bgate-ok\b"
                   r"|\bfalsif(?:y|ied|ication)|bootstrap-check|session[-_]check|check[-_]records|governed-records"
                   r"|skip[-_ ]budget|fixpack|autonomy-protocol|brief_fields|slopsquat|owner[-_ ]bundle"
                   r"|ci[-_]liveness|guard[-_ ]pin|findings-check|closing-keywords|install-check|install-lock"
                   r"|INSTALL-MANIFEST|pipeline-schema|post_edit_scope|doctor\.py|make doctor|\bci[-_]diff\b"
                   r"|run[-_]check|pr_check|provenance_check|coverage_floor|shell[-_]dialect|net_cache|git_hooks\.py"
                   r"|check_fast\.py|deps[-_]accept|\.(?:language|path-refs|placeholder|skill-refs)-allow")
# ci.yml and issue-agent.yml as DevFlow v7.0 ... v8.0 shipped them, each job's `runs-on` left out (fingerprint()): a
# workflow that is one of them is replaced; any other is the project's CI and is kept.
SHIPPED = {"6e61a6d0519fbde1", "edf38d119e815911", "d28d8ddbd5cd3b15", "6e30b5f7decefbe1",       # ci.yml
           "d8902b9f08d88e0d", "fe8b963060b9a310", "ac257b3360639c8c"}                           # issue-agent.yml
# Where the check looks for TERMS: the upgrade's own surfaces -- never product code or the product's documents (PRD,
# architecture, EXPERIENCE, security invariants, decisions), whose words are the product's. scripts/ is left out: what
# DevFlow ships there is v8.0's copy, and the rest is the project's.
SURFACES = tuple(t for t in TAKE if t != "scripts/") + (
    "AGENTS.md", "CLAUDE.md", "README.md", "Makefile", "stack.mk", ".github/workflows/", ".claude/", ".agents/", ".codex/",
    ".githooks/", "docs/project-brief.md", "docs/later.md", "docs/owner-actions.md")
EXEMPT = {"docs/decisions.md", "UPGRADING.md", "scripts/upgrade_v8.py", CHECKLIST}
OWN = TAKE + ("docs/", ".github/", ".gp/", "conformance/", "README.md", "AGENTS.md", "CLAUDE.md", "stack.mk", CHECKLIST,
             "pyproject.toml", ".devflow-stack", ".gitignore", ".gitattributes", ".gitleaks.toml")


def call(args: tuple[str, ...], **kw) -> subprocess.CompletedProcess:
    """git, run to its end: a stop signal waits for it (a git killed half way leaves .git/index.lock and a tree half
    written) -- but not for the commit, whose hooks may take long and hold no lock."""
    hold = hasattr(signal, "pthread_sigmask") and args[0] != "commit"
    old = signal.pthread_sigmask(signal.SIG_BLOCK, STOPS) if hold else None
    try:
        return subprocess.run(["git", *args], capture_output=True, **kw)
    finally:
        if hold:
            signal.pthread_sigmask(signal.SIG_SETMASK, old)


def git(*args: str, check: bool = True, raw: bool = False, env: dict | None = None, data: bytes | None = None):
    r = call(args, env=env, **({"input": data} if data is not None else {"stdin": subprocess.DEVNULL}))
    if check and r.returncode:
        said = (r.stderr + r.stdout).decode("utf-8", "replace").strip()
        shown = " ".join(args) if len(" ".join(args)) < 80 else " ".join(args)[:76] + " ..."
        sys.exit(f"upgrade REFUSED: git {shown} failed:\n{said}")
    return r.stdout if raw else r.stdout.decode("utf-8", "replace").strip()


def ok(*args: str) -> bool:
    return call(args, stdin=subprocess.DEVNULL).returncode == 0


def lines(*args: str) -> list[str]:
    return [x for x in git(*args, raw=True).decode("utf-8", "replace").split("\0") if x]


def read(path: str) -> str:
    """A file's text, any bytes kept as they are (a cp1254 note in it is written back unchanged)."""
    return Path(path).read_text(encoding="utf-8", errors="surrogateescape") if os.path.isfile(path) else ""


def committed(path: str) -> str:
    """The file as the last commit has it -- the project before the upgrade, also while a run cut short is finished."""
    return git("show", f"HEAD:{path}", check=False)


def gitdirs() -> set[Path]:
    return {Path(git("rev-parse", d)).resolve() for d in ("--git-dir", "--git-common-dir")}


def version() -> str:
    """The project's DevFlow version as its last commit has it: `.devflow-version` (the commit's only -- a run cut
    short has already written the tag's), else `.gp/installed`, else `v7` for an AGENTS.md that says DevFlow v7 or a
    commit that tracks a v7.x script."""
    for path, rx, text in ((".devflow-version", r"\A\s*(v\d+(?:\.\d+)*)\s*\Z", committed),
                           (".gp/installed", r"(?m)^gp_version: (v\d+(?:\.\d+)*)", lambda p: committed(p) or read(p))):
        if m := re.search(rx, text(path)):
            return m[1]
    if "DevFlow v7." in (committed("AGENTS.md") or read("AGENTS.md")):
        return "v7"
    v7 = set(CATEGORIES[0][1])                   # a fresh clone of a project whose .gp/ is ignored: its v7.x scripts
    return "v7" if v7 & set(lines("ls-tree", "-r", "-z", "--name-only", "HEAD", "--", "scripts")) else ""


def key(v: str) -> tuple:
    return (tuple(int(x) for x in v[1:].split(".")) + (0, 0))[:3]


def untag(*tags: str) -> list[str]:
    """Delete the tags a line fetched only to read DevFlow's files -- `tags`: this line's, v8.0's line's, an undone
    attempt's -- when each is DevFlow's (it holds this script and is on none of the project's branches), never one of
    the project's. Returns those deleted."""
    gone = []
    for t in dict.fromkeys(tags):
        if git("rev-parse", "-q", "--verify", f"refs/tags/{t}:scripts/upgrade_v8.py", check=False) \
                and not git("branch", "-a", "--contains", f"refs/tags/{t}", check=False) and ok("tag", "-d", t):
            gone.append(t)
    return gone


def shell(text: str) -> tuple[list[list[str]], set[str]]:
    """A hook read as shell, comments and heredoc bodies left out: its simple commands (a command word and the words
    after it, up to a separator), and the words of its case patterns. Lines are joined while a quote or a trailing
    backslash is open; a quote open to the end ends the reading."""
    ls, cmds, patterns = text.splitlines(), [], set()
    i, heredocs, depth, pattern, want_in = 0, [], 0, False, False
    while i < len(ls):
        if heredocs:
            word, tabs = heredocs[0]
            if (ls[i].lstrip("\t") if tabs else ls[i]) == word:
                heredocs.pop(0)
            i += 1
            continue
        for j in range(i, len(ls)):
            lex = shlex.shlex("\n".join(ls[i:j + 1]), posix=True, punctuation_chars=True)
            lex.commenters, lex.whitespace_split = "#", True
            try:
                toks = [t for t in lex if t.strip()]
                break
            except ValueError:
                continue
        else:
            break
        i, pos, cur = j + 1, True, None
        for k, t in enumerate(toks):
            if t == "<<" and k + 1 < len(toks):
                heredocs.append((toks[k + 1][1:], True) if toks[k + 1].startswith("-") else (toks[k + 1], False))
            if pattern:                          # a case pattern, up to its `)`
                if t == "esac":
                    pattern, depth = False, depth - 1
                elif t == ")":
                    pattern, pos = False, True
                elif t not in ("|", "("):
                    patterns.add(t)
            elif want_in and t == "in":
                want_in, pattern = False, True
            elif t in SEPARATORS:
                pos, pattern, cur = True, depth > 0 and t in (";;", ";&", ";;&"), None
            elif pos and not (t in STAY or re.fullmatch(r"\w+=.*", t, re.S)):
                cur, pos = [t.lstrip("`")], False
                cmds.append(cur)
                if t == "case":
                    depth, want_in = depth + 1, True
            elif cur is not None:
                cur.append(t)
    return cmds, patterns


def script(word: str) -> str:
    """A word as the path it runs from the root: `./x`, `$ROOT/x`, `${ROOT}/x`, `$(git rev-parse ...)/x` and
    `<root>/x` as `x`."""
    word = re.sub(r"^(?:\$\{?\w+\}?|\$\([^)]*\))/", "", word.strip("`"))
    root = os.path.realpath(os.getcwd()) + "/"
    return word[len(root):] if word.startswith(root) else word.removeprefix("./")


def runs(cmd: list, gone: set[str], removed_: set[str], guards: set[str]) -> set[str]:
    """What one command (its words; None for a word known only at run time) runs that the upgrade removes: a deleted
    script as the command, or after an interpreter or `.`/`source`; `make` with a removed target among its
    arguments -- a variable one by the targets a case statement allows (`guards`)."""
    out, w0 = set(), cmd[0] or ""
    if script(w0) in gone:
        out.add(script(w0))
    if re.fullmatch(r"(?:.*/)?(?:python[\d.]*|sh|bash|zsh|dash|ksh|node|ruby|perl)|\.|source", w0):
        args = iter(cmd[1:])
        for a in args:
            if a is None or a == "-c":
                break
            if a == "-m":
                mod = next(args, None) or ""
                out |= {p for p in gone if p == mod.replace(".", "/") + ".py"}
                break
            if not a.startswith("-"):
                out |= {script(a)} & gone
                break
    if w0 == "make" or w0.endswith("/make"):
        args, skip = cmd[1:], False
        for k, a in enumerate(args):
            if skip:
                skip = False
            elif a is None or "$" in a or "`" in a:
                out |= {f"make {t}" for t in removed_ & guards}
            elif a in ("-C", "-f", "-I", "-j", "-l", "-o", "-W", "--directory", "--file", "--makefile", "-e") \
                    or re.fullmatch(r"\d*[<>]+&?", a):
                skip = a != "-e"
            elif not a.startswith("-") and not re.fullmatch(r"\w+=.*", a, re.S) and a in removed_:
                out.add(f"make {a}")
    return out


PY_CALLS = {"run", "call", "check_call", "check_output", "Popen", "system", "popen", "getoutput", "getstatusoutput"} \
    | {f"{e}{s}" for e in ("exec", "spawn") for s in ("v", "ve", "vp", "vpe", "l", "le", "lp", "lpe")}


def py_commands(text: str) -> list[list]:
    """A Python hook's commands: each subprocess or os call's arguments as words -- a string literal split as a shell
    line, an f-string's literal words; None for a word known only at run time."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return []
    out = []
    for node in ast.walk(tree):
        f = node.func if isinstance(node, ast.Call) else None
        if (f.attr if isinstance(f, ast.Attribute) else f.id if isinstance(f, ast.Name) else "") not in PY_CALLS:
            continue
        words: list = []
        for a in [*node.args, *(k.value for k in node.keywords if k.arg == "args")]:
            for e in a.elts if isinstance(a, (ast.List, ast.Tuple)) else [a]:
                if isinstance(e, ast.Constant) and isinstance(e.value, str):
                    words += e.value.split() if e is a else [e.value]
                elif isinstance(e, ast.JoinedStr):
                    s = "".join(v.value if isinstance(v, ast.Constant) else "\0" for v in e.values)
                    words += [None if "\0" in w else w for w in s.split()]
                else:
                    words.append(None)
        out.append(words)
    return out


def breaks(text: str, gone: set[str], removed_: set[str]) -> list[str]:
    """The hook rule: what a hook RUNS that the upgrade removes -- a deleted script, `make` with a removed target.
    A shell hook is read as shell; a Python one (its #! names python) by its subprocess and os calls' words. A word
    in an echo, a print or a comment is no call. Empty: the upgrade does not break it, or the rule cannot tell (a hook
    in another language, a target known only at run time): the hook stays and runs at the upgrade's commit."""
    first, out = text.split("\n", 1)[0], set()
    if first.startswith("#!") and "python" in first:
        for words in py_commands(text):
            out |= {script(w) for w in words if w and script(w) in gone}
            out |= {x for k, w in enumerate(words) if w and (w == "make" or w.endswith("/make"))
                    for x in runs(words[k:], set(), removed_, set())}
    elif not first.startswith("#!") or re.search(r"\b(?:sh|bash|zsh|dash|ksh)\b", first):
        cmds, guards = shell(text)
        for cmd in cmds:
            out |= runs(cmd, gone, removed_, guards)
    return sorted(out)


def targets(text: str) -> set[str]:
    """A Makefile's targets: the plain words before each rule's colon."""
    return {t for m in re.finditer(r"(?m)^([^\s#:=][^:=#\n]*?)[ \t]*::?(?!=)", text) for t in m[1].split()
            if re.fullmatch(r"[\w-][\w.-]*", t)}


def removed(tag: str) -> set[str]:
    """The targets the project's Makefile defines that neither the tag's Makefile nor stack.mk does."""
    new = git("show", f"{tag}:Makefile", check=False)
    return targets(committed("Makefile")) - targets(new) - targets(committed("stack.mk") or read("stack.mk")) \
        if new else set()


def hooks(gone: set[str], tag: str) -> list[tuple[str, list[str], bool]]:
    """The hook rule: each hook (a file named as git names its hooks) in the folder git runs hooks from and in
    .githooks/ (not the tag's own) that the upgrade breaks -- (its path, relative to the root when it is under it;
    what it runs; whether it is the project's or its git directory's and not under a protected folder: one the run
    may delete)."""
    root, out = Path.cwd().resolve(), []
    own, gone_targets = {root / p for p in tag_hooks()}, removed(tag)
    for d in dict.fromkeys(x.resolve() for x in (hooks_dir(), Path(".githooks"))):
        for f in sorted(d.iterdir()) if d.is_dir() else []:
            if f.is_file() and f.name in HOOK_NAMES and f not in own and (
                    calls := breaks(read(str(f)), gone, gone_targets)):
                shown = f.relative_to(root).as_posix() if f.is_relative_to(root) else str(f)
                out.append((shown, calls, any(f.is_relative_to(x) for x in (root, *gitdirs()))
                            and not shown.startswith(PROTECTED)))
    return out


def tag_hooks() -> set[str]:
    """The tag's own `.githooks/` files (DevFlow's pre-push): replaced, never deleted."""
    if git("rev-parse", "-q", "--verify", f"refs/tags/{TAG}", check=False):
        return set(lines("ls-tree", "-r", "-z", "--name-only", TAG, "--", ".githooks"))
    return {t for t in TAKE if t.startswith(".githooks/")}


def hooks_dir() -> Path:
    """The directory git runs hooks from: core.hooksPath against the root, else the git directory's hooks/."""
    hp = git("config", "--path", "--get", "core.hooksPath", check=False)
    return Path(os.path.abspath(hp or git("rev-parse", "--git-path", "hooks")))


def default_branch() -> str:
    head = git("symbolic-ref", "-q", "--short", "refs/remotes/origin/HEAD", check=False)
    return head.split("/", 1)[1] if "/" in head else next(
        (b for b in ("main", "master") if git("rev-parse", "-q", "--verify", f"refs/heads/{b}", check=False)), "")


def doomed(only: tuple[str, ...] = ()) -> dict[str, list[str]]:
    """Every file the known sets match, per category (`only` those): tracked or not; `.git/` ones as `.git/<name>`.
    The hooks: those inside the project or its git directory that the upgrade breaks (hooks())."""
    tracked, out = set(lines("ls-files", "-z")), {}
    for what, globs in (c for c in CATEGORIES if not only or c[0] in only):
        found = set()
        for g in globs:
            if g.startswith(".git/"):
                found |= {".git/" + p.relative_to(d).as_posix() for d in gitdirs() for p in d.glob(g[5:])
                          if p.is_file()}
            elif "*" not in g:
                found |= {g} if g in tracked or os.path.isfile(g) else set()
            else:                               # tracked, and untracked under the glob's own directory
                found |= {t for t in tracked if fnmatch.fnmatchcase(t, g)} | {p for d, _, fs in os.walk(
                    g[:g.index("*")].rpartition("/")[0]) for f in fs if fnmatch.fnmatchcase(p := f"{d}/{f}", g)}
        out[what] = sorted(found - KEEP)
    if HOOKS in out:
        out[HOOKS] = [p for p, _, mine in hooks(gone_paths(out), TAG) if mine]
        out[HOOKS] += [p for p in DROP if p not in out[HOOKS]]
    return out


def gone_paths(gone: dict[str, list[str]]) -> set[str]:
    return {p for what, ps in gone.items() if what != HOOKS for p in ps if not p.startswith(".git/")}


class Journal:
    """What the run wrote or deleted, to undo it: each path's bytes and mode before its first change (None: it was
    not there), and the directories it made."""
    def __init__(self):
        self.files: dict[str, tuple | None] = {}
        self.dirs: list[str] = []

    def save(self, path) -> None:
        p = os.path.abspath(path)
        if p in self.files:
            return
        if os.path.islink(p):                    # the run replaces the link, never writes through it
            self.files[p] = ("link", os.readlink(p), 0)
        elif os.path.isfile(p):
            self.files[p] = ("file", Path(p).read_bytes(), os.stat(p).st_mode & 0o7777)
        else:
            self.files[p] = None

    def mkdir(self, d) -> None:
        d, made = os.path.abspath(d), []
        while not os.path.isdir(d):
            made.append(d)
            d = os.path.dirname(d)
        self.dirs += made
        for m in reversed(made):
            os.mkdir(m)


JOURNAL = Journal()


def splice_agents(ours: str, theirs: str) -> str:
    """v8.0's AGENTS.md with the project's text from `## 1.` up to its universal part (`<!-- ═` or `## 3.`)."""
    def span(t: str):
        i = t.find("\n## 1.")
        ends = [k for k in (t.find("\n<!-- ═", i), t.find("\n## 3.", i)) if k > i]
        return (i, min(ends)) if i >= 0 and ends else None
    a, b = span(ours), span(theirs)
    return theirs if not (a and b) else theirs[:b[0]] + ours[a[0]:a[1]] + theirs[b[1]:]


def runs_on(text: str) -> dict:
    """{job id: (line, line count, indent, lines)} of each job's `runs-on:` -- the key and its deeper lines."""
    out, job, in_jobs, ls = {}, None, False, text.splitlines(keepends=True)
    for k, line in enumerate(ls):
        if re.match(r"[^\s#]", line):
            in_jobs, job = line.startswith("jobs:"), None
        elif in_jobs and (m := re.match(r"  ([\w-]+):\s*$", line)):
            job = m[1]
        elif in_jobs and job and job not in out and (m := re.match(r"( +)runs-on:", line)):
            n = 1
            while k + n < len(ls) and ls[k + n].strip() and len(ls[k + n]) - len(ls[k + n].lstrip()) > len(m[1]):
                n += 1
            out[job] = (k, n, len(m[1]), ls[k:k + n])
    return out


def fingerprint(text: str) -> str:
    """A workflow's text without its jobs' `runs-on` (the runner is the project's either way), hashed."""
    ls = text.replace("\r\n", "\n").splitlines(keepends=True)
    for k, n, _, _ in sorted(runs_on("".join(ls)).values(), reverse=True):
        del ls[k:k + n]
    return hashlib.sha256("".join(ls).encode("utf-8", "surrogateescape")).hexdigest()[:16]


def keep_runs_on(ours: str, theirs: str) -> str:
    """v8.0's workflow with each job's `runs-on` as the project had it (a job it lacks: the project's first)."""
    mine, ls = runs_on(ours), theirs.splitlines(keepends=True)
    for _job, (k, n, ind, _) in sorted(runs_on(theirs).items(), key=lambda x: -x[1][0]) if mine else []:
        _, _, my_ind, block = mine.get(_job, next(iter(mine.values())))
        ls[k:k + n] = [" " * ind + x[my_ind:] for x in block]
    return "".join(ls)


def at_head(path: str) -> str:
    return git("show", f"HEAD:{path}", check=False, raw=True).decode("utf-8", "surrogateescape")


def shipped_key(p: str, data: bytes) -> str:
    """A file's key in SHIPPED_LIST: its git blob sha1, the first 16 -- a profile's without its `model:` line, which
    the upgrade keeps as the project had it."""
    if p.startswith(".claude/agents/"):
        data = re.sub(rb"(?m)^model:.*\n", b"", data, count=1)
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()[:16]


def overwrites(p: str) -> bool:
    """A DevFlow file the upgrade overwrites with the tag's copy, whatever the project made of it: not AGENTS.md
    (spliced), a workflow (kept when customised), docs/owner-actions.md (a record) or the shipped list."""
    return (p in TAKE or p.startswith(tuple(t for t in TAKE if t.endswith("/")))) and p not in (
        "docs/owner-actions.md", SHIPPED_LIST)


def plan(fresh: bool, tag: str, old=read, had=os.path.exists) -> tuple[dict[str, tuple[bytes, int | None]], list[str],
                                                                       list[str]]:
    """What the upgrade writes, {path: (bytes, mode or None)}, the workflows it keeps, and the DevFlow files the
    project had changed: the tag's own files, a seed only where the project has none, a workflow only where the
    project has DevFlow's own copy of it; AGENTS.md spliced; the session's checklist -- from a v7.x project (`fresh`)
    its session's part, from a v8.x one the short section, each with the files the project had changed -- and
    docs/owner-actions.md, a v8 record, kept. `old`/`had`: the project's files before the run (the working tree; for
    an attempt cut short, its start commit). A changed file: one it overwrites whose committed bytes are no copy the
    tag's SHIPPED_LIST knows, exactly (a line ending counts)."""
    take_, seed = (TAKE, SEED) if fresh else (tuple(t for t in TAKE if t != "docs/owner-actions.md"),
                                              SEED + ("docs/owner-actions.md",))
    every = lines("ls-tree", "-r", "-z", "--name-only", tag)
    flows = [p for p in every if p.startswith(".github/workflows/") and had(p)]
    kept = [p for p in flows if fingerprint(old(p)) not in SHIPPED | {fingerprint(git("show", f"{tag}:{p}"))}]
    # A tag whose script knows no shipped list (v8.0.1's, read by recover()) wrote it as one of its scripts.
    aware = SHIPPED_LIST in git("show", f"{tag}:scripts/upgrade_v8.py", check=False)
    names = [p for p in every if (p != SHIPPED_LIST or not aware) and (p in take_ or p.startswith(tuple(
             t for t in take_ if t.endswith("/"))) or (p in seed and not had(p)) or (p in flows and p not in kept))]
    tar = tarfile.open(fileobj=io.BytesIO(git("archive", "--format=tar", tag, "--", *names, raw=True)))
    out = {}
    for m in (m for m in tar.getmembers() if m.isfile()):
        if m.name not in names or m.name.startswith(PROTECTED):            # the hard stop, under python -O too
            sys.exit(f"upgrade REFUSED: the tag's archive holds {m.name}, which the upgrade never writes")
        data = tar.extractfile(m).read()
        was = old(m.name) if m.name.startswith((".github/workflows/", ".claude/agents/")) else ""
        if was and m.name.startswith(".github/workflows/"):       # never a runner change
            data = keep_runs_on(was, data.decode("utf-8")).encode("utf-8", "surrogateescape")
        elif was and (mm := re.search(r"(?m)^model:.*\n", was)):
            new = re.sub(r"(?m)^model:.*\n", "", data.decode("utf-8"), count=1)       # the project's model stays
            data = re.sub(r"(?m)^(name:.*\n)", lambda x: x[1] + mm[0], new, count=1).encode("utf-8", "surrogateescape")
        out[m.name] = (data, 0o755 if m.mode & 0o111 else 0o644)
    out["AGENTS.md"] = ((splice_agents(old("AGENTS.md"), git("show", f"{tag}:AGENTS.md")) + "\n").encode(
        "utf-8", "surrogateescape"), None)
    shipped: dict[str, set[str]] = {}
    for x in git("show", f"{tag}:{SHIPPED_LIST}", check=False).splitlines() if aware else []:
        if x and not x.startswith("#"):
            shipped.setdefault(x.rpartition(" ")[0], set()).add(x.rpartition(" ")[2])
    head = {e.split("\t", 1)[1]: e.split()[2] for e in lines("ls-tree", "-r", "-z", "HEAD")}
    changed = sorted(p for p, (data, _) in out.items() if shipped and overwrites(p) and p in head
                     and head[p] != hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
                     and (shipped_key(p, git("cat-file", "blob", head[p], raw=True)) if p.startswith(".claude/agents/")
                          else head[p][:16]) not in shipped.get(p, ()))
    part = re.search(r"(?ms)^## %s\n.*?(?=^## |\Z)" % ("The session's part" if fresh else r"From a v8\.x project"),
                     git("show", f"{tag}:UPGRADING.md"))
    start = git("rev-parse", "HEAD")[:12]
    own = ("\n\n## DevFlow files the project had changed\n\nThe upgrade replaced each with "
           f"{tag}'s copy; the command beside it shows the project's own version. Carry over what is still needed, to "
           "v8's copy or `stack.mk`, and list it in the PR body.\n\n"
           + "".join(f"- `{p}`: `git show {start}:{p}`\n" for p in changed)).rstrip() if changed else ""
    out[CHECKLIST] = (("<!-- The upgrade's checklist, from UPGRADING.md. The pull request's last commit deletes this "
                       "file. -->\n\n" + (part[0].rstrip() if part else "") + own + "\n").encode("utf-8"), None)
    return out, kept, changed


def take(fresh: bool) -> tuple[list[str], list[str], list[str]]:
    """plan()'s files written; a link in their place is replaced by a file, never written through. Returns the paths
    written, the workflows kept, and the DevFlow files the project had changed."""
    files, kept, changed = plan(fresh, TAG)
    for name, (data, mode) in files.items():
        path = Path(name)
        JOURNAL.mkdir(path.parent)
        JOURNAL.save(path)
        if path.is_symlink():
            path.unlink()
        path.write_bytes(data)
        if mode is not None:
            path.chmod(mode)
    return list(files), kept, changed


def owners(rel: str) -> bool:
    """A workflow that is not DevFlow's own copy: the owner's, which no session edits."""
    return rel.startswith(".github/workflows/") and (not os.path.isfile(rel) or fingerprint(
        Path(rel).read_text(encoding="utf-8", errors="surrogateescape")) not in SHIPPED)


def upgraded() -> str:
    """The upgrade's commit on this branch, if any."""
    return git("log", "-n1", "--format=%H", "--grep=^Upgrade DevFlow to v8", "HEAD", check=False)


def check() -> int:
    """What is left, two findings: an old-process term in the upgrade's own surfaces, and a product path changed outside
    tests/ (a workflow included; never what the upgrade's own commit deleted). A path under tests/ is information."""
    out, info = [], []
    for rel in (r for r in lines("ls-files", "-z") if r.startswith(SURFACES) and r not in EXEMPT and os.path.isfile(r)
                and not owners(r)):
        try:
            text = Path(rel).read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        ls = text.splitlines()   # AGENTS.md's §1-§2 are the project's own words
        first = next((i for i, x in enumerate(ls) if x.startswith("## 3")), 0) if rel == "AGENTS.md" else 0
        for n, line in enumerate(ls, 1):
            if n > first and (found := sorted({m[0].lower() for m in TERMS.finditer(line)})):
                out.append(f"term  {rel}:{n}: {', '.join(found)}: {line.strip()[:120]}")
    base = git("symbolic-ref", "-q", "--short", "refs/remotes/origin/HEAD", check=False) or next(
        (b for b in ("main", "master") if git("rev-parse", "-q", "--verify", b, check=False)), "")
    changed = set(lines("diff", "--name-only", "--no-renames", "-z", f"{base}...HEAD")) if base else set()
    changed |= {x[3:] for x in lines("status", "--porcelain", "-z", "--no-renames")}
    known = [g for _, globs in CATEGORIES for g in globs]
    start = base and git("merge-base", base, "HEAD", check=False) or "HEAD"
    c = upgraded()
    own = set(lines("diff-tree", "-r", "-z", "--name-only", "--diff-filter=D", f"{c}^", c) if c else [])
    for p in sorted(changed - own):
        if p.startswith(("tests/", "test/")):
            info.append(f"info  {p}: " + ("deleted" if not os.path.lexists(p) else "changed" if ok(
                "cat-file", "-e", f"{start}:{p}") else "added"))
        elif owners(p):
            out.append(f"path  {p}: workflow changed -- the owner's: propose the diff in the PR body, never commit it")
        elif p.startswith(PROTECTED) or not (p.startswith(OWN) or any(fnmatch.fnmatchcase(p, g) for g in known)):
            out.append(f"path  {p}: changed, and outside the upgrade's own files (product code?)")
    print("\n".join(out + info + ([] if out else [CLEAN])))
    return 1 if out else 0


def run_line() -> str:
    return f"git show {TAG}:scripts/upgrade_v8.py | python3 - {TAG}"


def rel(path: Path) -> str:
    p = os.path.relpath(path)
    return path.as_posix() if p.startswith("..") else Path(p).as_posix()


def deletes(p: str, tag: str) -> bool:
    """A deletion `tag`'s upgrade makes: a known set's path, or a hook it breaks as HEAD has the hook; never a
    protected path or one it keeps."""
    if p.startswith(PROTECTED) or p in KEEP:
        return False
    known = [g for _, gs in CATEGORIES for g in gs if not g.startswith(".git/")]
    if any(fnmatch.fnmatchcase(p, g) for g in known):
        return True
    head = {q for q in lines("ls-tree", "-r", "-z", "--name-only", "HEAD") if any(fnmatch.fnmatchcase(q, g)
                                                                                  for g in known)}
    return os.path.dirname(p) in {".githooks", rel(hooks_dir())} and (
        p in DROP or bool(breaks(at_head(p), head, removed(tag))))


def recover(cur: str) -> int | None:
    """On upgrade/v8.*, an attempt cut short before its commit (v8.0.1's in the field: its commit refused): put the
    project back on the branch the attempt started from, its working tree kept under refs/devflow/, and name the one
    next command. None: the branch holds an upgrade commit -- not an attempt cut short."""
    src = next((m[1] for e in git("reflog", "show", "--format=%gs", "HEAD", check=False).splitlines()
                if (m := re.fullmatch(r"checkout: moving from (.+) to (.+)", e)) and m[2] == cur and m[1] != cur), "")
    if not src:
        if any(s.startswith(f"Upgrade DevFlow to {cur[8:]}:")
               for s in git("log", "--format=%s", "-n", "500").splitlines()):
            return None
        sys.exit(f"upgrade REFUSED: {cur} looks like an upgrade cut short, but git's reflog does not say which branch "
                 "it started from -- nothing changed. Switch to that branch yourself (git switch -f <branch> discards "
                 f"the attempt's changes), then git branch -D {cur}, then run the line again.")
    own = git("log", "--format=%s", f"{src}..{cur}", check=False).splitlines()
    if any(s.startswith("Upgrade DevFlow to v8") for s in own):
        return None
    if not git("rev-parse", "-q", "--verify", f"refs/heads/{src}", check=False) or own:
        sys.exit(f"upgrade REFUSED: {cur} has commits of its own, or the branch it started from ({src}) is gone -- "
                 "nothing changed. Look at it first: git log --oneline " + (f"{src}..{cur}" if own else cur))
    paths = [(x[:2], x[3:]) for x in lines("status", "--porcelain", "-z", "--no-renames", "--untracked-files=all")]
    # What the attempt's own tag writes, as it would have from the start commit: a file the attempt wrote and had not
    # staged yet (a run killed before its `git add`) has these bytes; anything else is the owner's.
    attempt = cur[len("upgrade/"):]
    have = version()
    wrote = plan(have == "v7" or have.startswith("v7."), attempt, at_head,
                 lambda q: ok("cat-file", "-e", f"HEAD:{q}"))[0] if git(
        "rev-parse", "-q", "--verify", f"refs/tags/{attempt}", check=False) else {}

    def its(q: str) -> bool:
        return q in wrote and not os.path.islink(q) and os.path.isfile(q) and Path(q).read_bytes() == wrote[q][0]

    edited = [q for xy, q in paths if (xy[1] not in " ?" or xy == "??" and ok("cat-file", "-e", f"HEAD:{q}"))
              and not its(q)]                    # an edit, or a file HEAD has written again over a staged deletion
    staged = {q: git("show", f":{q}", raw=True, check=False) for xy, q in paths if xy[0] in "AM"}
    outside = [q for xy, q in paths if xy[0] not in " ?" and not (
        xy[0] in "AM" and q in wrote and staged[q] == wrote[q][0] or xy[0] == "D" and deletes(q, attempt))]
    if edited or outside:
        sys.exit(f"upgrade REFUSED: on {cur}, an upgrade cut short, with changes that are not the upgrade's -- nothing "
                 "changed. Commit or move them, then run the line again:" + "".join(
                     f"\n  {q}  ({why})" for why, qs in (
                         ("edited after the attempt", edited),
                         ("staged, not what the attempt's tag writes or deletes", outside)) for q in qs[:20]))
    theirs = [q for xy, q in paths if xy == "??" and not its(q)]          # the owner's untracked files: left alone
    mine = [q for xy, q in paths if xy == "??" and its(q)]                # the attempt's, byte for byte its tag's
    back = sorted(q for xy, q in paths if xy != "??") + mine
    staged = [q for xy, q in paths if xy[0] == "A" and os.path.lexists(q)]       # (all of them the attempt's now)
    index = Path(git("rev-parse", "--git-dir")).resolve() / "devflow-upgrade-backup.index"
    env = dict(os.environ, GIT_INDEX_FILE=str(index))
    try:                                         # the whole working tree, as a commit no branch holds
        git("read-tree", "HEAD", env=env)
        git("add", "-A", env=env)
        if staged:
            git("add", "-f", "--pathspec-from-file=-", "--pathspec-file-nul", env=env, data="\0".join(staged).encode())
        sha = git("commit-tree", git("write-tree", env=env), "-p", "HEAD", "-m",
                  f"DevFlow upgrade: the working tree of {cur}, an attempt cut short, before it was undone", "-m",
                  f"Put back ({len(back)}):\n" + "\n".join(back), env=env)
    finally:
        index.unlink(missing_ok=True)
    ref = f"refs/devflow/upgrade-backup-{time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())}"
    while git("rev-parse", "-q", "--verify", ref, check=False):
        ref += "-1"
    git("update-ref", ref, sha)
    try:
        git("-c", "core.hooksPath=/dev/null", "switch", "-f", "-q", src)
        tracked = set(lines("ls-files", "-z"))
        for q in (q for q in staged + mine if q not in tracked and os.path.lexists(q)):
            os.unlink(q)
            d = os.path.dirname(q)
            while d and os.path.isdir(d) and not os.listdir(d):
                os.rmdir(d)
                d = os.path.dirname(d)
        git("branch", "-D", cur)
    except BaseException as e:
        sys.exit(f"{e.code if isinstance(e, SystemExit) else repr(e)}\nupgrade: the attempt's working tree is kept at "
                 f"{ref} (a file from it: git checkout {ref} -- <path>)")
    tags = untag("v8.0", *([] if attempt == TAG else [attempt]))
    default = default_branch()
    print(f"upgrade: undid {cur}, an upgrade cut short before its commit:\n  back on {src}; the branch {cur} deleted"
          + (f"; DevFlow's tag {', '.join(tags)} deleted" if tags else "")
          + f"\n  put back {len(back)} path(s): {', '.join(back[:10])}" + (" ..." if len(back) > 10 else "")
          + f"\n  its working tree is kept at {ref} (the full list in its message) -- a file from it: "
            f"git checkout {ref} -- <path>"
          + (f"\n  left as they were, untracked (yours): {', '.join(theirs[:10])}" if theirs else ""))
    print("Next: " + ("" if src == default or not default else f"git switch {default} && ") + run_line())
    return 0


def preflight(have: str, fresh: bool) -> tuple[list[tuple[str, str]], list[str], str]:
    """Every reason the run would stop, each with the command that fixes it; the open branches' warning; the stale
    upgrade branch the run may make again (its sha). Reads only."""
    problems, default, cur = dropped(), default_branch(), git("branch", "--show-current")
    if not default:
        problems.append(("no default branch: no origin/HEAD, no main, no master", "git remote set-head origin -a"))
    elif cur != default:
        problems.append((f"on {cur or 'a detached HEAD'}, not on the default branch {default}",
                         f"git switch {default}"))
    if dirty := [x[3:] for x in lines("status", "--porcelain", "-z", "--no-renames")]:
        problems.append((f"uncommitted changes: {', '.join(dirty[:10])}"
                         + (f" and {len(dirty) - 10} more" if len(dirty) > 10 else ""),
                         "git stash push -u -m before-devflow-upgrade   (or commit them)"))
    if not (fresh or have.startswith("v8.")):
        problems.append(("not a DevFlow v7.x or v8.x project (no `gp_version:` in .gp/installed, no .devflow-version) "
                         "-- an older one installs v8.0 fresh", "see INSTALL.md, \"Installing into an existing "
                                                                "repository\""))
    if not git("rev-parse", "-q", "--verify", f"refs/tags/{TAG}", check=False):
        problems.append((f"no tag {TAG} here", f"git fetch -q --no-tags {URL} tag {TAG}"))
    gone = doomed() if fresh else doomed((HOOKS,))
    tracked = set(lines("ls-files", "-z"))
    for f, calls, mine in hooks(gone_paths(gone), TAG):
        if not mine:
            where = f"under {f.split('/')[0]}/, which" if f.startswith(PROTECTED) else "outside the project, so"
            problems.append((f"{f} runs {', '.join(calls)}, which the upgrade removes; it is {where} the upgrade "
                             "leaves it alone", f"edit it, or move it aside: mv {shlex.quote(f)} "
                                            f"{shlex.quote(f + '.before-devflow-v8')}"))
    stale = git("rev-parse", "-q", "--verify", f"refs/heads/{BRANCH}", check=False)
    if stale and not ok("merge-base", "--is-ancestor", stale, "HEAD"):
        problems.append((f"a branch {BRANCH} without the upgrade's commit: it holds commits of its own, look first",
                         f"git branch -D {BRANCH}"))
    warn, seen = [], set()
    doomed_tracked = {p for ps in gone.values() for p in ps if p in tracked}
    for ref, _, sym in (x.partition(" ") for x in git("for-each-ref", "--format=%(refname) %(symref)", "refs/heads",
                                                  "refs/remotes", check=False).splitlines() if x):
        short = ref[11:] if ref.startswith("refs/heads/") else ref[13:].partition("/")[2]
        if sym or not default or short in seen or short in (default, cur, "HEAD") or short.startswith("upgrade/"):
            continue
        seen.add(short)
        if ok("merge-base", "--is-ancestor", ref, default):
            continue
        hits = [p for p in lines("diff", "--name-only", "-z", f"{default}...{ref}") if p in doomed_tracked]
        if hits:
            warn.append(f"  {short}: {hits[0]}" + (f" (+{len(hits) - 1})" if len(hits) > 1 else ""))
    if warn:
        warn = (["upgrade: warning -- open branches change records this upgrade deletes (nothing is blocked):"] + warn
                + [f"  When one of them is merged first, {CHECKLIST}'s merge rule applies: the deletion wins."])
    return problems, warn, stale if stale and not problems else ""


def rollback(start: str, before: str) -> list[str]:
    """Undo the run's own changes: the branch it started on, as it was (the tree was clean: switching back discards only
    the run's tracked changes); every path it wrote or deleted, as it was; the directories it made; its branch."""
    for s in STOPS:
        signal.signal(s, signal.SIG_IGN)
    left = []
    for _ in range(50):                          # a git still at work holds the index lock for a moment
        # a failing post-checkout hook makes git say failed after switching
        if ok("switch", "-f", "-q", start) or git("branch", "--show-current", check=False) == start:
            break
        time.sleep(0.1)
    if (now := git("branch", "--show-current", check=False)) != start:
        left.append(f"still on {now or 'a detached HEAD'}, not {start}")
    tracked = {os.path.abspath(p) for p in lines("ls-files", "-z")}
    for p, was in sorted(JOURNAL.files.items()):
        try:
            if was is None:
                if os.path.lexists(p) and p not in tracked:
                    os.unlink(p)
            elif was[0] == "link":
                if not (os.path.islink(p) and os.readlink(p) == was[1]):
                    if os.path.lexists(p):
                        os.unlink(p)
                    os.symlink(was[1], p)
            else:
                os.makedirs(os.path.dirname(p), exist_ok=True)
                if os.path.islink(p) or not os.path.isfile(p) or Path(p).read_bytes() != was[1]:
                    if os.path.islink(p):
                        os.unlink(p)
                    Path(p).write_bytes(was[1])
                os.chmod(p, was[2])
        except OSError as e:
            left.append(f"{p}: {e}")
    for d in sorted(JOURNAL.dirs, key=len, reverse=True):
        if os.path.isdir(d) and not os.listdir(d):
            os.rmdir(d)
    if git("rev-parse", "-q", "--verify", f"refs/heads/{BRANCH}", check=False) != before:   # as it was at the start
        ok("branch", "-f", BRANCH, before) if before else ok("branch", "-D", BRANCH)
        if git("rev-parse", "-q", "--verify", f"refs/heads/{BRANCH}", check=False) != before:
            left.append(f"the branch {BRANCH} is not as it was" + (f" ({before})" if before else " (none)"))
    return left


def keep_aside(f: Path) -> str:
    """A copy of hook `f`, its mode kept, in .devflow-upgrade/removed-hooks/ (the folder ignores itself), written with
    the run's journal (a rollback takes it away again). Returns its path."""
    d = Path(".devflow-upgrade")
    JOURNAL.mkdir(d / "removed-hooks")
    if not (d / ".gitignore").is_file():
        JOURNAL.save(d / ".gitignore")
        (d / ".gitignore").write_text("*\n", encoding="utf-8")
    to, n = d / "removed-hooks" / f.name, 1
    while to.exists():
        to, n = d / "removed-hooks" / f"{f.name}.{n}", n + 1
    JOURNAL.save(to)
    to.write_bytes(f.read_bytes())
    to.chmod(f.stat().st_mode & 0o7777)
    return rel(to)


def refused_by(trace: Path) -> str:
    """The hook that refused the commit, as git's trace2 events name it, and the one line that drops it with the
    upgrade (the owner's word that it is the old process's); empty when no hook refused."""
    try:
        events = [json.loads(x) for x in trace.read_text(encoding="utf-8").splitlines() if x.strip()]
    except (OSError, ValueError):
        return ""
    sid, names, name = events[0].get("sid") if events else None, {}, ""
    for e in (e for e in events if e.get("sid") == sid):
        if e.get("event") == "child_start" and e.get("child_class") == "hook":
            names[e.get("child_id")] = e.get("hook_name") or Path((e.get("argv") or ["?"])[0]).name
        elif e.get("event") == "child_exit" and e.get("child_id") in names and e.get("code"):
            name = names[e["child_id"]]
            break
    if not name or not (f := hooks_dir() / name).is_file():
        return ""
    root = Path.cwd().resolve()
    f = f.parent.resolve() / f.name
    shown = f.relative_to(root).as_posix() if f.is_relative_to(root) else str(f)
    if not any(f.is_relative_to(x) for x in (root, *gitdirs())) or shown.startswith(PROTECTED):
        return (f"\nupgrade: the hook {shown} refused the commit; it is where the upgrade never touches anything. "
                f"Move it aside, then run the line again:\n    mv {shlex.quote(shown)} "
                f"{shlex.quote(shown + '.before-devflow-v8')}")
    return (f"\nupgrade: the hook {shown} refused the commit. The upgrade deletes a hook only when it runs what the "
            "upgrade removes, and it cannot tell that of this one. If it is the old process's, this line deletes it "
            "with the upgrade:\n    " + run_line() + "".join(f" --drop-hook {shlex.quote(x)}" for x in [*DROP, shown]))


def dropped() -> list[tuple[str, str]]:
    """--drop-hook's paths, each made the form hooks() names it in; a problem for each that is not a hook of the
    project's (a file named as git names a hook, in the folder git runs hooks from or .githooks/, not the tag's)."""
    root, problems, out = Path.cwd().resolve(), [], []
    dirs, own = {hooks_dir().resolve(), (root / ".githooks").resolve()}, {root / p for p in tag_hooks()}
    for p in DROP:
        f = Path(p) if os.path.isabs(p) else root / p
        f = f.parent.resolve() / f.name
        shown = f.relative_to(root).as_posix() if f.is_relative_to(root) else str(f)
        if f.is_file() and f.name in HOOK_NAMES and f.parent in dirs and f not in own and any(
                f.is_relative_to(x) for x in (root, *gitdirs())) and not shown.startswith(PROTECTED):
            out.append(shown)
        else:
            problems.append((f"--drop-hook {p}: not a git hook of this project (a file named as git names a hook, in "
                             f"{rel(hooks_dir())} or .githooks/)", "check the path, then run the line again"))
    DROP[:] = out
    return problems


def stopped(signum, _frame):
    raise SystemExit(f"stopped by {signal.Signals(signum).name}")


def upgrade(have: str, fresh: bool, stale: str) -> int:
    """The file part, all or nothing: any failure -- a git step, the commit refused by a hook, Ctrl-C, SIGTERM -- puts
    the project back as it was."""
    start, before = git("branch", "--show-current"), git("rev-parse", "-q", "--verify", f"refs/heads/{BRANCH}",
                                                                check=False)
    for s in (signal.SIGTERM, getattr(signal, "SIGHUP", signal.SIGTERM)):
        signal.signal(s, stopped)
    fd, name = tempfile.mkstemp(prefix="devflow-upgrade-", suffix=".trace")      # git's own account of the hooks
    os.close(fd)
    trace = Path(name)
    try:
        if stale:
            git("branch", "-D", BRANCH)
        git("-c", "core.hooksPath=/dev/null", "switch", "-q", "-c", BRANCH)   # no hook on a switch
        gone = doomed() if fresh else doomed((HOOKS,))
        known, aside = [g for _, gs in CATEGORIES for g in gs], {}
        tracked = set(lines("ls-files", "-z"))
        for what, p in ((w, p) for w, ps in gone.items() for p in ps):   # the hard stop: nothing else, ever
            if p.startswith(PROTECTED) or not (what == HOOKS or any(fnmatch.fnmatchcase(p, g) for g in known)):
                sys.exit(f"upgrade REFUSED: {p} is no path the upgrade deletes")      # the hard stop, under -O too
            files = [d / p[5:] for d in gitdirs()] if p.startswith(".git/") and what != HOOKS else [Path(p)]
            for f in files:
                JOURNAL.save(f)
            if what == HOOKS and p not in tracked and os.path.isfile(p):
                aside[p] = keep_aside(Path(p))      # a hook only the git directory held: its one copy
            if p in tracked:
                git("rm", "-q", "--", p)
            for f in files:
                f.unlink(missing_ok=True)
        for d in sorted({os.path.dirname(p) for ps in gone.values() for p in ps if not p.startswith((".git/", "/"))},
                        key=len, reverse=True):
            while d and os.path.isdir(d) and not os.listdir(d):
                os.rmdir(d)
                d = os.path.dirname(d)
        written, kept, changed = take(fresh)
        git("add", "-u")
        git("add", "--", *written)
        named = {p: p + (" (--drop-hook)" if p in DROP else "") + (f" (kept aside: {aside[p]})" if p in aside else "")
                 for p in gone.get(HOOKS, [])}
        report = [f"  {what}: {len(ps)}" + (f" ({', '.join(named[p] for p in ps)})" if what == HOOKS and ps else "")
                  for what, ps in gone.items() if fresh or ps]
        if not fresh:
            report.append(f"  nothing{' else' if any(gone.values()) else ''} (from DevFlow {have})")
        report.append(f"  replaced with {TAG}'s copy: DevFlow's own files, AGENTS.md from §3 on"
                      + (", docs/owner-actions.md" if fresh else ""))
        if changed:
            report.append(f"  replaced, the project had changed them: {', '.join(changed)} -- {CHECKLIST} says how to "
                          "see the project's copies")
        if kept:
            report.append(f"  kept (customised): {', '.join(kept)} -- the owner's; the session proposes {TAG}'s as a "
                          "diff")
        git("commit", "-q", "-m", SUBJECT, "-m", "Deleted, by category:\n" + "\n".join(report),
            env=dict(os.environ, GIT_TRACE2_EVENT=str(trace)))
    except BaseException as e:
        why = (e.code if isinstance(e, SystemExit) and isinstance(e.code, str) else "interrupted (Ctrl-C)"
               if isinstance(e, KeyboardInterrupt) else f"{type(e).__name__}: {e}")
        left, hook = rollback(start, before), refused_by(trace)
        way = "" if git("branch", "--show-current", check=False) == start else (
            "\nThis puts it back:\n    rm -f " + shlex.quote(git("rev-parse", "--git-path", "index.lock"))
            + f" && git switch -f {shlex.quote(start)} && git branch "
            + (f"-f {BRANCH} {before}" if before else f"-D {BRANCH}"))
        print(f"{why}\nupgrade: undone -- " + (f"the project is as it was: on {start}, nothing changed" if not left
              else "NOT everything could be put back: " + "; ".join(left)) + way + hook, file=sys.stderr)
        return 1
    finally:
        trace.unlink(missing_ok=True)
    tags = untag(TAG, "v8.0")
    print(f"upgrade: on {BRANCH}, one commit ({git('rev-parse', '--short', 'HEAD')}). Deleted, by category:")
    print("\n".join(report) + f"\n  {CHECKLIST}: the session's checklist (its PR's last commit deletes it)"
          + (f"\n  DevFlow's tag {', '.join(tags)} deleted (fetched only to read its files)" if tags else "")
          + "\n" + (NEXT if fresh else NEXT8))
    return 0


def main(argv: list[str]) -> int:
    if git("rev-parse", "--show-toplevel", check=False) != os.path.realpath(os.getcwd()):
        sys.exit("upgrade REFUSED: run it from the root of the project's git repository")
    if argv[:1] == ["--check"]:
        return check()
    global TAG, BRANCH, SUBJECT
    args = list(argv)
    TAG = args.pop(0) if args and not args[0].startswith("-") else VERSION
    while args[:1] == ["--drop-hook"] and len(args) > 1:
        DROP.append(args[1])
        args = args[2:]
    if not re.fullmatch(r"v8(?:\.\d+)+", TAG) or args:
        sys.exit("upgrade REFUSED: usage: git show <tag>:scripts/upgrade_v8.py | python3 - [<tag>] "
                 "[--drop-hook <hook>]...  (a v8.x tag)")
    BRANCH, SUBJECT = f"upgrade/{TAG}", f"Upgrade DevFlow to {TAG}: the file part (scripts/upgrade_v8.py)"
    cur = git("branch", "--show-current")
    branch = git("rev-parse", "-q", "--verify", f"refs/heads/{BRANCH}", check=False)
    if branch and SUBJECT in git("log", "--format=%s", "-n", "500", BRANCH).splitlines():
        if cur != BRANCH:
            if git("status", "--porcelain", "--untracked-files=no"):
                sys.exit("upgrade REFUSED: uncommitted changes to tracked files -- put them aside first: "
                         "git stash push -u -m before-devflow-upgrade")
            git("-c", "core.hooksPath=/dev/null", "switch", "-q", BRANCH)  # its commit says where the project came from
        fresh = "(from DevFlow v8" not in git("log", "-1", "-F", f"--grep={SUBJECT}", "--format=%b")
        untag(TAG, "v8.0")
        print(f"upgrade: nothing to do -- the file part is already committed on {BRANCH}\n{NEXT if fresh else NEXT8}")
        return 0
    if re.fullmatch(r"upgrade/v8(?:\.\d+)+", cur) and (r := recover(cur)) is not None:
        return r
    have = version()
    fresh = have == "v7" or have.startswith("v7.")
    if have.startswith("v8") and key(have) >= key(TAG):
        untag(TAG, "v8.0")
        print(f"upgrade: nothing to do -- the project is at DevFlow {have}")
        return 0
    problems, warn, stale = preflight(have, fresh)
    if warn:
        print("\n".join(warn))
    if problems:
        sys.exit("\n".join(f"upgrade REFUSED: {what}\n    {fix}" for what, fix in problems)
                 + "\nNothing was changed. Fix the above, then run the same line again.")
    return upgrade(have, fresh, stale)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
