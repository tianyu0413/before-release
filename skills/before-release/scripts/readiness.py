#!/usr/bin/env python3
"""Read-only Python adaptation of check_readiness.sh. See ../NOTICE.md."""
import argparse
import json
import os
import posixpath
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote

# Match the eleven upstream indicators, without attributing ownership.
NUMBER = r"(?:0|[1-9][0-9]*)"
PRE = rf"(?:{NUMBER}|[0-9]*[A-Za-z-][0-9A-Za-z-]*)"
VERSION = re.compile(rf"{NUMBER}\.{NUMBER}\.{NUMBER}(?:-{PRE}(?:\.{PRE})*)?(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?")
CHECKS = {
    "readme": r"readme(?:\.(?:md|rst|txt))?",
    "license": r"(?:licen[cs]e|copying)(?:\.(?:md|txt))?",
    "contributing": r"(?:\.github/)?contributing(?:\.md|\.rst)?",
    "security": r"(?:\.github/)?security\.md",
    "code-of-conduct": r"(?:\.github/)?code_of_conduct\.md",
    "gitignore": r"\.gitignore",
    "editorconfig": r"\.editorconfig",
    "ci": r"\.github/workflows/[^/]+\.ya?ml",
    "dependency-updates": r"\.github/dependabot\.ya?ml|(?:\.github/)?\.?renovate(?:rc)?\.json5?",
    "tests": r"(?:.*/)?(?:tests?|spec)/.+|(?:.*/)?test_[^/]+\.py|.+(?:_test\.(?:py|go|rb)|\.test\.[jt]sx?|_spec\.rb)",
}
LANGUAGES = {
    "python": r"pyproject\.toml|setup\.py|[^/]+\.py",
    "javascript": r"package\.json|[^/]+\.[cm]?[jt]sx?",
    "rust": r"Cargo\.toml|[^/]+\.rs",
    "go": r"go\.mod|[^/]+\.go",
    "cpp": r"CMakeLists\.txt|Makefile|[^/]+\.(?:c|cc|cpp|cxx|hpp)",
    "ruby": r"Gemfile|[^/]+\.(?:gemspec|rb)",
    "swift": r"Package\.swift|[^/]+\.swift|project\.pbxproj",
}
CLUTTER = re.compile(r"(?i)(?:^|/)(?:\.venv|\.build|node_modules|__pycache__|dist|build|DerivedData|\.cache)(?:/|$)|\.(?:dmg|pyc|dSYM|log)$")
LINK = re.compile(r'!?\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^\s)]+))(?:\s+"[^"]*")?\s*\)')


def inspect(root):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_OPTIONAL_LOCKS="0", GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="",
               GIT_TERMINAL_PROMPT="0", GIT_NO_REPLACE_OBJECTS="1")

    def git(*args):
        return subprocess.check_output(
            ["git", "-C", str(root), "-c", "core.fsmonitor=false",
             "-c", "core.hooksPath=/dev/null", *args], env=env, stderr=subprocess.DEVNULL)

    if git("rev-parse", "--show-prefix").strip():
        raise ValueError("use checkout root")
    gaps = []
    if git("rev-parse", "--is-shallow-repository").strip() != b"false":
        gaps.append("shallow-history")
    files = {}
    for row in git("ls-files", "--stage", "-z").split(b"\0"):
        if not row:
            continue
        fields, raw = row.split(b"\t", 1)
        mode, oid, stage = fields.split()
        if stage != b"0":
            gaps.append("unmerged-index")
        elif mode.startswith(b"100"):
            files[os.fsdecode(raw)] = oid.decode()
    others = {os.fsdecode(x) for x in git("ls-files", "--others", "--exclude-standard", "-z").split(b"\0") if x}
    names = files.keys() | others

    def status(pattern):
        match = re.compile(pattern, re.I).fullmatch
        if any(map(match, files)):
            return "indexed"
        return "untracked" if any(map(match, others)) else "absent"

    def read(name):
        # Read only index blobs. Do not invoke project filters or follow symlinks.
        oid = files[name]
        if int(git("cat-file", "-s", oid)) > 1024 * 1024:
            gaps.append("oversize-document")
            return ""
        return git("cat-file", "blob", oid).decode("utf-8", errors="replace")

    checks = {key: status(pattern) for key, pattern in CHECKS.items()}
    tags = git("tag", "--list", "v*").decode(errors="replace").splitlines()
    valid = [t for t in tags if VERSION.fullmatch(t[1:])]
    checks["semver-tags"] = "present" if valid else "absent"
    versions = []
    if "VERSION" in files:
        versions.append(read("VERSION").strip())
    if "package.json" in files:
        try:
            value = json.loads(read("package.json")).get("version")
            if value is not None:
                versions.append(value)
        except (ValueError, AttributeError):
            gaps.append("invalid-package-json")
    if valid:
        at_head = set(git("tag", "--points-at", "HEAD").decode(errors="replace").splitlines())
        versions.extend(t[1:] for t in valid if t in at_head)
    if any(not isinstance(v, str) or not VERSION.fullmatch(v) for v in versions):
        version = "check-format"
    elif len(set(versions)) > 1:
        version = "mismatch"
    else:
        version = "consistent" if len(versions) > 1 else "insufficient-evidence"

    links = broken = 0
    dirs = {str(p) for path in files for p in Path(path).parents}
    for path in files:
        if not path.lower().endswith(".md"):
            continue
        text = re.sub(r"(?ms)^ *(?:\x60{3}|~~~).*?^ *(?:\x60{3}|~~~).*?$", "", read(path))
        for match in LINK.finditer(text):
            target = (match[1] or match[2]).split("#")[0].split("?")[0]
            if not target or re.match(r"^[a-zA-Z][\w+.-]*:|^//", target):
                continue
            links += 1
            dest = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(target)))
            if dest not in files and dest not in dirs:
                broken += 1
    return {
        "indicators": checks,
        "languages": sorted(key for key, pat in LANGUAGES.items()
                            if any(re.fullmatch(pat, posixpath.basename(f)) for f in names)),
        "changelog": status(r"(?:changelog|changes|history)\.(?:md|rst|txt)"),
        "version": version,
        "index": {"files": len(files), "possible_clutter": sum(bool(CLUTTER.search(f)) for f in files),
                  "local_links": links, "broken_links": broken},
        "unchecked": sorted(set(gaps)),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    try:
        result = inspect(parser.parse_args().repo)
    except (OSError, ValueError, subprocess.SubprocessError):
        result = {"unchecked": ["repository-read-failed"]}
    print(json.dumps(result, indent=2))
    raise SystemExit(2 if result["unchecked"] else 0)
