#!/usr/bin/env node
// measure.js — render one slide and report its geometry.
//
// Usage:
//   node measure.js --theme .vscode/ugm.css --mode body --n 8
//   node measure.js --theme .vscode/ugm.css --body samples/tight.html
//   node measure.js --theme path/to/newtheme.css --width 1280 --height 720 --body fragment.html
//
// Output: JSON { scrollHeight, available, overflow, elems: [{tag,height,lines,text}] }
//   scrollHeight  = rendered content height (px), including the theme's padding
//   available     = height - scrollHeight  (negative means overflow)
//   overflow      = scrollHeight > height
//   elems         = per-element height and rendered line count
//
// The slide is rendered at width x height with the theme CSS injected, so the
// numbers reflect that theme's fonts, line-heights and margins exactly.

const fs = require('fs');
const puppeteer = require(findPuppeteer());

function findPuppeteer() {
  const env = process.env.PUPPETEER_CORE_PATH;
  if (env && fs.existsSync(env)) return env;
  const home = process.env.HOME || process.env.USERPROFILE || '';
  const globs = [
    `${home}/.vscode/extensions/marp-team.marp-vscode-*/node_modules/puppeteer-core`,
    `${home}/.vscode-server/extensions/marp-team.marp-vscode-*/node_modules/puppeteer-core`,
    '/mnt/c/Users/*/.vscode/extensions/marp-team.marp-vscode-*/node_modules/puppeteer-core',
    '/usr/lib/node_modules/puppeteer-core',
    '/usr/local/lib/node_modules/puppeteer-core',
  ];
  const { execSync } = require('child_process');
  for (const g of globs) {
    try {
      const out = execSync(`ls -d ${g} 2>/dev/null`, {encoding:'utf8'}).trim().split('\n').filter(Boolean);
      if (out.length) return out.sort().pop();
    } catch (e) {}
  }
  try { return require.resolve('puppeteer-core'); } catch (e) {}
  console.error('puppeteer-core not found. Set PUPPETEER_CORE_PATH or: npm i -g puppeteer-core');
  process.exit(2);
}

function arg(name, def) {
  const i = process.argv.indexOf(name);
  return i >= 0 && i+1 < process.argv.length ? process.argv[i+1] : def;
}
function has(name) { return process.argv.includes(name); }

// Support multiple --theme flags (e.g. core.css + ugm.css for split themes)
const themePaths = [];
let i = process.argv.indexOf('--theme');
while (i >= 0) {
  if (i + 1 < process.argv.length) themePaths.push(process.argv[i + 1]);
  i = process.argv.indexOf('--theme', i + 1);
}
if (themePaths.length === 0) { console.error('missing --theme <path-to-css>'); process.exit(2); }
const width = parseInt(arg('--width', '1280'), 10);
const height = parseInt(arg('--height', '720'), 10);
const bodyFile = arg('--body', null);
const mode = arg('--mode', 'body');
const n = parseInt(arg('--n', '1'), 10);
const browserPath = arg('--browser', process.env.CHROME_PATH || '/usr/bin/google-chrome');

if (themePaths.length === 0) {
  console.error('missing --theme <path-to-css>');
  process.exit(2);
}
const css = themePaths.map(p => fs.readFileSync(p, 'utf8')).join('\n');

function bodyText() {
  if (bodyFile) return fs.readFileSync(bodyFile, 'utf8');
  if (mode === 'body') return Array.from({length:n}, (_,i) => `<p>Line ${i+1} of body text at the theme's base size, line-height 1.2, in a single column.</p>`).join('\n');
  if (mode === 'h1') return Array.from({length:n}, (_,i) => `<h1>Heading ${i+1}</h1>`).join('\n');
  if (mode === 'h2') return Array.from({length:n}, (_,i) => `<h2>Subheading ${i+1}</h2>`).join('\n');
  if (mode === 'h3') return Array.from({length:n}, (_,i) => `<h3>Sub-subheading ${i+1}</h3>`).join('\n');
  if (mode === 'code') return `<pre><code>${Array.from({length:n}, (_,i) => `line ${i+1}: print("hello world")`).join('\n')}</code></pre>`;
  if (mode === 'list') return `<ul>${Array.from({length:n}, (_,i) => `<li>Bullet point ${i+1} with a moderate amount of text</li>`).join('')}</ul>`;
  console.error('unknown --mode', mode);
  process.exit(2);
}

const body = bodyText();
const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head>
<body style="margin:0;">
<section class="default" style="width:${width}px;box-sizing:border-box;margin:0;">
${body}
</section>
</body></html>`;

(async () => {
  const browser = await puppeteer.launch({ executablePath: browserPath, headless: 'new', args: ['--no-sandbox'] });
  const page = await browser.newPage();
  await page.setViewport({ width, height });
  await page.setContent(html, { waitUntil: 'domcontentloaded' });
  await new Promise(r => setTimeout(r, 2000)); // fonts
  const m = await page.evaluate((H) => {
    const s = document.querySelector('section');
    const elems = Array.from(s.querySelectorAll('h1,h2,h3,h4,h5,h6,p,li,pre,code,ul,ol,table,.card')).map(e => {
      const b = e.getBoundingClientRect();
      const range = document.createRange(); range.selectNodeContents(e);
      return { tag: e.tagName, height: Math.round(b.height), lines: range.getClientRects().length, text: (e.textContent || '').slice(0, 50).replace(/\s+/g, ' ') };
    });
    return { scrollHeight: s.scrollHeight, available: H - s.scrollHeight, overflow: s.scrollHeight > H, elems };
  }, height);
  console.log(JSON.stringify(m, null, has('--pretty') ? 2 : 0));
  await browser.close();
})();
