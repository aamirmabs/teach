# HANDOVER — teaching repository

Written 2026-12-05 at commit b64f40e. Hand this file to any agent picking up the
work. AGENTS.md is the standing rulebook; this is the state of play.

---

## 1. Where things are

  Repo     github.com/aamirmabs/teach, branch main
  Local    /mnt/c/Code/teaching        (Windows: C:\Code\teaching)
  Both     AGENTS.md (rules) and README.md (structure + generator) sit at the root.

  Status   4 commits ahead of origin, 0 behind, NOT pushed. Working tree clean.
  Commits  ab884ca  import COM4402 + DAT7307, university/ + independent/ split
           19d009a  flatten to 3 levels, rename module, scaffolds, AGENTS.md
           db89bab  tools/build.py
           b64f40e  merge of origin/main's open-day update (see §7)

---

## 2. What exists now

```
teaching/
  .vscode/core.css            layout core (@theme core) — shared by all themes
  .vscode/ugm.css             UGM theme (@theme ugm) — token band + font import
  .vscode/themes/             per-domain themes (midnight-console, ...)
  .vscode/settings.json       markdown.marp.themes -> core.css, ugm.css, midnight-console.css
  style-guide/                master-layout.md, every slide class + the column grid
  shared/                     gifs images logos memes; referenced ../../shared/ from a module
  university/
    BLOCK-MASTER/           scaffold, cp -r per module; README explains what to rename
    open-day/               open-day-26-Feb.md (up to date), test.md (throwaway probe)
    COM4402-Programming/    32 decks, W1-W4, assignments/, references/
    DAT7307-Programming-for-Data-Analysis/   full W1-W5 scaffold, welcome deck in W1/D1/S1
  independent/              empty + README describing the theme plan
  tools/build.py            batch PDF/HTML export via marp-cli
  tools/measure/            slide capacity measurement (measure.js, chars.js, report.py)
```

  49 exportable decks in total (markdown with `marp: true`), plus ~60 scaffold
  stubs and two non-deck handouts (`04-tutorial-worksheet.md`, `error-cheatsheet.md`).

  Deck path model — THREE levels then files, never a folder per deck:

```
W1/D1/S1/01-introduction.md
W1/D1/S1/02-why-python.md
W1/D1/S1/images/
W1/D1/S1/code-w1-s1/
```

---

## 3. Locked decisions — do not undo without asking

  1. One CSS file, no second family. The legacy `.columns` class is deleted and
     must not come back. It is `.cols cols-2-eq` now. 61 occurrences were
     converted across 14 decks.
  2. A domain theme (AI, finance) changes only the `:root` token band and the
     `@theme` name. Layouts, sections, cards and image sizing are shared.
  3. Three levels. Adding a folder per deck again is a regression.
  4. Exports (pdf/html) are gitignored and regenerated, never edited.
  5. Session folder is the reusable unit; code folders are `code-w<week>-<session>`.
  6. Module folder is `<CODE>-<Short-Name>` — `COM4402-Programming`, not
     `COM4402-Programming-with-Python`.
  7. Plain copy for git history, not subtree. Source repos stay frozen.

---

## 4. Pending decisions (owner: Aamir)

  A. Publishing for stable student URLs.  Parked deliberately.
     - Problem: Moodle currently holds uploaded files, so every correction means
       delete + re-upload, and same-name uploads misbehave.
     - Target: one stable URL per deck, pasted into Moodle once as a URL resource.
     - Verified URL behaviour (curl, real headers):
         github.com/…/blob/…        text/html          the GitHub page, not the file
         raw.githubusercontent.com  octet-stream (pdf) / text/plain (html)
         cdn.jsdelivr.net           application/pdf ✓ but text/plain for html ✗
         GitHub Pages               application/pdf ✓ and text/html ✓, no X-Frame-Options
       So GitHub Pages is the only free GitHub option that serves both correctly.
     - Unresolved branch: exports are gitignored, and Pages only serves committed
       files. Either (A) commit the exports, or (B) add a GitHub Action that runs
       tools/build.py into a gh-pages branch. (B) keeps the repo markdown-only and
       matches what Aamir said he wanted; ~10 lines of YAML, ~1 min lag.
     - Unresolved branch: Pages needs a public repo on the free tier, which makes
       the deck content publicly readable. Cloudflare Pages (private repo, public
       site) is the alternative if that is unacceptable.
     Do not implement either branch without an explicit decision.

  B. File order inside sessions.  Aamir will reorder some decks himself and then
     ask for renaming. Do not pre-emptively renumber.

---

