#!/usr/bin/env python3
"""Before Release. Local, read-only release checks. Python 3.9+."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import zipfile
from collections import Counter

LIMIT = 128 * 1024**2
TOTAL = 2 * 1024**3
MAX_ITEMS = 100000
WIDE_HINT = re.compile(rb"[ -~](?:\x00[ -~]){4}")
WIDE_BLOCK = 8192
WIDE_CONTEXT = 2048  # UTF-16 bytes on each side of the block.
PATTERNS = {
    "home-path": rb"(?i)/(?:users|home)/[^/\x00\s\x22\x27]+|[a-z]:[\\/]+users[\\/]+|/private[/]var/|/var[/]folders/",
    "email": rb"(?i)(?<![a-z0-9_.+%-])[a-z0-9_.+%-]{1,128}@[a-z0-9.-]+\.[a-z]{2,}\b",
    "private-key": rb"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----",
    "token": rb"(?:gh[pousr]_|github_pat_|sk-(?:proj-)?|xox[baprs]-|AIza)[a-zA-Z0-9_-]{20,}|AKIA[A-Z0-9]{16}",
    "credential-url": (
        rb"(?i)\b(?:https?|postgres(?:ql)?|mysql|mariadb|mongodb|rediss?|mssql|oracle|amqps?)"
        rb"(?:\+[a-z0-9_.-]{1,32})?://[^\s/:@]{0,128}:[^\s/@]{1,256}@"
    ),
    "authorization": (
        rb"""(?i)\b(?:authorization["']?[ \t]*[:=][ \t]*["']?(?:basic|bearer)[ \t]+"""
        rb"[a-z0-9._~+/-]{12,}|bearer[ \t]+[a-z0-9._~+/-]{16,})"
    ),
    "secret-assignment": rb'''(?i)\b(?:password|api[_-]?key|access[_-]?token|client[_-]?secret)["']?\s*[:=]\s*["']?[A-Za-z0-9+/._=-]{12,}''',
}
RULES = {k: re.compile(v) for k, v in PATTERNS.items()}
ALIAS = re.compile(rb"(?i)(?:[a-z0-9_.+-]+@users\.noreply\.github\.com|noreply@github\.com)")
RISKY = re.compile(
    r"(?i)^(?:\.env(?:\..*)?|\.netrc|\.npmrc|id_(?:rsa|dsa|ecdsa|ed25519).*|credentials|"
    r".*credentials.*\.(?:json|xml|ya?ml)|.*\.keystore|"
    r"settings\.local\.json|(?:handoff|session|session-notes)\.md|\.DS_Store|.*\.(?:p12|pfx|p8|pem|key|"
    r"mobileprovision|provisionprofile|keychain-db|jsonl|log|bundle|dSYM|xcuserstate))$")
# Exempt only conventional template names. Always inspect the payload.
TEMPLATE = re.compile(
    r"(?i)(?:\.env\.(?:example|sample|template)|"
    r".*credentials\.(?:example|sample|template)\.(?:json|xml|ya?ml))")
ZIP_EXT = (".zip", ".ipa", ".jar", ".apk")
ZIP_MAGIC = (b"PK\x03\x04", b"PK\x05\x06")
MAX_ZIP_DEPTH = 2
CONTEXT = {".claude", ".codex", ".cursor", ".gemini", "agents.md", "claude.md",
           "gemini.md", "planning", ".cursorrules", "memory.md"}
ARCHIVES = (".gz", ".tar", ".xz", ".tgz", ".bz2", ".7z", ".rar", ".pkg", ".zst")
VISUALS = (
    ".png", ".apng", ".jpeg", ".jpg", ".gif", ".webp", ".avif", ".heic", ".heif",
    ".tif", ".tiff", ".bmp", ".svg", ".pdf", ".mov", ".mp4", ".m4v", ".webm", ".mkv", ".avi",
)


