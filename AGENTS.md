# AGENTS.md — teaching repository

One place for everything Aamir teaches: university modules and self-run teaching.
Marp markdown decks, one shared CSS core, exports regenerated on demand.

Repo: github.com/aamirmabs/teach (branch `main`).
Host path: /mnt/c/Code/teaching (Windows: C:\Code\teaching).

Keep this file true. If you change the structure, the theme or the conventions,
change them here in the same commit.

---

## 1. Two audiences, one machinery

  university/    UGM block modules (5-week blocks) and UGM outreach (open day).
                 Theme: ugm.
  independent/   Everything taught outside the university — workshops, community
                 sessions, social video. Same layouts, its own themes.

The deck machinery is identical in both: Marp + a `@theme` css + front matter.
Only the palette changes.

---

## 2. Structure

```
teaching/
├── .vscode/
│   ├── ugm.css                  the University theme (theme name: ugm)
│   └── settings.json            markdown.marp.themes -> .vscode/ugm.css
├── style-guide/
│   └── master-layout.md         living reference: every slide class in use
├── shared/                      gifs/ images/ logos/ memes/ — used by any deck
├── university/
│   ├── BLOCK-MASTER/            scaffold to duplicate per new module
│   ├── open-day/
│   ├── COM4402-Programming/
│   └── DAT7307-Programming-for-Data-Analysis/
└── independent/
```

Module folder name = `<CODE>-<Short-Name>`, the code the university uses. There
will be many of these; the code is the sort key.

### Module internal shape — three levels, then files

```
COM4402-Programming/
  assignments/                  briefs + templates, one folder per assignment
  references/                   handouts and cheat sheets, plain markdown
  W1/
    D1/
      S1/
        01-introduction.md
        02-why-python.md
        03-tutorial-guide.md
        images/
      S2/
        01-flowcharts-intro.md
        02-flowcharts-practice.md
        images/
    D2/
      S1/
        01-flowchart-tools.md
        02-flowcharts-continued.md
```

  - Exactly three levels of nesting: **week / day / session**. There is no
    folder per deck. Adding a fourth level is a mistake.
  - A day normally holds two sessions (pre-lunch, post-lunch), occasionally a
    third in the evening.
  - A session holds its decks, numbered in teaching order: 01, 02, 03. Two decks
    means 01 and 02 in the same folder.
  - `images/` holds the images used by that session.
  - `code-w<week>-s<session>` holds code shown or written in the session. Never
    a bare `code/` — the name must be unique and searchable.
  - The session folder is the reusable unit: copy it into another module and
    everything comes with it.
  - Exports (pdf/html) are gitignored and regenerated, never edited.

---

## 3. The theme (ugm)

`.vscode/ugm.css`, hooked in by `.vscode/settings.json`:

```json
{ "markdown.marp.themes": [".vscode/core.css", ".vscode/ugm.css", ".vscode/themes/midnight-console.css"] }
```

`/* @theme ugm */` → imports Marp `default` → imports Fraunces + Lexend Deca
from Google Fonts (so a first offline render falls back to Georgia/Arial).

Tokens (the `:root` band at the top of the file):

  Colour roles (7): --color-ground --color-surface --color-ink --color-primary
  --color-deep --color-highlight --color-accent
  Supporting: --color-accent-1 --color-accent-2
  Numeric grey scale: --grey-50 .. --grey-900
  Legacy aliases: --color-black --color-white
  Font tokens: --font-heading --font-body --font-mono --font-display --font-script

Slide classes: `title`, `default`, `invert`, `gradient`, `funky`,
`split`, `heading-minimal`, `heading-funky`, `heading-formal`, `heading-modern`.
(`lead` comes from Marp default, not from this file.)

Atoms: `.card` (+ `accent-cambridge` / `accent-naples` / `accent-azul`),
`.highlight-*`, `.text-*`, `.bg-*`, `.inline-images`, styled tables, blockquote.

Image sizing by alt-text keyword, no class needed:
`center` `left` `right` `top-right` `bottom-center`
`small` 200px · `medium` 400px · `large` 80% max 800px · `square` 300×300 cover

---

## 3b. Theme architecture (core + palettes)

