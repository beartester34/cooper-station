#!/usr/bin/env python3
"""Publish gate: fail if any published file leaks IPs, private hostnames or secrets.

Run before every commit/publish; the daily sensors job calls it and stops on failure.
Private patterns (e.g. honeypot hostnames) go in .redact-private, one regex per line.
That file is git-ignored and never committed. The check fails if it is missing.
With no arguments it scans exactly what git would publish. It catches formats, not meaning:
every release also needs a manual privacy review.
Usage: python3 tools/redact_check.py [paths...]   (default: whole repo)
"""
import gzip, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IPV4 = re.compile(r"(?<![\d.])(?:25[0-5]|2[0-4]\d|1?\d?\d)(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){3}(?![\d.])")
IPV6 = re.compile(r"(?<![0-9a-fA-F:])(?:(?:[0-9a-fA-F]{1,4}:){4,7}[0-9a-fA-F]{1,4}|(?:[0-9a-fA-F]{1,4}:){1,6}:(?:[0-9a-fA-F]{1,4}:){0,5}[0-9a-fA-F]{1,4})(?![0-9a-fA-F:])")
SECRETS = [re.compile(p) for p in [
    r"AKIA[0-9A-Z]{16}", r"ghp_[A-Za-z0-9]{36}", r"github_pat_[A-Za-z0-9_]{40,}", r"sk-[A-Za-z0-9_-]{20,}",
    r"xox[baprs]-[A-Za-z0-9-]{10,}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----", r"AIza[0-9A-Za-z_-]{35}",
]]
ALLOW_IP = re.compile(r"^(0\.0\.0\.0|127\.0\.0\.1|192\.0\.2\.\d+|198\.51\.100\.\d+|203\.0\.113\.\d+)$")
SKIP_DIRS = {".git", "review", "node_modules", "__pycache__"}
SKIP_FILES = {"data/candidates.jsonl"}  # raw search results, git-ignored, never published
EXTS = {".md", ".json", ".jsonl", ".txt", ".xml", ".html", ".csv", ".yml", ".yaml", ".py", ".sh", ".svg", ".cff", ".toml", ".gz", ""}  # "" = no extension (.gitignore, LICENSE)

def private_patterns():
    p = ROOT / ".redact-private"
    if not p.exists():
        sys.exit("redact_check: .redact-private is missing; refusing to call anything clean without the private patterns.")
    return [re.compile(l.strip()) for l in p.read_text().splitlines() if l.strip() and not l.startswith("#")]

def files(args):
    if args:
        for a in args:
            p = Path(a)
            yield from (p.rglob("*") if p.is_dir() else [p])
    else:
        # exactly what git would publish: tracked files plus untracked files that are not ignored
        out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-co", "--exclude-standard", "-z"],
                             capture_output=True, check=True).stdout.decode()
        for rel in filter(None, out.split("\0")):
            yield ROOT / rel

def main():
    priv, bad = private_patterns(), []
    for f in files(sys.argv[1:]):
        if not f.is_file(): continue
        if f.suffix not in EXTS:
            bad.append((f, 0, "unscanned", "file type not scanned; add it to EXTS or remove it")); continue
        text = gzip.decompress(f.read_bytes()).decode("utf-8", "ignore") if f.suffix == ".gz" else f.read_text(errors="ignore")
        for n, line in enumerate(text.splitlines(), 1):
            for m in IPV4.finditer(line):
                if not ALLOW_IP.match(m.group()): bad.append((f, n, "ipv4", m.group()))
            for m in IPV6.finditer(line): bad.append((f, n, "ipv6", m.group()))
            for rx in SECRETS:
                if rx.search(line): bad.append((f, n, "secret", rx.pattern))
            for rx in priv:
                if rx.search(line): bad.append((f, n, "private", "(private pattern)"))
    for f, n, kind, what in bad:
        print(f"BLOCK {kind}: {f}:{n}: {what}")
    if bad:
        print(f"redact_check: {len(bad)} problem(s). Nothing may be published.")
        sys.exit(1)
    print("redact_check: clean")

if __name__ == "__main__":
    main()
