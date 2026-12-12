#!/usr/bin/env node
// chars.js — how many characters fit on one line for a given tag and theme.
//
// Usage:
//   node chars.js --theme .vscode/ugm.css --tag p --unit "M"
//   node chars.js --theme .vscode/ugm.css --tag code --unit "a"
//
// Output: JSON { tag, unit, maxCharsOneLine, width, height }
//   maxCharsOneLine = largest n such that unit.repeat(n) fits in the content width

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

const themePaths = [];
let ti = process.argv.indexOf('--theme');
while (ti >= 0) {
  if (ti + 1 < process.argv.length) themePaths.push(process.argv[ti + 1]);
  ti = process.argv.indexOf('--theme', ti + 1);
}
if (themePaths.length === 0) { console.error('missing --theme <path-to-css>'); process.exit(2); }
const tag = arg('--tag', 'p');
const unit = arg('--unit', 'M');
const width = parseInt(arg('--width', '1280'), 10);
const browserPath = arg('--browser', process.env.CHROME_PATH || '/usr/bin/google-chrome');

if (themePaths.length === 0) { console.error('missing --theme'); process.exit(2); }
const css = themePaths.map(p => fs.readFileSync(p, 'utf8')).join('\n');

(async () => {
  const browser = await puppeteer.launch({ executablePath: browserPath, headless: 'new', args: ['--no-sandbox'] });
  const page = await browser.newPage();
  await page.setViewport({ width, height: 720 });
  async function w(n) {
    const body = `<${tag}><span style="white-space:nowrap">${unit.repeat(n)}</span></${tag}>`;
    const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body style="margin:0;"><section class="default" style="width:${width}px;box-sizing:border-box;margin:0;">${body}</section></body></html>`;
    await page.setContent(html, { waitUntil: 'domcontentloaded' });
    await new Promise(r => setTimeout(r, 2000));
    return await page.evaluate(() => {
      const e = document.querySelector('section > * > span');
      const r = e.getBoundingClientRect();
      return { width: Math.round(r.width), height: Math.round(r.height) };
    });
  }
  let lo = 1, hi = 200;
  while (lo < hi) {
    const mid = Math.floor((lo + hi + 1) / 2);
    const r = await w(mid);
    if (r.width <= width - 120) lo = mid; else hi = mid - 1;  // 120 = 2*60 padding
  }
  const r = await w(lo);
  console.log(JSON.stringify({ tag, unit: unit.slice(0, 12), maxUnitsOneLine: lo, chars: lo * unit.length, width: r.width, height: r.height }));
  await browser.close();
})();