Layout core lives in `.vscode/core.css` (`@theme core`). Theme files
(`.vscode/ugm.css`, `.vscode/themes/*.css`) declare `@theme <name>`,
`@import-theme "core"`, Google Fonts, and a `:root` token band. One-line
theme swap: change `theme: <name>` in the deck front matter.

Registered themes (in `.vscode/settings.json`):
  - `ugm` — University of Greater Manchester (Ox Blue palette)
  - `midnight-console` — dark, technical (cyan/amber on navy)

To add a new theme: copy `.vscode/themes/midnight-console.css`, change
`@theme` name, fonts, and `:root` tokens. Layout core is shared.

---

## 4. CSS rules — one core, many palettes

There is exactly ONE layout implementation. A domain theme (AI, finance, ...)
is that file with a different `@theme` name and different `:root` tokens.
Columns, sections, layouts, cards and image sizing are shared by every theme.

Why this rule exists: the repo previously held three copies of ugm.css. The
newer copy replaced the flex `.columns` block with a grid `.cols` system, and the
older copies silently lost every two-column layout when opened against the new
theme. Never fork the layout rules again.

  - The legacy `.columns` class is GONE. Do not reintroduce it and do not keep a
    compatibility alias. The equivalent is `.cols cols-2-eq`.
  - New layout ability goes in the core, not in a module.
  - Deck-level tweaks go in a `<style scoped>` block on that slide, never in a
    second css file.

Column grid (all defined in ugm.css):

  `.cols` container · `.cols-2-eq` · `.cols-12` · `.cols-21` · `.cols-13` ·
  `.cols-31` · `.cols-3` · `.cols-121` · `.cols-211` · `.cols-112`
  alignment: `.align-top`/`.align-center`/`.align-bottom` ·
  `.h-left`/`.h-center`/`.h-right`

Aspect ratios: only 16:9 is supported today. 9:16, 16:10 and 1:1 are planned so a
deck can double as social video. Do not write layout rules that assume 16:9, and
remember `size:` in front matter is set per deck.

---

## 5. Deck conventions

```yaml
---
marp: true
header: "**University of Greater Manchester** (COM4402: Programming)"
footer: "W1 · D1 · S1 — Topic"
paginate: true
theme: ugm
size: 16:9
---
```

  - `header`: institution in bold, then `(CODE: Module Name)`. Outside work keeps
    the slot with its own wording (see university/open-day).
  - `footer`: position and topic, or the session title.
  - `theme` always matches the audience. Never hardcode a colour in a deck.
  - The opener slide uses `<!-- _class: title -->`.
  - Two-column content is raw HTML divs, never a markdown table.
  - Code is fenced; live-coding slides are normal; GIFs and emoji are fine in
    teaching decks.
  - File name is the topic, numbered: `01-python-io.md`.
  - Line endings are CRLF (Windows drive). Do not normalise them in a content
    commit — it turns a one-line fix into a whole-file diff.

---

## 6. Build and delivery

  - Export runs from the VS Code Marp extension (preview → export). PDF needs the
    extension's bundled Chrome. No CLI, no CI.
  - `.pdf` and `.html` are gitignored. Regenerate per deck before delivery; never
    treat an existing export as evidence of current content.
  - Per-lesson ZIP goes to Moodle.
  - Assignment briefs live in the module's `assignments/`; handouts students keep
    live in `references/`.

---

## 7. Provenance — what came from where

Imported 2026-12-05. Source repositories untouched and frozen:

  C:\Code\uni\COM4402-Sessions  →  university/COM4402-Programming
    32 session decks → W1-W4 / D1-D2 / S1-S2
    18 images → their session `images/` folders
    code → W2/D1/S1/code-w2-s1
    W2/errors.md (plain markdown handout, no Marp front matter) → references/
    assignments/ (md + docx + txt templates)
    NOT copied: .venv, .idea, __pycache__, .pytest_cache, *.pdf, *.html, *.zip

  C:\Code\uni\DAT7307  →  university/DAT7307-Programming-for-Data-Analysis
    one welcome deck → W1/D1/S1/01-welcome.md, now sitting in a full W1-W5
    scaffold. The source's topic-named week folders (W1-ProblemSolvingBasics …)
    were not carried over; plain W/D/S wins on consistency.

  open-day/ → university/open-day/ ; nine `../shared` refs rewritten to `../../shared`
  .vscode/layout/master-layout.md → style-guide/master-layout.md
  old BLOCK-MASTER (125 stubs, one per session at four levels) → regenerated at
  three levels with `assignments/` and `references/`

