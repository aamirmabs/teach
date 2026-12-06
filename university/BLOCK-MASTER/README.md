# BLOCK-MASTER

Scaffold for one 5-week block module. Do not teach from this folder — copy it.

```shell
cp -r university/BLOCK-MASTER "university/COM0000-Module-Name"
```

Then:
  1. Rename the module folder to `<CODE>-<Short-Name>`, e.g. `COM4402-Programming`.
     Use the code the university uses, and keep the name short — it becomes a path.
  2. Delete the weeks, days and sessions you do not use. 5 weeks x 2 days x 3
     sessions is a full block; a typical module uses W1-W5, D1-D2, S1-S2.
  3. Rename each `01-topic.md` to its real topic, numbered in teaching order:
     `01-introduction.md`, `02-why-python.md`, `03-tutorial-guide.md`.
  4. Add a second topic as `02-<slug>.md` in the same session folder. Two files
     means 01 and 02; three means 01, 02, 03.
  5. Update the `header:` line in every deck with the real code and module name.

## Shape

```
<CODE>-<Name>/
  assignments/            briefs + templates, one folder per assignment
  references/             handouts and cheat sheets readers keep
  W1/
    D1/
      S1/
        01-topic.md       deck, named in teaching order
        02-second.md
        images/           images used by this session
        code-w1-s1/       code shown or written in this session
      S2/
    D2/
  W2/ ... W5/
```

Rules that keep it uniform:

  - Three levels of session nesting: week / day / session. No folder per deck.
  - A day normally has two sessions (pre-lunch, post-lunch); a third in the
    evening is allowed.
  - The session folder is the teaching unit: decks, images, code and exports all
    live in it, so a session can be copied or reused whole.
  - Code folders are named `code-w<week>-s<session>`, never a bare `code/`, so
    they stay searchable and distinct.
  - Exports (pdf/html) are not committed; regenerate them from the markdown.

## Deck front matter

```yaml
---
marp: true
header: "**University of Greater Manchester** (CODE: Module Name)"
footer: "W1 · D1 · S1 — Topic"
paginate: true
theme: ugm
size: 16:9
---
```
