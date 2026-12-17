#!/usr/bin/env python3
"""Export Marp decks to PDF / HTML from the command line.

Same engine the VS Code extension uses: @marp-team/marp-cli. The extension
bundles it; this script finds that copy, or falls back to npx.

    python3 tools/build.py                      # every deck, PDF + HTML, beside source
    python3 tools/build.py --html               # HTML only
    python3 tools/build.py --out site/          # into a directory instead
    python3 tools/build.py university/COM4402-Programming/W1/D1/S1/01-introduction.md

Notes
  --allow-local-files is required or local images are silently dropped from PDF.
  The theme is registered from .vscode/ugm.css; front matter must say `theme: ugm`.
  Exports are gitignored - this script is for local use and for CI.
"""

import argparse
import glob
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THEME_FILE = os.path.join(ROOT, ".vscode", "ugm.css")
THEME_NAME = "ugm"
SKIP_DIRS = {"BLOCK-MASTER", "assignments", "references", "node_modules", ".git", "tools"}


def find_cli():
    env = os.environ.get("MARP_CLI")
    if env and os.path.exists(env):
        return [sys.executable, env] if env.endswith(".js") else [env]

    home = os.path.expanduser("~")
    patterns = [
        os.path.join(home, ".vscode", "extensions", "marp-team.marp-vscode-*",
                     "node_modules", "@marp-team", "marp-cli", "marp-cli.js"),
        os.path.join(home, ".vscode-server", "extensions", "marp-team.marp-vscode-*",
                     "node_modules", "@marp-team", "marp-cli", "marp-cli.js"),
        "/mnt/c/Users/*/.vscode/extensions/marp-team.marp-vscode-*/node_modules/"
        "@marp-team/marp-cli/marp-cli.js",
    ]
    for pat in patterns:
        hits = sorted(glob.glob(pat))
        if hits:
            return ["node", hits[-1]]

    npx = shutil.which("npx")
    if npx:
        return [npx, "--yes", "@marp-team/marp-cli@4.5.0"]
    sys.exit("marp-cli not found: install VS Code Marp extension, or `npm i -g @marp-team/marp-cli`")


def browser_arg():
    for cand in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser",
                 "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"):
        if os.path.exists(cand):
            return ["--browser-path", cand]
    return []          # let marp-cli autodetect


def is_deck(path):
    try:
        with open(path, "rb") as f:
            head = f.read(400).decode("utf-8", "ignore")
    except OSError:
        return False
    return "marp: true" in head


def collect(paths):
    if paths:
        out = []
        for p in paths:
            if os.path.isdir(p):
                out += [f for f in glob.glob(os.path.join(p, "**", "*.md"), recursive=True) if is_deck(f)]
            elif p.endswith(".md") and is_deck(p):
                out.append(p)
        return sorted(set(out))

    out = []
    for base in ("university", "independent", "style-guide"):
        root = os.path.join(ROOT, base)
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            for fn in filenames:
                if fn.endswith(".md"):
                    p = os.path.join(dirpath, fn)
                    if is_deck(p):
                        out.append(p)
    return sorted(out)


def build(cli, deck, out_dir, pdf, html, verbose):
    """marp-cli handles one output format per run, so run it per format."""
    ok = True
    for fmt in (["pdf"] if pdf else []) + (["html"] if html else []):
        cmd = [*cli, os.path.basename(deck), "--theme-set", THEME_FILE, "--theme", THEME_NAME]
        if fmt == "pdf":
            cmd += ["--pdf", "--allow-local-files", *browser_arg()]
        else:
            cmd += ["--html"]
        if out_dir:
            cmd += ["--output", out_dir]
        if not verbose:
            cmd += ["--quiet"]
        res = subprocess.run(cmd, cwd=os.path.dirname(deck) or ".", capture_output=True, text=True)
        if res.returncode != 0:
            print(res.stdout + res.stderr, file=sys.stderr)
            ok = False
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="*", help="decks or folders (default: whole repo)")
    ap.add_argument("--out", help="output directory (default: beside the markdown)")
    ap.add_argument("--pdf", action="store_true", help="PDF only")
    ap.add_argument("--html", action="store_true", help="HTML only")
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()

    pdf = args.pdf or not args.html
    html = args.html or not args.pdf
    out_dir = os.path.abspath(args.out) if args.out else None
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    cli = find_cli()
    decks = collect(args.paths)
    if not decks:
        sys.exit("no decks found")
    print(f"{len(decks)} deck(s), {'pdf' if pdf else ''}{'+' if pdf and html else ''}{'html' if html else ''}")

    failed = []
    for i, deck in enumerate(decks, 1):
        rel = os.path.relpath(deck, ROOT)
        ok = build(cli, deck, out_dir, pdf, html, args.verbose)
        print(f"  [{i}/{len(decks)}] {'ok  ' if ok else 'FAIL'} {rel}")
        if not ok:
            failed.append(rel)

    if failed:
        print(f"\n{len(failed)} failed:")
        for f in failed:
            print("  ", f)
        sys.exit(1)
    print(f"\nbuilt {len(decks)} deck(s)")
    if out_dir:
        print("into", out_dir)


if __name__ == "__main__":
    main()
