# Content Consistency Protocol for DAT7417

## Why errors happened

1. **Zip files were created once and never regenerated.** When new files were added to the starter folder (e.g., `generate_feedback_data.py`, `cityride_feedback_messy.csv`), the zip files still contained the old snapshot. No step in the workflow checked that zips matched folders.

2. **No manifest tracked relationships.** When `cityride_feedback_messy.csv` was mentioned in the assessment brief and combined assessment, there was no system to verify that the file actually existed in the starter folder or was included in the zip.

3. **Markdown and DOCX were edited independently.** The assessment brief DOCX was edited directly (via python-docx) while the combined assessment was edited as markdown and converted. Changes in one did not propagate to the other.

4. **No pre-release checklist.** There was no automated or manual gate that said "before releasing, verify X, Y, Z."

---

## What is now in place

### 1. Content Manifest (`CONTENT_MANIFEST.yaml`)
- Maps every source file, derived file, zip package, and cross-reference.
- Lives at: `tools/content-manifest/CONTENT_MANIFEST.yaml`
- When you add, remove, or rename a file, update this manifest.

### 2. Verification Script (`verify_content.py`)
- Reads the manifest and checks:
  - All derived files exist on disk
  - All referenced files exist
  - Zip packages contain all expected files
  - MD -> DOCX files are fresh (DOCX newer than MD)
  - Source files exist
- Run: `python tools/content-manifest/verify_content.py`
- Exit code 0 = all clear, exit code 1 = errors found

### 3. Protocol: Before every release

```
Step 1: Edit source files (MD, PY, YAML)
Step 2: Regenerate derived files (DOCX from MD, CSV from PY)
Step 3: Update CONTENT_MANIFEST.yaml if files were added/removed
Step 4: Run verify_content.py — must pass with 0 errors
Step 5: Regenerate zip files
Step 6: Run verify_content.py again — must pass
Step 7: Commit and push
```

### 4. Rules

- **Never edit a DOCX directly without updating the MD.** If both exist, the MD is the source of truth and the DOCX is derived.
- **Never add a file to a folder without updating the manifest.** The manifest is the single source of truth for what should be where.
- **Always regenerate zips after any file change.** Zips are release artifacts, not source files.
- **Run verify_content.py before every commit.** If it fails, fix the issue before committing.

### 5. How to extend

To add a new content piece:
1. Add it to the appropriate section in `CONTENT_MANIFEST.yaml` (sources, derived, references, or packages).
2. If it's a new file in the starter folder, add it to the `must_contain` list of `starter_zip`.
3. If it's referenced in docs, add it to the `references` section.
4. Run `verify_content.py` to confirm everything is consistent.
5. Regenerate zips and run `verify_content.py` again.

---

## Quick reference

| Task | Command |
|------|---------|
| Verify consistency | `python tools/content-manifest/verify_content.py` |
| Convert MD to DOCX | `python tools/docx-tools/md_to_docx.py <input.md> <output.docx>` |
| Regenerate starter zip | `cd assignments && zip -r A001_Part2_Starter.zip A001_Part2_Starter/` |
| Regenerate release zip | `cd assignments && zip -r DAT7417_A001_Release.zip docs/ A001_Part2_Starter/` |