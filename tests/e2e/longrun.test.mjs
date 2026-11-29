/* The long run: the app months and years from now. New Year's Eve with the page open, an exam date that passes,
   months without opening the app, and two full years of logs. Nothing here may throw, freeze or show a blank stage. */
import test, { before, after } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { startRig, until, sleep } from '../lib-browser.mjs';

const fixture = JSON.parse(readFileSync(fileURLToPath(new URL('../fixtures/backup.json', import.meta.url)), 'utf8'));
const TMP = fileURLToPath(new URL('../.tmp/', import.meta.url));
mkdirSync(TMP, {recursive:true});
const at = (date, hh, mm = 0, ss = 0) => Date.parse(`${date}T00:00:00Z`) - 3 * 3600000 + ((hh * 60 + mm) * 60 + ss) * 1000;
const clone = v => JSON.parse(JSON.stringify(v));
const tmpFile = (name, data) => { const f = TMP + name; writeFileSync(f, JSON.stringify(data)); return f; };
const addDays = (s, n) => { const d = new Date(s + 'T12:00:00Z'); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); };
let rig;
const noErrors = () => { assert.deepEqual(rig.errors, [], 'no page errors'); };
async function closeAll(d){
  for(let i = 0; i < 8; i++){
    const b = d.page.locator('#overlay [data-act="scene-ok"], #overlay [data-act="tf-seen"], #overlay [data-act="bounty-ok"], #overlay [data-act="promo-ok"], #overlay [data-act="recap-ok"], #overlay [data-act="cine-skip"]');
    if(!(await b.count())) break;
    await b.first().click(); await sleep(200);
  }
}
async function open(name, now, file){
  const d = await rig.device(name, {now, viewport:{width:390, height:844}});
  await d.open(); await d.importBackup(file); await closeAll(d);
  return d;
}
/* every tab draws, with its main card, and the stage has a picture */
async function everyTab(d){
  for(const t of ['mission', 'stats', 'plan', 'ninja', 'settings']){
    await d.page.evaluate(h => { location.hash = h; }, t);
    await d.page.waitForSelector(`nav a[data-tab="${t}"][aria-current="page"]`);
    await closeAll(d);
    /* open every folded card (by script: a toast may sit over a title bar) */
    for(let i = 0; i < 60; i++){ const n = await d.page.evaluate(() => { const h = document.querySelector('.card.folded .fold-head'); if(h) h.click(); return !!h; }); if(!n) break; await sleep(30); }
    await closeAll(d);
    assert.ok((await d.page.locator('#view > *').count()) > 1, `${t} draws`);
  }
  await d.tab('mission');
  const img = await d.page.locator('.stage img[src*="-cut"]').first().evaluate(el => ({src:el.getAttribute('src'), ok:el.complete && el.naturalWidth > 0}));
  return img;
}
const wearing = (data, id) => {
  data.settings.shop = {owned:{[id]:{date:'2026-11-29', price:0}}};
  data.prefs = Object.assign({}, data.prefs, {transform:id, tfSeen:Object.assign({}, data.prefs.tfSeen, {[id]:'2026-11-29'})});
  return data;
};

before(async () => { rig = await startRig(9141); });
after(async () => { if(rig) await rig.stop(); });

