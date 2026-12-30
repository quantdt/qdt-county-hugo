// Live tests of a QDT County site: keyboard, speed on a slow 4G connection, and
// attack entries in the static search. The same script tests the Hugo site and
// the WordPress site.
//
// Usage:
//   CHROME_PATH=<path of Chrome or Edge> node tools/live_tests.js --site <address> --kind hugo|wordpress --out report.json
//
// Exit status 1 if a test fails.
'use strict';
const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');

const args = Object.fromEntries(process.argv.slice(2).reduce((acc, a, i, all) => (a.startsWith('--') ? acc.concat([[a.slice(2), all[i + 1]]]) : acc), []));
const SITE = (args.site || 'https://quantdt.github.io/qdt-county-hugo/').replace(/\/?$/, '/');
const KIND = args.kind || 'hugo';
const OUT = args.out || 'live-report.json';
const CHROME = process.env.CHROME_PATH || 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
const ROOT = path.resolve(__dirname, '..');
const lines = (f) => fs.readFileSync(path.join(ROOT, 'tests', f), 'utf8').split(/\r?\n/).filter((l) => l && !l.startsWith('#'));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const report = { site: SITE, kind: KIND, date: new Date().toISOString(), checks: [], speed: [], attacks: { refused: 0, total: 0, failures: [] }, normal: { results: 0, total: 0, failures: [] }, csp: [] };
let failed = 0;
function check(group, name, ok, detail) {
  report.checks.push({ group, name, ok, detail: detail || '' });
  if (!ok) { failed++; console.log(`FAIL ${group}: ${name} ${detail || ''}`); }
}

async function newPage(browser) {
  const page = await browser.newPage();
  await page.setViewport({ width: 1366, height: 768 });
  page.on('console', (m) => { if (/Content Security Policy|Refused to/i.test(m.text())) { report.csp.push(m.text().slice(0, 200)); } });
  return page;
}

async function focused(page) {
  return page.evaluate(() => {
    const el = document.activeElement;
    if (!el || el === document.body) { return { tag: 'BODY' }; }
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    return {
      tag: el.tagName, cls: el.className && el.className.baseVal === undefined ? el.className : '', text: (el.innerText || el.value || el.getAttribute('aria-label') || '').trim().slice(0, 40),
      outline: cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) >= 2, inMain: !!el.closest('main'),
      visible: r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < window.innerHeight + 2000
    };
  });
}

async function keyboard(browser) {
  const page = await newPage(browser);
  await page.goto(SITE, { waitUntil: 'networkidle0' });
  await page.keyboard.press('Tab');
  let f = await focused(page);
  check('keyboard', 'The first Tab goes to the skip link', /qdt-skip/.test(f.cls), JSON.stringify(f));
  check('keyboard', 'The skip link is visible when it has the focus', f.visible && f.outline, JSON.stringify(f));
  await page.keyboard.press('Enter');
  await sleep(200);
  await page.keyboard.press('Tab');
  f = await focused(page);
  check('keyboard', 'After the skip link, the next Tab goes into the main content', f.inMain, JSON.stringify(f));

  // A visible focus on each of the first 25 Tab stops.
  await page.goto(SITE, { waitUntil: 'networkidle0' });
  let noOutline = [];
  for (let i = 0; i < 25; i++) {
    await page.keyboard.press('Tab');
    f = await focused(page);
    if (f.tag !== 'BODY' && !f.outline) { noOutline.push(`${f.tag}.${f.cls} "${f.text}"`); }
  }
  check('keyboard', 'Each of the first 25 Tab stops shows a focus outline', noOutline.length === 0, noOutline.slice(0, 5).join('; '));

  // The menu opens and closes with the keyboard.
  await page.goto(SITE, { waitUntil: 'networkidle0' });
  const btn = KIND === 'hugo' ? '.qdt-menu-toggle' : '.qdt-menu-button';
  await page.focus(btn);
  await page.keyboard.press('Enter');
  await sleep(200);
  const open = await page.$eval(btn, (b) => ({ exp: b.getAttribute('aria-expanded'), shown: !document.getElementById(b.getAttribute('aria-controls')).hidden }));
  check('keyboard', 'Enter on the menu button opens the menu', open.exp === 'true' && open.shown, JSON.stringify(open));
  await page.keyboard.press('Tab');
  f = await focused(page);
  check('keyboard', 'Tab goes into the open menu', f.tag === 'A', JSON.stringify(f));
  await page.keyboard.press('Escape');
  await sleep(200);
  const closed = await page.$eval(btn, (b) => ({ exp: b.getAttribute('aria-expanded'), shown: !document.getElementById(b.getAttribute('aria-controls')).hidden, focus: document.activeElement === b }));
  check('keyboard', 'Escape closes the menu, and the focus goes back to the button', closed.exp === 'false' && !closed.shown && closed.focus, JSON.stringify(closed));

  // The search with the keyboard.
  await page.goto(SITE, { waitUntil: 'networkidle0' });
  const input = '#qdt-hero-search'; // both home pages have the search box in the hero image
  await page.focus(input);
  await page.keyboard.type('trash');
  await Promise.all([page.waitForNavigation({ waitUntil: 'networkidle0' }), page.keyboard.press('Enter')]);
  await page.waitForSelector('#qdt-search-results li', { timeout: 15000 }).catch(() => null);
  const found = await page.$$eval('#qdt-search-results li', (li) => li.length);
  check('keyboard', 'Type "trash" and Enter: the search page shows results', found > 0, `${found} results`);

  // The document filter with the keyboard.
  await page.goto(SITE + 'documents/', { waitUntil: 'networkidle0' });
  await page.focus('#qdt-doc-type');
  await page.keyboard.press('ArrowDown');
  await sleep(300);
  const count = await page.$eval('[data-qdt-count]', (c) => c.textContent);
  check('keyboard', 'Arrow Down in the document filter shows one type of document', /^\d+ document/.test(count) && !/^40 /.test(count), count);
  await page.close();
}

