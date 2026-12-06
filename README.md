# teaching

Everything taught, in one repository. Marp markdown decks, one shared theme,
regenerated to PDF/HTML per session as needed.

Agent instructions live in AGENTS.md — read that before editing anything here.

## Layout

```
teaching/
├── .vscode/
│   ├── core.css             shared layout core (@theme core)
│   ├── ugm.css              UGM theme (@theme ugm)
│   ├── themes/              per-domain themes (midnight-console, ...)
│   └── settings.json        markdown.marp.themes hook
├── style-guide/             master-layout.md — living "copy this slide" reference
├── shared/                   gifs images logos memes, used by any deck
├── university/
│   ├── BLOCK-MASTER/        scaffold — duplicate this per module
│   ├── open-day/
│   ├── COM4402-Programming/
│   └── DAT7307-Programming-for-Data-Analysis/
├── independent/             self-run teaching, own themes
├── tools/build.py           batch PDF/HTML export via marp-cli
└── tools/measure/           slide capacity measurement
```

## Module structure — three levels, then files

```
COM4402-Programming/
  assignments/               briefs + templates, one folder per assignment
  references/                handouts and cheat sheets (plain markdown, not decks)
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

  - Three levels: week / day / session. No folder per deck.
  - Decks inside a session are numbered in teaching order: 01, 02, 03.
  - A day normally holds two sessions (pre-lunch, post-lunch), occasionally a
    third in the evening.
  - The session folder is the unit you can copy, reuse or export whole.
  - Code folders are `code-w<week>-s<session>`; images sit in `images/`.

## Starting a new module

```
cp -r university/BLOCK-MASTER university/<CODE>-<Short-Name>
```

BLOCK-MASTER ships 5 weeks × 2 days × 3 sessions with a placeholder deck in each,
plus `assignments/` and `references/`. Its README explains exactly what to rename
and delete. Rename the module folder to the university's code, e.g.
`COM4402-Programming`.

## Deck front matter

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

## Building

Exports run from the VS Code Marp extension (preview sidebar → export). PDF needs
the extension's bundled Chrome. No CLI, no CI. PDFs and HTML are gitignored —
they are regenerated from the markdown, never edited.

---

## Appendix: BLOCK-MASTER generator

```shell
for W in 1 2 3 4 5; do
  for D in 1 2; do
    for S in 1 2 3; do
      DIR="BLOCK-MASTER/W${W}/D${D}/S${S}"
      mkdir -p "$DIR"
      cat > "$DIR/01-topic.md" <<EOF
---
marp: true
header: "**University of Greater Manchester** (CODE: Module Name)"
footer: "W${W} · D${D} · S${S} — Topic"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Topic Title

## W${W} · D${D} · S${S}

One line on what this session does.
EOF
    done
  done
done
```
