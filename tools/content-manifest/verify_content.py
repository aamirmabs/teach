#!/usr/bin/env python3
"""Content consistency checker — generic, works with any module.

Reads a CONTENT_MANIFEST.yaml and verifies:
1. All derived files exist on disk
2. All referenced files exist
3. Zip packages contain all expected files
4. MD -> DOCX files are fresh (DOCX newer than MD)
5. Source files exist

Usage:
    python verify_content.py --manifest <path> [--base <dir>]

    --manifest  Path to the CONTENT_MANIFEST.yaml file (required)
    --base      Base directory for resolving relative paths (default: cwd)

Exit code 0 = all clear, 1 = errors found.
"""
import argparse
import os
import sys
import zipfile
from pathlib import Path

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML not installed. Run: pip install pyyaml")
    sys.exit(1)


def check_file_exists(base, rel_path, label):
    full = base / rel_path
    if not full.exists():
        return False, f"MISSING FILE: {rel_path} ({label})"
    return True, None


def check_zip_contents(base, zip_path, expected_files):
    full = base / zip_path
    if not full.exists():
        return [f"MISSING ZIP: {zip_path}"]
    errors = []
    with zipfile.ZipFile(full) as z:
        names = set(z.namelist())
        for expected in expected_files:
            found = any(
                n == expected or n.startswith(expected.rstrip("/") + "/")
                for n in names
            )
            if not found:
                errors.append(f"ZIP MISSING: {expected} not found in {zip_path}")
    return errors


def check_freshness(base, md_path, docx_path):
    md_full = base / md_path
    docx_full = base / docx_path
    if not md_full.exists() or not docx_full.exists():
        return None
    if docx_full.stat().st_mtime < md_full.stat().st_mtime:
        return f"STALE DOCX: {docx_path} is older than {md_path} — regenerate"
    return None


def resolve_path(item, base):
    """Resolve a path string relative to base."""
    p = Path(item)
    if p.is_absolute():
        return p
    return base / p


def main():
    parser = argparse.ArgumentParser(description="Content consistency checker")
    parser.add_argument("--manifest", required=True, help="Path to CONTENT_MANIFEST.yaml")
    parser.add_argument("--base", default=None, help="Base directory for relative paths (default: cwd)")
    args = parser.parse_args()

    manifest_path = Path(args.manifest).resolve()
    if not manifest_path.exists():
        print(f"ERROR: Manifest not found: {manifest_path}")
        sys.exit(1)

    base = Path(args.base).resolve() if args.base else Path.cwd()

    with open(manifest_path) as f:
        manifest = yaml.safe_load(f)

    module = manifest.get("module", "unknown")
    title = manifest.get("title", "Untitled")
    print(f"Checking content manifest: {manifest_path}")
    print(f"Module: {module} — {title}")
    print(f"Base dir: {base}")
    print()

    errors = []
    warnings = []

    # 1. Check source files exist
    print("=== Source files ===")
    for s in manifest.get("sources", []):
        ok, err = check_file_exists(base, s["path"], f"source: {s['id']}")
        if err:
            errors.append(err)
        print(f"  [{'OK' if ok else 'MISSING'}] {s['path']}")
    print()

    # 2. Check derived files exist
    print("=== Derived files ===")
    for d in manifest.get("derived", []):
        ok, err = check_file_exists(base, d["path"], f"derived: {d['id']}")
        if err:
            errors.append(err)
        print(f"  [{'OK' if ok else 'MISSING'}] {d['path']}")
    print()

    # 3. Check referenced files exist
    print("=== Referenced files ===")
    # Build id -> path lookup from sources + derived
    id_to_path = {}
    for s in manifest.get("sources", []):
        id_to_path[s["id"]] = s["path"]
    for d in manifest.get("derived", []):
        id_to_path[d["id"]] = d["path"]

    for ref in manifest.get("references", []):
        content_id = ref["content"]
        if content_id in id_to_path:
            path = id_to_path[content_id]
            ok, err = check_file_exists(base, path, f"referenced: {content_id}")
            if err:
                errors.append(err)
            print(f"  [{'OK' if ok else 'MISSING'}] {content_id} -> {path}")
        else:
            print(f"  [??] {content_id} (no path mapped in manifest)")
    print()

    # 4. Check zip packages
    print("=== Zip packages ===")
    for pkg in manifest.get("packages", []):
        print(f"  Package: {pkg['id']} ({pkg['path']})")
        errs = check_zip_contents(base, pkg["path"], pkg.get("must_contain", []))
        errors.extend(errs)
        if not errs:
            print(f"    [OK] All expected files present")
    print()

    # 5. Check MD -> DOCX freshness
    print("=== MD -> DOCX freshness ===")
    for s in manifest.get("sources", []):
        if s.get("produces"):
            for derived_id in s["produces"]:
                for d in manifest.get("derived", []):
                    if d["id"] == derived_id and d["path"].endswith(".docx"):
                        w = check_freshness(base, s["path"], d["path"])
                        if w:
                            warnings.append(w)
                        print(f"  Checked: {s['path']} -> {d['path']}")
    print()

    # Summary
    print("=" * 60)
    if errors:
        print(f"ERRORS ({len(errors)}):")
        for e in errors:
            print(f"  - {e}")
    else:
        print("No errors found.")
    if warnings:
        print(f"WARNINGS ({len(warnings)}):")
        for w in warnings:
            print(f"  - {w}")
    else:
        print("No warnings.")
    print("=" * 60)

    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