async function speed(browser) {
  const pages = ['', 'meetings/', 'documents/', 'news/'];
  for (const p of pages) {
    const runs = [];
    for (let i = 0; i < 3; i++) {
      const context = await browser.createBrowserContext();
      const page = await context.newPage();
      await page.setViewport({ width: 412, height: 823, isMobile: true, deviceScaleFactor: 2 });
      const cdp = await page.createCDPSession();
      await cdp.send('Network.enable');
      await cdp.send('Network.setCacheDisabled', { cacheDisabled: true });
      await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: (1.6 * 1024 * 1024) / 8, uploadThroughput: (750 * 1024) / 8 });
      await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
      let bytes = 0;
      let requests = 0;
      cdp.on('Network.loadingFinished', (e) => { bytes += e.encodedDataLength; requests++; });
      await page.evaluateOnNewDocument(() => {
        window.__lcp = 0;
        new PerformanceObserver((l) => { for (const e of l.getEntries()) { window.__lcp = e.startTime; } }).observe({ type: 'largest-contentful-paint', buffered: true });
      });
      await page.goto(SITE + p, { waitUntil: 'networkidle0', timeout: 120000 });
      await sleep(500);
      const m = await page.evaluate(() => {
        const nav = performance.getEntriesByType('navigation')[0];
        const fcp = performance.getEntriesByName('first-contentful-paint')[0];
        return { lcp: Math.round(window.__lcp), fcp: fcp ? Math.round(fcp.startTime) : 0, load: Math.round(nav.loadEventEnd) };
      });
      runs.push({ ...m, kb: Math.round(bytes / 1024), requests });
      await context.close();
    }
    runs.sort((a, b) => a.lcp - b.lcp);
    const r = runs[Math.floor(runs.length / 2)];
    report.speed.push({ page: SITE + p, ...r, runs: runs.length });
    check('speed', `Largest Contentful Paint under 2.5 s on slow 4G: /${p}`, r.lcp > 0 && r.lcp < 2500, `${r.lcp} ms, ${r.kb} KB, ${r.requests} requests`);
  }
}

async function attacks(browser) {
  const page = await newPage(browser);
  let dialogs = 0;
  page.on('dialog', async (d) => { dialogs++; await d.dismiss(); });
  for (const q of lines('attack-entries.txt')) {
    report.attacks.total++;
    await page.goto(SITE + 'site-search/?q=' + encodeURIComponent(q), { waitUntil: 'networkidle0' });
    await sleep(400);
    const s = await page.evaluate(() => {
      const msg = document.querySelector('.qdt-static-search .qdt-search-refused');
      const res = document.getElementById('qdt-search-results');
      return {
        refused: !!msg && !msg.hidden, results: res ? res.children.length : -1,
        inline: document.querySelectorAll('script:not([src])').length,
        handlers: document.querySelectorAll('[onerror],[onload],[onclick]').length
      };
    });
    if (s.refused && s.results === 0 && s.inline === 0 && s.handlers === 0) { report.attacks.refused++; } else { report.attacks.failures.push({ q, ...s }); }
  }
  check('attacks', 'The static search refuses each attack entry, and runs no script from it', report.attacks.refused === report.attacks.total && dialogs === 0, `${report.attacks.refused} of ${report.attacks.total} refused, ${dialogs} dialogs`);
  for (const q of lines('normal-entries.txt')) {
    report.normal.total++;
    await page.goto(SITE + 'site-search/?q=' + encodeURIComponent(q), { waitUntil: 'networkidle0' });
    await page.waitForSelector('#qdt-search-results h2', { timeout: 10000 }).catch(() => null);
    const s = await page.evaluate(() => ({ refused: !document.querySelector('.qdt-search-refused').hidden, results: document.querySelectorAll('#qdt-search-results li').length }));
    if (s.refused) { report.normal.failures.push({ q, ...s }); } else if (s.results > 0) { report.normal.results++; }
  }
  check('attacks', 'The static search accepts each normal entry', report.normal.failures.length === 0, `${report.normal.total - report.normal.failures.length} of ${report.normal.total} accepted, ${report.normal.results} with results`);
  await page.close();
}

(async () => {
  const browser = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: ['--no-sandbox'] });
  try {
    await keyboard(browser);
    await speed(browser);
    await attacks(browser);
  } finally {
    await browser.close();
  }
  check('csp', 'No Content Security Policy violations in the tests', report.csp.length === 0, report.csp.slice(0, 3).join(' | '));
  fs.writeFileSync(OUT, JSON.stringify(report, null, 1));
  for (const t of report.checks) { console.log(`${t.ok ? 'PASS' : 'FAIL'} ${t.group}: ${t.name} (${t.detail})`); }
  console.log(`Live tests of ${SITE}: ${failed} failures.`);
  process.exit(failed ? 1 : 0);
})();