class Audit:
    def __init__(self, show_paths=False):
        self.show = show_paths
        self.counts = Counter()
        self.stats = Counter()
        self.samples = []
        self.repository_files = {}
        self.remaining = TOTAL

    def report(self, rule, where, count=1):
        self.counts[rule] += count
        if len(self.samples) < 60:
            self.samples.append(dict(rule=rule, location=where, matches=count))

    def label(self, scope, name):
        if self.show and not any(self.matches(os.fsencode(name)).values()):
            return scope + "/" + name
        return scope + "#" + hashlib.sha256(os.fsencode(name)).hexdigest()[:12]

    def name(self, name, loc):
        self.content(os.fsencode(name), loc)
        for part in re.split(r"[/\\]", name):
            if part.lower() in CONTEXT:
                self.stats["agent-context-hints"] += 1
            if RISKY.fullmatch(part) and not TEMPLATE.fullmatch(part):
                self.report("sensitive-filename", loc)
                break
        if name.lower().endswith(VISUALS):
            self.report("incomplete:visual-review", loc)

    @staticmethod
    def matches(data, start=0, stop=None):
        if stop is None:
            stop = len(data)
        if rb"\/" in data:
            # Keep the byte offsets in sync when unescaping JSON paths.
            start -= data.count(rb"\/", 0, start)
            stop -= data.count(rb"\/", 0, stop)
            data = data.replace(rb"\/", b"/")
        return Counter({
            key: sum(1 for hit in rule.finditer(data)
                     if start <= hit.start() < stop and
                     (key != "email" or not ALIAS.fullmatch(hit[0])))
            for key, rule in RULES.items()
        })

    def wide_matches(self, data):
        hits = Counter()
        for start in range(0, len(data), WIDE_BLOCK):
            left = max(0, start - WIDE_CONTEXT)
            window = data[left:start + WIDE_BLOCK + WIDE_CONTEXT]
            if not WIDE_HINT.search(window):
                continue
            # For each low-byte alignment the same ASCII run can decode in
            # both orders. Count it once, even when surrounded by binary data.
            for shift in (0, 1):
                text = window[shift:]
                le = self.decode_matches(text, "utf-16-le", start - left)
                be = self.decode_matches(b"\0" + text, "utf-16-be", start - left)
                hits += le | be
        return hits

    def decode_matches(self, text, encoding, offset):
        # Overlap on both sides to preserve whole tokens and word boundaries.
        # Attribute a hit only to the block containing its first character.
        end = offset + WIDE_BLOCK
        prefix = text[:offset].decode(encoding, errors="replace").encode()
        body = text[offset:end].decode(encoding, errors="replace").encode()
        tail = text[end:].decode(encoding, errors="replace").encode()
        return self.matches(prefix + body + tail, len(prefix), len(prefix) + len(body))

    def content(self, data, loc):
        hits = self.matches(data)
        if b"\0" in data:
            hits += self.wide_matches(data)
        for rule, n in hits.items():
            if n:
                self.report(rule, loc, n)

    def payload(self, data, loc, depth=0):
        if data.startswith(ZIP_MAGIC):
            self.zip(io.BytesIO(data), loc, depth)
        else:
            self.content(data, loc)

    def accept(self, size, loc):
        self.stats["items"] += 1
        if self.stats["items"] > MAX_ITEMS or size > self.remaining or size > LIMIT:
            self.report("incomplete:limit", loc)
            return False
        self.remaining -= size
        return True

    def files(self, root, scope="artifact", dmg=False, *, checkout=False):
        root = Path(root).absolute()
        def visit(path):
            name = str(path.relative_to(root)) if path != root else root.name
            if checkout and path == root:
                loc = scope  # The checkout loop checked the entire relative path.
            else:
                loc = self.label(scope, name)
                self.name(name, loc)
            try:
                info = path.lstat()
                if stat.S_ISLNK(info.st_mode):
                    target = os.readlink(path)
                    self.content(os.fsencode(target), loc)
                    if path != root and name == "Applications" and target == "/Applications":
                        return
                    if path == root or os.path.isabs(target) or not (path.parent / target).resolve().is_relative_to(root):
                        self.report("incomplete:external-link", loc)
                    return
                if stat.S_ISDIR(info.st_mode):
                    for child in sorted(path.iterdir()):
                        visit(child)
                elif stat.S_ISREG(info.st_mode):
                    if path.suffix.lower() == ".dmg":
                        if dmg and path == root and sys.platform == "darwin":
                            self.mount(path)
                        else:
                            self.report("incomplete:dmg-not-mounted", loc)
                    elif path.suffix.lower() in ZIP_EXT:
                        self.zip(path, loc)
                    elif path.name.lower().endswith(ARCHIVES):
                        self.report("incomplete:archive", loc)
                    elif self.accept(info.st_size, loc):
                        with path.open("rb") as f:
                            data = f.read(LIMIT + 1)
                        if len(data) != info.st_size:
                            self.report("incomplete:changed", loc)
                        else:
                            self.payload(data, loc)
                else:
                    self.report("incomplete:special-file", loc)
            except (OSError, RuntimeError, ValueError):
                self.report("incomplete:unreadable", loc)
        before = self.stats["items"]
        visit(root)
        if before == self.stats["items"]:
            self.report("incomplete:empty", scope)

    def zip(self, path, loc, depth=0):
        # Never extract archive paths to disk. Share the byte budget across levels.
        if depth > MAX_ZIP_DEPTH:
            self.report("incomplete:archive-depth", loc)
            return
        try:
            with zipfile.ZipFile(path) as z:
                self.stats["archives"] += 1
                self.content(z.comment, loc)
                for item in z.infolist():
                    sub = self.label(loc, item.filename)
                    self.name(item.filename, sub)
                    self.content(item.comment + item.extra, sub)
                    if item.is_dir():
                        continue
                    if item.flag_bits & 1:
                        self.report("incomplete:encrypted", sub)
                    elif item.filename.lower().endswith(ARCHIVES + (".dmg",)):
                        self.report("incomplete:nested-archive", sub)
                    elif self.accept(item.file_size, sub):
                        with z.open(item) as f:
                            data = f.read(LIMIT + 1)
                        if len(data) != item.file_size:
                            self.report("incomplete:zip-size", sub)
                        elif item.filename.lower().endswith(ZIP_EXT):
                            self.zip(io.BytesIO(data), sub, depth + 1)
                        else:
                            self.payload(data, sub, depth + 1)
        except Exception:
            self.report("incomplete:zip", loc)

    def mount(self, path):
        # No recursive cleanup of the mountpoint, even on detach failure.
        folder = tempfile.mkdtemp(prefix="before-release-")
        def hdi(*args):
            return subprocess.run(["/usr/bin/hdiutil", *args], stdin=subprocess.DEVNULL,
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                  timeout=90, check=True)
        try:
            hdi("attach", "-readonly", "-nobrowse", "-noautoopen", "-mountpoint", folder, str(path))
            self.files(folder, "dmg")
        except (OSError, subprocess.SubprocessError):
            self.report("incomplete:mount", "dmg")
        finally:
            if os.path.ismount(folder):
                try:
                    hdi("detach", folder)
                except (OSError, subprocess.SubprocessError):
                    self.report("incomplete:detach", "dmg")
            try:
                os.rmdir(folder)
            except OSError:
                self.report("incomplete:mount-cleanup", "dmg")


    def repo(self, root):
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env.update(GIT_OPTIONAL_LOCKS="0", GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="",
                   GIT_TERMINAL_PROMPT="0", GIT_NO_REPLACE_OBJECTS="1")
        command = ["git", "-C", str(root), "-c", "core.fsmonitor=false",
                   "-c", "core.untrackedCache=false", "-c", "core.hooksPath=/dev/null"]
        def git(*args):
            return subprocess.check_output(command + list(args), env=env, stderr=subprocess.DEVNULL)
        try:
            if git("rev-parse", "--show-prefix").strip():
                self.report("incomplete:use-repo-root", "git")
                return
            if git("rev-parse", "--is-shallow-repository").strip() != b"false":
                self.report("incomplete:shallow", "git")
            refs = git("for-each-ref", "--format=%(refname) %(taggeremail)")
            self.content(refs, "refs")
            ids = set(git("rev-list", "--objects", "--all", "--no-object-names").splitlines())
            # Trees may arrive after their blobs. Reconcile archive names once
            # all objects have been read, including deleted and staged files.
            expected_zips, scanned_zips = set(), set()

            def record_archive(name, oid):
                if name.lower().endswith(ZIP_EXT):
                    expected_zips.add(oid)
                elif name.lower().endswith(ARCHIVES + (".dmg",)):
                    self.report("incomplete:git-archive", "blob:" + oid[:12].decode())

            tracked = set()
            for row in git("ls-files", "--stage", "-z").split(b"\0"):
                if not row:
                    continue
                header, raw = row.split(b"\t", 1)
                mode, oid, _ = header.split()
                tracked.add(raw)
                if mode == b"160000":
                    self.report("incomplete:submodule", self.label("index", os.fsdecode(raw)))
                elif oid.strip(b"0"):
                    ids.add(oid)
                    record_archive(os.fsdecode(raw), oid)
            if not refs:
                self.stats["unborn"] = 1
            # One persistent reader for commit, tag, tree and blob contents.
            with subprocess.Popen(command + ["cat-file", "--batch"], env=env,
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL) as reader:
                try:
                    for oid in sorted(ids):
                        reader.stdin.write(oid + b"\n")
                        reader.stdin.flush()
                        _, kind, size = reader.stdout.readline().split()
                        loc = kind.decode() + ":" + oid[:12].decode()
                        size = int(size)
                        if not self.accept(size, loc):
                            self.report("incomplete:remaining-objects", "git")
                            break
                        data = reader.stdout.read(size)
                        if len(data) != size or reader.stdout.read(1) != b"\n":
                            raise ValueError()
                        self.stats[kind.decode()] += 1
                        if kind == b"tree":
                            offset = 0
                            while offset < len(data):
                                end = data.index(b"\0", offset)
                                mode, entry = data[offset:end].split(b" ", 1)
                                self.name(os.fsdecode(entry), loc)
                                offset = end + 1 + len(oid) // 2
                                if mode.startswith(b"100"):
                                    record_archive(os.fsdecode(entry), data[end+1:offset].hex().encode())
                        else:
                            if kind == b"blob":
                                if data.startswith(ZIP_MAGIC):
                                    scanned_zips.add(oid)
                                self.payload(data, loc)
                            else:
                                self.content(data, loc)
                            if data.startswith(b"version https://git-lfs.github.com/spec/"):
                                self.report("incomplete:lfs-pointer", loc)
                finally:
                    reader.stdin.close()
                    reader.stdout.close()
            for missing in sorted(expected_zips - scanned_zips):
                self.report("incomplete:git-zip", "blob:" + missing[:12].decode())
            if reader.returncode:
                self.report("incomplete:git-reader", "git")
            others = set(git("ls-files", "--others", "--exclude-standard", "-z").split(b"\0")) - {b""}
            # Report evidence, not a verdict. A license file may be absent by choice.
            for label, pattern in {
                "readme": rb"readme(?:\.\w+)?",
                "license": rb"(?:licen[cs]e|copying)(?:\.\w+)?",
                "gitignore": rb"\.gitignore",
                "security": rb"(?:\.github/)?security\.md",
                "github-actions": rb"\.github/workflows/[^/]+\.ya?ml",
            }.items():
                self.repository_files[label] = next(
                    (state for state, paths in (("index", tracked), ("untracked", others))
                     if any(re.fullmatch(pattern, path, re.I) for path in paths)), "not-found")
            for raw in sorted(tracked | others):
                name = os.fsdecode(raw)
                scope = "untracked" if raw in others else "worktree"
                loc = self.label(scope, name)
                path = root / name
                if path.parent.resolve() != path.parent or path.is_symlink():
                    self.name(name, loc)
                    self.report("incomplete:worktree-link", loc)
                    continue
                if raw in tracked and not path.exists():
                    self.name(name, self.label("index", name))
                    self.stats["absent-from-worktree"] += 1
                    continue
                self.name(name, loc)
                if path.is_file():
                    self.files(path, loc, checkout=True)
                else:
                    self.report("incomplete:worktree-entry", loc)
        except (OSError, ValueError, RuntimeError, subprocess.SubprocessError):
            self.report("incomplete:git", "git")

    def gitleaks(self, executable, root):
        # No PATH lookup, no target-supplied binary, no scanner output in reports.
        try:
            tool = executable.resolve(strict=True)
            if not executable.is_absolute() or tool.is_relative_to(root) or not tool.is_file():
                raise ValueError()
            env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GITLEAKS_"))}
            env.update(GIT_TERMINAL_PROMPT="0", GIT_ALLOW_PROTOCOL="", GIT_NO_LAZY_FETCH="1",
                       GIT_OPTIONAL_LOCKS="0", GIT_NO_REPLACE_OBJECTS="1")
            with tempfile.TemporaryDirectory(prefix="before-release-") as neutral:
                status = subprocess.run(
                    [str(tool), "git", "--no-banner", "--redact", "--exit-code", "42",
                     "--log-level", "error", "--log-opts=--all", str(root)],
                    cwd=neutral, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL, timeout=120).returncode
            if status not in (0, 42):
                raise ValueError()
            self.stats["gitleaks-runs"] += 1
            if status == 42:
                self.report("gitleaks-alert", "git")
        except (ValueError, OSError, RuntimeError, subprocess.SubprocessError):
            self.report("incomplete:gitleaks", "git")

    def result(self):
        gaps = sum(v for k, v in self.counts.items() if k.startswith("incomplete:"))
        summary = dict(matches=sum(self.counts.values()) - gaps, gaps=gaps)
        status = "incomplete" if gaps else "review" if self.counts else "no-pattern-hits"
        result = dict(status=status, summary=summary, counts=self.counts,
                      coverage=self.stats, samples=self.samples)
        if self.repository_files:
            result["repository_files"] = self.repository_files
        return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo", type=Path, help="Git checkout root")
    p.add_argument("--artifact", type=Path, action="append", default=[], help="exact file or directory, repeatable")
    p.add_argument("--gitleaks", type=Path, help="absolute path to a trusted Gitleaks v8 binary outside the target")
    p.add_argument("--mount-dmg", action="store_true", help="temporarily mount selected local DMGs read-only on macOS")
    p.add_argument("--show-paths", action="store_true", help="include relative names in local output (may be private)")
    args = p.parse_args()
    if not args.repo and not args.artifact:
        p.error("select --repo or --artifact")
    if args.gitleaks and not args.repo:
        p.error("--gitleaks requires --repo")
    audit = Audit(args.show_paths)
    if args.repo:
        root = args.repo.resolve()
        audit.repo(root)
        if args.gitleaks and not any(k.startswith("incomplete:git") or k == "incomplete:use-repo-root" for k in audit.counts):
            audit.gitleaks(args.gitleaks, root)
    for i, path in enumerate(args.artifact):
        audit.files(path, "artifact-" + str(i + 1), args.mount_dmg)
    result = audit.result()
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return {"incomplete": 2, "review": 1, "no-pattern-hits": 0}[result["status"]]


if __name__ == "__main__":
    sys.exit(main())
