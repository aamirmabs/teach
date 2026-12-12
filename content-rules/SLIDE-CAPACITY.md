# SLIDE-CAPACITY.md: content density limits

Measured via tools/measure/ (render headless, compare scrollHeight to slide height).
UGM theme, 16:9, 1280x720. Keep the bottom 50px clear (footer/page number).

## Chars per line

- Body: ~60 mixed-case chars
- h1: ~28
- h2: ~33
- h3: ~40
- Code: ~97 (monospace)

## Per-element heights

- h1: 129px
- h2: 103px
- h3: 92px
- Body paragraph: 48px (32 text + 16 margin)
- Bullet: 32px
- Code line: 23px + 30px base

## Ceilings

- 10 body lines
- 24 code lines
- 16 bullets under an h2
- 11 bullets under h1 + lead
- 14 code lines alongside 4 bullets

## Fill targets

- Tight: ~90-95%
- Default: ~70-80%
- Relaxed: ~50-60%
- Never exceed 90%

## Other themes

For themes other than UGM, re-derive with tools/measure/report.py and commit the
report alongside the theme CSS. The report is the evidence that the theme still
fits the same content budgets; if it doesn't, the layout rules drifted.