test('New Year\'s Eve with the page open: midnight turns it into 2027 by itself, every tab works, the worn form stays', async () => {
  const data = wearing(clone(fixture), 'luffy');
  data.settings.exam = {name:'Finals', date:'2027-01-03', since:'2026-12-20'};
  const B = await open('nye', at('2026-12-31', 23, 57), tmpFile('nye.json', data));
  assert.match(await B.page.locator('.stage .eyebrow').textContent(), /31 December/);
  assert.match((await B.page.locator('#exam-pill').textContent()).trim(), /^3\s*days$/);
  await B.setTime(at('2027-01-01', 0, 2));
  await until(async () => /1 January/.test(await B.page.locator('.stage .eyebrow').textContent()), 'the page to turn to 1 January 2027', 90000);
  await closeAll(B);
  assert.match((await B.page.locator('#exam-pill').textContent()).trim(), /^2\s*days$/);
  const img = await everyTab(B);
  assert.match(img.src, /guests\/luffy-cut\.webp/); assert.ok(img.ok, 'the form picture loads');
  /* Stats → Workout steps back from January 2027 into December 2026 */
  await B.page.evaluate(() => { location.hash = 'stats'; }); await sleep(300); await closeAll(B);
  const txt = (await B.page.locator('main').textContent()).replace(/\s+/g, ' ');
  assert.match(txt, /1 Jan: open/, 'the training calendar has reached 1 January');
  await B.close();
  noErrors();
});

test('the exam date passes: the countdown leaves the stage by itself, nothing else changes', async () => {
  const data = clone(fixture);
  data.settings.exam = {name:'Finals', date:'2027-01-03', since:'2026-12-20'};
  const B = await open('exam-after', at('2027-01-03', 9), tmpFile('exam.json', data));
  assert.match((await B.page.locator('#exam-pill').textContent()).replace(/\s+/g, ' '), /Today/);
  await B.setTime(at('2027-01-04', 9)); await B.open(); await closeAll(B);
  assert.equal(await B.page.locator('#exam-pill').count(), 0, 'no pill the day after');
  assert.equal(await B.page.locator('#exam-count').count(), 0);
  await everyTab(B);
  await B.close();
  noErrors();
});

test('months away: opening the app in April after nothing logged since November shows today, with no errors', async () => {
  const t0 = Date.now();
  const B = await open('away', at('2027-04-20', 10), tmpFile('away.json', wearing(clone(fixture), 'jonsnow')));
  assert.ok(Date.now() - t0 < 20000, 'it opens in reasonable time');
  assert.match(await B.page.locator('.stage .eyebrow').textContent(), /20 April/);
  const img = await everyTab(B);
  assert.match(img.src, /guests\/jonsnow-cut\.webp/);
  await B.close();
  noErrors();
});

test('two full years of logs: the app still opens quickly on 28 Nov 2028 and every tab draws', async () => {
  const data = wearing(clone(fixture), 'superman');
  const start = '2026-11-12', end = '2028-11-27';
  data.sleep = {};
  for(let d = start, k = 0; d <= end; d = addDays(d, 1), k++){
    const t = h => new Date(at(d, h, 5)).toISOString();
    data.days[d] = {date:d, sets:[6, 8, 10, 12, 14, 16].map((h, i) => ({ex:k % 2 ? 'dips' : 'pullups', reps:k % 2 ? 20 : 10, t:t(h + i % 2)}))};
    data.study[d] = {date:d, entries:[{start:t(5), end:new Date(at(d, 8, 5)).toISOString(), min:180, src:'timer'}, {start:t(13), end:new Date(at(d, 15, 5)).toISOString(), min:120, src:'manual'}]};
    data.sleep[d] = {date:d, mins:470, score:82, bed:'19:30', wake:'03:30'};
  }
  const t0 = Date.now();
  const B = await open('years', at('2028-11-28', 9), tmpFile('years.json', data));
  const ms = Date.now() - t0;
  assert.ok(ms < 30000, `opened in ${ms} ms`);
  assert.match(await B.page.locator('.stage .eyebrow').textContent(), /28 November/);
  /* one full redraw of the Mission tab stays quick with two years of history */
  const redraw = await B.page.evaluate(async () => { const t = performance.now(); location.hash = 'stats'; await new Promise(r => setTimeout(r, 0)); location.hash = 'mission'; await new Promise(r => requestAnimationFrame(() => r())); return performance.now() - t; });
  assert.ok(redraw < 4000, `tab switch took ${Math.round(redraw)} ms`);
  await everyTab(B);
  await B.close();
  noErrors();
});