## 5. Tooling that is verified working

  The VS Code Marp extension is a wrapper around a bundled marp-cli 4.5.0:

    ~/.vscode/extensions/marp-team.marp-vscode-3.6.1/node_modules/@marp-team/marp-cli/marp-cli.js

  Equivalent commands:

    marp deck.md --pdf  --theme-set .vscode/ugm.css --theme ugm --allow-local-files
    marp deck.md --html --theme-set .vscode/ugm.css --theme ugm

  --allow-local-files is mandatory or PDF export silently drops local images
  (measured: 337 KB without it, 8.6 MB with it, same deck).

  Batch: `python3 tools/build.py` (whole repo), `--html`, `--out site/`, or pass
  paths. It finds the bundled CLI, falls back to npx. Node + Chrome are installed
  on this machine (node v25.8.1, /usr/bin/google-chrome).

  Style guide deck: `python3 tools/build.py style-guide/master-layout.md`

---

## 6. Traps that already cost time

  - Marp NEVER renames on collision. It overwrites. A `-1`/`-2` suffix comes from
    a Windows Save-As or browser download dialog, or a OneDrive conflict copy.
    Disk evidence: the old COM4402 repo has 34 PDFs and zero `-1` files.
  - `bg-naples` had no leading dot for months and never worked. Fixed. Keep the dot.
  - `pre` and `section.invert pre` must keep their text colour aligned with
    their `pre code` colour. Do not "darken the invert block" on its own — `pre
    code` is dark navy, so that would break it.
  - Marp `size:` and the CSS have no shared source of truth.
  - Google Fonts `@import` means offline renders fall back to Georgia/Arial.
  - A deck opened without `.vscode/settings.json` renders in Marp's default theme
    and looks broken rather than obviously wrong.
  - `img[alt*="right"]` matches any alt containing "right" (e.g. "copyright").

---

## 7. Things that happened that you would not guess

  - The local clone was one commit behind origin. That commit ("open day export
    html", Feb 9) contained 209 lines of real open-day edits plus 5 new gifs. The
    consolidation had been built on the stale deck; b64f40e merges it and rewrote
    the 12 `../shared` refs to `../../shared`. If you pull on another machine, do
    it before editing the open-day deck.
  - COM4402's source repo had two uncommitted .py files of unclear authorship.
    They were committed there as 95d4675 before importing, so nothing depended on
    a dirty tree. `atm_refactor.py` is now a stub with no `deposit()`/`withdraw()`,
    so `test_atm_refactor.py` fails against it. Nobody has decided whether that
    stub is wanted.
  - DAT7307 was never committed upstream; its deck existed only on disk. It is now
    in git here. Its topic-named week folders (W1-ProblemSolvingBasics …) were
    dropped for plain W/D/S.
  - Path spelling was normalised at import: flocharts → flowcharts,
    psuedocode → pseudocode, flowgarithm → flowgorithm. Deck content untouched.

---

## 8. Known loose ends

  - `university/COM4402-Programming/W1/D1/S1/04-tutorial-worksheet.md` has no Marp
    front matter — it is a handout, not a deck, so build.py skips it. Either give
    it front matter or move it to `references/`.
  - `university/open-day/test.md` is a 286-byte CSS probe. Keep — Aamir asked for
    it to stay for now.
  - Aspect-ratio variants (9:16, 16:10, 1:1) are wanted for social video. Not
    started. Note the CSS says 16:9 in several places and front matter carries
    `size: 16:9`.
  - BLOCK-MASTER assumes 5 weeks x 2 days x 3 sessions. A third evening session is
    allowed; a module needing 3 teaching days would need the scaffold extending.
  - Nothing is pushed. Push only after Aamir confirms.

Completed in this pass (2026-12-06):
  - Phase 1: semantic variable rename, numeric grey scale, font tokens, class
    rename (ugm-* -> default/invert/gradient/funky), tokenised hardcoded colours.
  - Phase 2: core.css + theme files (ugm.css, midnight-console.css).
  - Phase 3: Midnight Console dark theme (cyan/amber on navy).
  - Phase 4: AGENTS.md, HANDOVER.md, README.md updated.
  - tools/measure/ upgraded for multi-theme injection.

---

## 9. First five minutes for a new agent

  cd /mnt/c/Code/teaching
  git log --oneline -5
  git status -sb                      # expect clean, ahead of origin
  sed -n '1,80p' AGENTS.md            # the rules
  python3 tools/build.py --html style-guide/master-layout.md   # prove the toolchain
  find university -name '*.md' | wc -l

  Then read §4 before touching publishing, and §5 before touching exports.

---

## 10. Where the rest of the knowledge lives

  - AGENTS.md — structure, theme inventory, conventions, CSS rules, provenance.
  - Hermes skill `marp-presentation-workflow` — the same facts in skill form,
    including the path map and the CSS-generation history.
  - Frozen source repos: C:\Code\uni\COM4402-Sessions, C:\Code\uni\DAT7307.
    Read-only reference; do not edit.
