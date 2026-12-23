#!/usr/bin/env python3
"""The Bash guard (DevFlow v8.0): refuses the few commands that destroy work or skip the human merge.

It reads the PreToolUse payload on stdin and exits 2 with the reason on stderr to refuse, 0 to allow. It guards
the catastrophe class only -- the floor in AGENTS.md section 4 -- and nothing else: a guard that refuses ordinary
work teaches people to route around it (v7.3.1's 2,574-line guard refused read-only commands in three projects).

Refused:
  * git push --force / -f / --force-with-lease / --mirror, or a `+` refspec
  * git push to the default branch: named (`main`, `HEAD:main`), or a bare `git push` while on it
  * git reset --hard, git checkout -- / git checkout ., git restore without --staged, git clean -f
  * --no-verify on git commit or git push
  * `gh pr merge` or `gh pr ready` anywhere in the command's text (a human marks ready and merges); a PR body that
    names them is written with the Write tool and sent with --body-file
  * a recursive rm outside the temp directory, a mktemp result or .claude/worktrees/
It fails closed: a payload it cannot read is refused.
"""
from __future__ import annotations

import json
import os
import re
import shlex
import subprocess
import sys
import tempfile

DEFAULT_NAMES = {"main", "master", "trunk"}
SEPARATORS = re.compile(r"\|\||&&|[;|\n&]")


def refuse(why: str) -> None:
    sys.stderr.write(f"BLOCKED by the Bash guard: {why} (AGENTS.md section 4, the floor).\n")
    sys.exit(2)


def words(segment: str) -> list[str]:
    try:
        return shlex.split(segment, comments=True)
    except ValueError:
        return segment.split()


def default_branch(cwd: str) -> set[str]:
    names = set(DEFAULT_NAMES)
    try:
        out = subprocess.run(["git", "-C", cwd, "symbolic-ref", "--short", "refs/remotes/origin/HEAD"],
                             capture_output=True, text=True, timeout=5).stdout.strip()
        if out:
            names.add(out.split("/", 1)[-1])
    except (OSError, subprocess.SubprocessError):
        pass
    return names


def current_branch(cwd: str) -> str:
    try:
        return subprocess.run(["git", "-C", cwd, "branch", "--show-current"],
                              capture_output=True, text=True, timeout=5).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def toplevel(cwd: str) -> str:
    try:
        return subprocess.run(["git", "-C", cwd, "rev-parse", "--show-toplevel"],
                              capture_output=True, text=True, timeout=5).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def scratch(path: str, cwd: str) -> bool:
    if "$(mktemp" in path or path.startswith("$TMPDIR") or path.startswith("${TMPDIR"):
        return True
    p = os.path.realpath(os.path.expanduser(path))
    # A whole stale worktree may go; nothing inside a live one, and never the folder that holds them.
    if re.search(r"/\.claude/worktrees/[^/]+$", p):
        return True
    top = os.path.realpath(toplevel(cwd)) if toplevel(cwd) else ""
    if top and (p == top or p.startswith(top + os.sep)):
        return False
    roots = {os.path.realpath(tempfile.gettempdir()), "/tmp", "/private/tmp", "/var/folders", "/private/var/folders"}
    return any(p.startswith(r + os.sep) for r in roots)


def check_git(args: list[str], cwd: str) -> None:
    sub = args[0] if args else ""
    rest = args[1:]
    if "--no-verify" in rest and sub in {"commit", "push"}:
        refuse(f"git {sub} --no-verify skips the hook that runs the gate")
    if sub == "push":
        if any(a in {"-f", "--force", "--mirror"} or a.startswith("--force-with-lease") or a.startswith("--force-if")
               for a in rest):
            refuse("a force or mirror push rewrites history on the remote")
        targets = [a for a in rest if not a.startswith("-")]
        refspecs = targets[1:]
        if any(r.startswith("+") for r in refspecs):
            refuse("a `+` refspec is a force push")
        defaults = default_branch(cwd)
        for r in refspecs:
            dst = r.split(":", 1)[-1].removeprefix("refs/heads/")
            if dst in defaults or (":" not in r and r in {"HEAD", "@"} and current_branch(cwd) in defaults):
                refuse(f"a push to the default branch ({dst}); push your own branch and open a draft PR")
        if not refspecs and "--all" not in rest and current_branch(cwd) in defaults:
            refuse("a bare git push from the default branch; switch to your own branch first")
        if "--all" in rest:
            refuse("git push --all pushes the default branch too")
    if sub == "reset" and "--hard" in rest:
        refuse("git reset --hard discards work")
    if sub == "checkout" and ("--" in rest or "." in rest):
        refuse("git checkout -- / git checkout . discards uncommitted work")
    if sub == "restore" and not any(a in {"--staged", "-S"} for a in rest):
        refuse("git restore discards uncommitted work (git restore --staged is fine)")
    if sub == "clean" and any(a.startswith("-") and "f" in a.lstrip("-") or a == "--force" for a in rest):
        refuse("git clean -f deletes untracked work")


LIFECYCLE = re.compile(r"gh pr (merge|ready)")


def check_pr_lifecycle(command: str) -> None:
    """`gh pr merge|ready` anywhere in the command's text, spaces normalised: quoted, in a heredoc, in a body -- no
    exception. Telling text from a command went wrong three times, and a wrong parse merges a PR; a wrong refusal
    costs one turn."""
    if m := LIFECYCLE.search(" ".join(command.split())):
        refuse(f"`gh pr {m[1]}` in the command's text: a human marks a PR ready and merges it. A PR body that holds "
               "the owner's merge line: write it to a file with the Write tool, then gh pr create --draft --body-file "
               "<file> or gh pr edit <n> --body-file <file>")


def check(command: str, cwd: str) -> None:
    check_pr_lifecycle(command)
    for segment in SEPARATORS.split(command):
        w = words(segment.strip())
        while w and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*=.*", w[0]):
            w = w[1:]
        while w and w[0] in {"sudo", "env", "command", "exec", "time", "nohup", "xargs"}:
            w = w[1:]
        if not w:
            continue
        prog = os.path.basename(w[0])
        if prog == "cd" and len(w) > 1:
            cwd = os.path.join(cwd, os.path.expanduser(w[1]))
            continue
        if prog == "git":
            args = w[1:]
            while args and args[0] in {"-C", "-c"} and len(args) > 1:
                if args[0] == "-C":
                    cwd = os.path.join(cwd, os.path.expanduser(args[1]))
                args = args[2:]
            check_git(args, cwd)
        elif prog == "rm":
            flags = "".join(a.lstrip("-") for a in w[1:] if a.startswith("-") and not a.startswith("--"))
            recursive = "r" in flags.lower() or "--recursive" in w
            if recursive:
                paths = [a for a in w[1:] if not a.startswith("-")]
                bad = [p for p in paths if not scratch(p if os.path.isabs(p) or p.startswith(("~", "$"))
                                                         else os.path.join(cwd, p), cwd)]
                if bad or not paths:
                    refuse(f"a recursive rm outside scratch ({' '.join(bad) or 'no path'}); "
                           "only the temp directory, a mktemp result or .claude/worktrees/")


def main() -> int:
    try:
        payload = json.load(sys.stdin)
        tool_input = payload.get("tool_input") or {}
        command = str(tool_input.get("command", ""))
        cwd = str(payload.get("cwd") or os.getcwd())
    except Exception:
        refuse("the tool call could not be read, so it cannot be judged")
        return 2
    if command.strip():
        check(command, cwd)
    return 0


if __name__ == "__main__":
    sys.exit(main())
