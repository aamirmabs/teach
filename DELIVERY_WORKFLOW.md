# Delivery Workflow — Generated Files to Cloudflare R2

**Status:** PLANNED — not yet implemented. Top priority for next sprint.
**Owner:** Aamir
**Branch:** To be implemented on a dedicated branch (not yet created).

---

## Goal

Generate HTML and PDF files from Marp Markdown source documents and deliver them to students via stable URLs hosted on Cloudflare R2 (free tier). URLs are pasted into Moodle for student access. No Markdown files are given to students.

## Why R2 (not Pages, not GitHub)

- Cloudflare R2 free tier: 10GB storage, 1M writes, 10M reads per month. No egress fees. No file size limits (5TB per object).
- Cloudflare Pages free tier has a 25MB per-file limit and 500 builds/month — too restrictive for PDF-heavy teaching materials.
- GitHub is for source code and Markdown only. PDFs are binary artifacts and would bloat git repos past the 1GB soft limit.
- R2 is object storage with an S3-compatible API. Upload via rclone, aws cli, or Python boto3.

## Architecture

```
Source repo (GitHub)          Delivery (Cloudflare R2)
────────────────────          ────────────────────────
university/                   teach-delivery bucket
  COM4402/                      COM4402/
    W1/D1/S1/                     W1/D1/S1/
      01-introduction.md  ──►     01-introduction.html
                                  01-introduction.pdf
  DAT7417/                      DAT7417/
    W1/D1/S1/                     W1/D1/S1/
      01-flowcharts.md    ──►     01-flowcharts.html
                                  01-flowcharts.pdf
  .vscode/                      (themes stay in source repo only)
    core.css
    ugm.css
    themes/
      midnight-console.css
```

URL pattern: `https://pub-<bucket-id>.r2.dev/<MODULE>/<WEEK>/<DAY>/<SESSION>/<filename>.<ext>`

Example: `https://pub-xxx.r2.dev/COM4402/W1/D1/S1/01-introduction.html`

## Generation Pipeline

A script (to be written) that:

1. **Discovers** all `.md` files under `university/` that have `marp: true` in front matter.
2. **Renders** each to HTML and PDF using Marp CLI with the appropriate theme flags:
   ```
   marp <file>.md --html --pdf --theme-set .vscode/core.css --theme-set .vscode/ugm.css --theme-set .vscode/themes/midnight-console.css --theme <theme-name> -o <output-path>
   ```
3. **Writes** output to a local staging directory mirroring the R2 key structure.
4. **Uploads** changed files to R2 (skip unchanged files — compare by hash or size).
5. **Cleans up** stale files in R2 whose source `.md` no longer exists.
6. **Generates** a `manifest.json` listing all files with source commit hash and generation timestamp.
7. **Commits and pushes** the manifest to a delivery index repo (optional).

## Cache-Busting Strategy

- Keep filenames stable (do not version filenames).
- Append a query parameter to Moodle URLs: `?v=20261207`
- When a file is regenerated, update the `?v=` value in Moodle.
- Alternatively, use Cloudflare cache purge API to invalidate specific URLs.

## Stale File Cleanup

- The script maintains a list of expected output keys based on current source files.
- Any key in R2 not in the expected list is deleted.
- This prevents orphaned files from renamed or deleted source documents.

## Export Format Rules

Not all documents need both HTML and PDF. The generation script must respect per-document format preferences:

- **Default:** Generate both HTML and PDF.
- **PDF-only:** Documents like worksheets, activity sheets, and exercise handouts should be PDF-only. No HTML needed.
- **HTML-only:** (Reserved for future use — e.g., interactive pages.)

### How to specify

Add an `export` field to the Markdown front matter:

```yaml
---
marp: true
theme: ugm
export: pdf-only   # or "html-only" or "both" (default)
---
```

If no `export` field is present, default to `both`.

### Detection rules (fallback if front matter is missing)

- Files in a `worksheets/`, `activities/`, or `exercises/` directory → PDF-only
- Files with "worksheet" or "activity" in the filename → PDF-only
- All other files → both

### Output naming

- HTML: `<filename>.html`
- PDF: `<filename>.pdf`
- PDF-only documents: only `<filename>.pdf` is generated and uploaded.

To avoid GitHub size limits, use one repo per module:
- `aamirmabs/teach-com4402` — COM4402 module (Markdown + themes)
- `aamirmabs/teach-dat7417` — DAT7417 module (Markdown + themes)
- `aamirmabs/teach-themes` — shared theme CSS (core.css, ugm.css, midnight-console.css, etc.)

All repos upload to the same R2 bucket under their module prefix.

## PDF Considerations

- Marp PDFs can be large (image-heavy decks: 5-20MB). R2 has no file size limit.
- PDFs are binary — do not store in git. Generate and upload to R2 only.
- Consider compressing PDFs with `gs` (Ghostscript) or `qpdf` before upload if size is a concern.
- Cloudflare R2 serves PDFs with correct Content-Type automatically.

## Access Control

- R2 public buckets are fully public. Anyone with the URL can download.
- For teaching materials this is acceptable (no sensitive data).
- If access control is needed later, use Cloudflare Workers with auth in front of R2.

## Tools (all free)

- Marp CLI: HTML/PDF generation
- rclone: upload to R2 (free, supports R2 natively)
- aws cli: alternative upload tool (free, works with R2 S3 API)
- Python boto3: alternative upload tool (free)
- Cloudflare wrangler: manage R2 buckets and objects (free)

## Implementation Checklist

- [ ] Create Cloudflare account (free)
- [ ] Create R2 bucket: teach-delivery
- [ ] Enable public access on bucket
- [ ] Note the public URL prefix (pub-xxx.r2.dev)
- [ ] Write generation script (discover → render → stage → upload → cleanup → manifest)
- [ ] Test with one module (COM4402 W1 D1 S1)
- [ ] Verify PDF and HTML render correctly in browser
- [ ] Verify URLs work in Moodle
- [ ] Add cache-busting query params to Moodle links
- [ ] Set up CI (GitHub Actions) to auto-regenerate on push to main
- [ ] Document the workflow in AGENTS.md or a skill

## Open Questions

- Should the generation script live in the source repo or a separate tools repo?
- Should PDFs be generated for every deck, or only on request?
- Should there be a student-facing index page listing all available files?
- How to handle theme selection per deck (theme: ugm vs theme: midnight-console)?

---

**Priority:** HIGH — to be implemented before the next teaching block.
**Estimated effort:** 1-2 days for script + testing.
**Dependencies:** Cloudflare account setup (5 minutes), R2 bucket creation (2 minutes).
