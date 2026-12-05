# teaching

Everything taught, in one repository. Marp markdown decks, one shared theme,
deployed to Moodle for university modules and exported to PDF/HTML for
everything else.

Agent instructions live in AGENTS.md — read that before editing anything here.

## Layout

```
teaching/
├── .vscode/                 ugm.css (the theme) + settings.json (the hook)
├── style-guide/             master-layout.md — living "copy this slide" reference
├── shared/                  gifs images logos memes, used by any deck
├── university/
│   ├── BLOCK-MASTER/        5-week block scaffold — duplicate this per module
│   ├── open-day/
│   ├── COM4402-Programming-with-Python/
│   └── DAT7307-Programming-for-Data-Analysis/
└── independent/             self-run teaching, own themes
```

## Module structure

A module is weeks, days, sessions, topics — in that order:

```
W1/D1/S1/01-introduction/01-introduction.md
W1/D1/S1/02-why-python/02-why-python.md
W1/D1/S1/code/                     ← code used in the session
W1/D1/S2/01-flowcharts-practice/01-flowcharts-practice.md
W1/D2/S1/01-pycharm-plugin/01-pycharm-plugin.md
```

A day normally holds two sessions (pre-lunch, post-lunch), occasionally a third.
A session can hold several topics; each topic is a folder holding its deck and
its own `images/`, so the topic folder is the unit you can move, export or reuse.

## Starting a new module

```
cp -r university/BLOCK-MASTER university/<CODE>-<Module-Name>
```

BLOCK-MASTER ships 5 weeks × 2 days × 3 sessions, each with one `01-topic`
placeholder deck already carrying the correct front matter. Rename the topic
folders, delete the days you do not use. There is a generator at the bottom of
this file if you would rather regenerate the shape.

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
the extension's bundled Chrome. There is no CLI build and no CI.

---

## Appendix: BLOCK-MASTER generator

```shell
for W in 1 2 3 4 5; do
  for D in 1 2; do
    for S in 1 2 3; do
      DIR="BLOCK-MASTER/W${W}/D${D}/S${S}/01-topic"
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
