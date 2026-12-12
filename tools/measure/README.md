# tools/measure — slide capacity measurement

Reusable harness for measuring how much content fits on a Marp slide under a given
theme. Used to produce the capacity numbers in AGENTS.md and HANDOVER.md, and to
re-derive them for any new theme (AI, finance, ...) without reinventing the wheel.

## What's here

  measure.js    Render one slide, report scrollHeight/available/overflow + per-element
                heights and line counts.
  chars.js      Binary-search the number of characters that fit on one line for a
                given tag + character (or string).
  report.py     Run the full battery for a theme and emit a Markdown capacity report.
  samples/      tight.html, default.html, relaxed.html — concrete layout templates.

## Dependencies

  - Node.js
  - puppeteer-core (from the Marp VS Code extension, or `npm i -g puppeteer-core`)
  - A Chromium/Chrome binary (default /usr/bin/google-chrome; override with
    --browser or CHROME_PATH)

The scripts find puppeteer-core automatically: PUPPETEER_CORE_PATH env, the Marp
extension's node_modules, then global node_modules.

## Quick start

  # capacity report for the university theme
  python3 tools/measure/report.py --theme .vscode/ugm.css

  # write it to a file
  python3 tools/measure/report.py --theme .vscode/ugm.css --out docs/ugm-capacity.md

  # measure one slide
  node tools/measure/measure.js --theme .vscode/ugm.css --body tools/measure/samples/tight.html

  # chars per line
  node tools/measure/chars.js --theme .vscode/ugm.css --tag p --unit "M"

  # a brand-new theme
  python3 tools/measure/report.py --theme .vscode/themes/ai.css --out docs/ai-capacity.md

## How it works

  1. The theme CSS is injected into a 1280x720 (or --width/--height) <section>
     styled like a Marp slide, rendered headless in Chrome.
  2. measure.js reads scrollHeight (content height) and compares it to the slide
     height: available = height - scrollHeight; overflow if available < 0.
  3. Per-element heights come from getBoundingClientRect; line counts from
     Range.getClientRects().
  4. chars.js binary-searches the longest run of a unit string that fits on one
     line (white-space: nowrap span, width <= content width).
  5. report.py sweeps body / bullets / code to find the largest N that still fits,
     and emits the Markdown table.

## Rules of thumb (ugm theme, 16:9)

  - Body line ~60 mixed-case chars; h1 ~28, h2 ~33, h3 ~40; code ~97 (monospace).
  - Per-element heights: h1 129, h2 103, h3 92, body para 48 (32 text + 16 margin),
    bullet 32, code line 23 + 30 base.
  - Ceilings: 10 body lines, 24 code lines, 16 bullets under an h2, 11 bullets
    under h1 + lead, 14 code lines alongside 4 bullets.
  - Tight ~90-95% fill, default ~70-80%, relaxed ~50-60%. Never exceed 90%.
  - Keep the bottom 50 px clear (footer/page number).

## When you add a new theme

  1. Create .vscode/themes/<name>.css with a new @theme name and new :root tokens.
     Keep the layout rules identical (see AGENTS.md §4).
  2. Run: python3 tools/measure/report.py --theme .vscode/themes/<name>.css
     --out docs/<name>-capacity.md
  3. Commit both the CSS and the report. The report is the evidence that the theme
     still fits the same content budgets; if it doesn't, the layout rules drifted.
