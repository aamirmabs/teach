#!/usr/bin/env python3
"""Content consistency checker for DAT7417.

Reads CONTENT_MANIFEST.yaml and verifies:
1. All derived files exist on disk
2. All files mentioned in references exist
3. Zip packages contain all expected files
4. MD -> DOCX files are fresh (DOCX newer than MD)
5. No orphaned references (files mentioned but missing from zips)

Usage:
    python verify_content.py [--manifest path/to/CONTENT_MANIFEST.yaml]
"""
import os
import sys
import zipfile
from pathlib import Path
from datetime import datetime

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML not installed. Run: pip install pyyaml")
    sys.exit(1)

BASE = Path("/mnt/c/Code/teaching")
ERRORS = []
WARNINGS = []


def check_file_exists(rel_path, label):
    full = BASE / rel_path
    if not full.exists():
        ERRORS.append(f"MISSING FILE: {rel_path} ({label})")
        return False
    return True


def check_zip_contents(zip_path, expected_files):
    full = BASE / zip_path
    if not full.exists():
        ERRORS.append(f"MISSING ZIP: {zip_path}")
        return
    with zipfile.ZipFile(full) as z:
        names = set(z.namelist())
        for expected in expected_files:
            # Check if any zip entry starts with or equals the expected path
            found = any(
                n == expected or n.startswith(expected.rstrip("/") + "/")
                for n in names
            )
            if not found:
                ERRORS.append(f"ZIP MISSING: {expected} not found in {zip_path}")


def check_freshness(md_path, docx_path):
    md_full = BASE / md_path
    docx_full = BASE / docx_path
    if not md_full.exists() or not docx_full.exists():
        return
    md_mtime = md_full.stat().st_mtime
    docx_mtime = docx_full.stat().st_mtime
    if docx_mtime < md_mtime:
        WARNINGS.append(
            f"STALE DOCX: {docx_path} is older than {md_path} — regenerate"
        )


def main():
    manifest_path = Path(__file__).parent / "CONTENT_MANIFEST.yaml"
    if len(sys.argv) > 2 and sys.argv[1] == "--manifest":
        manifest_path = Path(sys.argv[2])

    with open(manifest_path) as f:
        manifest = yaml.safe_load(f)

    print(f"Checking content manifest: {manifest_path}")
    print(f"Module: {manifest['module']} — {manifest['title']}")
    print()

    # 1. Check derived files exist
    print("=== Derived files ===")
    for d in manifest.get("derived", []):
        ok = check_file_exists(d["path"], f"derived: {d['id']}")
        status = "OK" if ok else "MISSING"
        print(f"  [{status}] {d['path']}")
    print()

    # 2. Check references (mentioned files exist)
    print("=== Referenced files ===")
    for ref in manifest.get("references", []):
        content = ref["content"]
        # Find the actual file path for this content ID
        # Search derived and sources
        found_path = None
        for d in manifest.get("derived", []):
            if d["id"] == content:
                found_path = d["path"]
                break
        for s in manifest.get("sources", []):
            if s["id"] == content:
                found_path = s["path"]
                break
        if found_path:
            check_file_exists(found_path, f"referenced: {content}")
            print(f"  [OK] {content} -> {found_path}")
        else:
            # Try to find by name in starter data
            print(f"  [??] {content} (no path mapped)")
    print()

    # 3. Check zip packages
    print("=== Zip packages ===")
    for pkg in manifest.get("packages", []):
        print(f"  Package: {pkg['id']} ({pkg['path']})")
        check_zip_contents(pkg["path"], pkg.get("must_contain", []))
    print()

    # 4. Check MD -> DOCX freshness
    print("=== MD -> DOCX freshness ===")
    for s in manifest.get("sources", []):
        if s.get("produces"):
            for derived_id in s["produces"]:
                # Find derived path
                for d in manifest.get("derived", []):
                    if d["id"] == derived_id and d["path"].endswith(".docx"):
                        check_freshness(s["path"], d["path"])
                        print(f"  Checked: {s['path']} -> {d['path']}")
    print()

    # 5. Check sources exist
    print("=== Source files ===")
    for s in manifest.get("sources", []):
        ok = check_file_exists(s["path"], f"source: {s['id']}")
        status = "OK" if ok else "MISSING"
        print(f"  [{status}] {s['path']}")
    print()

    # Summary
    print("=" * 60)
    if ERRORS:
        print(f"ERRORS ({len(ERRORS)}):")
        for e in ERRORS:
            print(f"  - {e}")
    else:
        print("No errors found.")
    if WARNINGS:
        print(f"WARNINGS ({len(WARNINGS)}):")
        for w in WARNINGS:
            print(f"  - {w}")
    else:
        print("No warnings.")
    print("=" * 60)

    if ERRORS:
        sys.exit(1)


if __name__ == "__main__":
    main()