Changes made during the import, all deliberate:

  - 61 `class="columns"` across 14 decks (one written `class = "columns"`)
    converted to `class="cols cols-2-eq"`.
  - master-layout.md converted, plus a "Column Grid" reference slide.
  - `.bg-naples` regained its missing leading dot.
  - `pre` and `section.invert pre` text colour aligned with their `pre code`
    colour, so bare text in a `<pre>` is no longer near-invisible.
  - DAT7307 welcome deck: mailto corrected from A.Stephenson to A.Abbas.
  - COM4402's two uncommitted .py files committed in the source repo first
    (wip commit 95d4675) so nothing depended on an uncommitted working tree.
  - Path spelling normalised: flocharts → flowcharts, psuedocode → pseudocode,
    flowgarithm → flowgorithm. Deck content untouched.

---

## 8. Traps

  - A deck opened in a folder without `.vscode/settings.json` silently renders
    with Marp's default theme — looks broken, not obviously "wrong theme".
  - `theme: ugm` with no registered theme = the same silent fallback.
  - Google Fonts `@import` means offline renders lose Fraunces and Lexend Deca.
  - Marp `size:` and the CSS have no shared source of truth. Changing `size:` per
    deck is how a deck stops fitting its layout.
  - `img[alt*="right"]` matches any alt text containing "right" — careful with
    words like "copyright" in alt text.
  - A session is the unit of reuse. Avoid image refs that climb out of the
    session folder; today exactly one does (the flowchart symbol table, shared by
    W1/D1/S1 and W1/D2/S1) and that is tolerable, not a pattern to copy.

---

## 9. Next known work

  - Aspect-ratio variants: 9:16, 16:10, 1:1 for social video, alongside 16:9.
  - Core/theme split: today one file with a token band. When the second theme
    arrives it becomes `themes/<name>.css` + a shared core via `@import-theme`.
  - `university/open-day/test.md` is a throwaway CSS probe, kept on purpose for
    now; decide whether it stays.

---

## 10. Content rules: single source of truth

Everything that decides how content is written, and that instructs agents, lives
on `main` and is edited on the `soul` branch only:

  AGENTS.md                                      structure, theme, conventions
  CLAUDE.md                                      points agents at AGENTS.md
  content-rules/PEDAGOGY.md                      how we think about learners and introduce concepts
  content-rules/CONTENT-WRITING.md               how decks, code files, sheets and activities are written
  content-rules/CURRICULUM-DESIGN-FRAMEWORK.md   module, week and day plan structure, plus the quality rubric
  style-guide/                                   slide layouts

Read order before generating content: AGENTS.md, PEDAGOGY.md, CONTENT-WRITING.md,
SLIDE-CAPACITY.md, then the framework.

Branches:

  main        clean. Receives only completed module merges and completed soul
              updates. Never edited directly.
  soul        the only branch where AGENTS.md, CLAUDE.md and content-rules/
              are edited. When a soul update is complete, merge soul -> main.
  COM4402     module content. Pulls soul updates via git merge main.
  DAT7417     module content. Pulls soul updates via git merge main.

Workflow:

  - Soul work: switch to soul, edit, commit, push. When complete, merge
    soul -> main and push. Module branches then pull main.
  - Module work: switch to COM4402 or DAT7417, edit content, commit, push.
    When a module is complete, merge module -> main and push.
  - Module branches pull soul updates with git checkout <branch> && git merge main.
  - Never edit content rules on a module branch. A copy edited on a branch will
    conflict or be overwritten.
  - An agent that finds a gap while working on a module branch reports it to
    the owner instead of patching it locally.

Hard rules (details in content-rules/):

  - Never use em dashes in generated content.
  - Provided code files are numbered `NN_name.py` in the order they are used.
  - Run every code sample and quote real output.
  - No placeholders in student-facing files unless the owner is told.
