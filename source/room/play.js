// node play.js a|b|c   plays the sandbox with simulated finger touches
const { chromium } = require('playwright');
const S = '/tmp/claude-0/s/865137171667/scratchpad/', only = process.argv[2];
const base = process.argv[3] || 'http://localhost:8123/';
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 700, height: 760 }, hasTouch: true });
  const p = await ctx.newPage(), er = [];
  p.on('pageerror', e => er.push(e.message));
  p.on('console', m => { if (m.type() === 'error') er.push(m.text().slice(0, 300)); });
  const c = await ctx.newCDPSession(p);
  const T = (type, pts) => c.send('Input.dispatchTouchEvent', { type, touchPoints: pts.map(([x, y], i) => ({ x, y, id: i })) });
  const W = t => p.waitForTimeout(t);
  const ok = (n, v, x = '') => console.log(v ? 'ok  ' : 'FAIL', n, x);
  const dbg = async () => { await p.evaluate(() => { G.last = 0; G.call('debug', {}); }); while (!await p.evaluate(() => !!G.last)) await W(80); return p.evaluate(() => G.last); };
  const calm = async () => { for (let i = 0; i < 60; i++) { const d = await dbg(); if (!d.need) break; await W(150); } await W(500); };
  const drag = async (a, z, n = 8) => { await T('touchStart', [a]); await W(150); for (let i = 1; i <= n; i++) { await T('touchMove', [[a[0] + (z[0] - a[0]) * i / n, a[1] + (z[1] - a[1]) * i / n]]); await W(90); } await W(350); await T('touchEnd', []); await W(500); };
  const tap = async (x, y) => { await T('touchStart', [[x, y]]); await W(130); await T('touchEnd', []); await W(450); };
  const ready = async () => { while (!await p.evaluate(() => window.READY)) await W(200); };
  const open = async room => { await p.addInitScript(r => { if (!sessionStorage.x) { sessionStorage.x = 1; localStorage.setItem('house.room', JSON.stringify(r)); localStorage.setItem('house.seen', '1'); } }, room); await p.goto(base); await ready(); await W(1200); };
  const it = (u, id, x, y, z, yaw = 0, wl = -1, par = 0) => [u, id, null, [x, y, z], yaw, [0, Math.sin(yaw / 2), 0, Math.cos(yaw / 2)], par, wl];
  const search = async q => { await p.fill('#q', q); await W(250); return p.$$eval('#row button', a => a.map(x => x.dataset.id)); };
  const view = async v => { await p.evaluate(v => { G.call('view', v); G.call('snapview', {}); }, v); await W(400); };
  const at = (d, id) => d.items.filter(x => x.id === id).pop();
  const saved = () => p.evaluate(() => JSON.parse(localStorage['house.room']));
  const place = async (q, id, to) => { await search(q); const e = await p.$(`[data-id=${id}]`); await e.scrollIntoViewIfNeeded(); const bb = await e.boundingBox(); await drag([bb.x + 40, bb.y + 40], to); await calm(); };

  if (only === 'a') {
    await open({ i: [it(1, 'coffee', 0, 0, 0), it(2, 'booktall', -1.5, 0, -2.5), it(3, 'bookr', -1.5, .86, -2.48, 0, -1, 2)], w: '#efece6', f: 0 });
    await view({ yaw: 0, pitch: .3, dist: 4.5, t: [0, .7, -.8] });
    for (const [q, w] of [['lamp', 'flamp'], ['bins', 'cbin'], ['hooks', 'hooks'], ['blue mug', 'mug'], ['clothes', 'tee'], ['couch', 'sofa'], ['jars', 'jar'], ['books', 'books'], ['wire', 'wire']]) { const r = await search(q); ok('search ' + q, r.includes(w), r.length + ' found: ' + r.slice(0, 4)); }
    const r = await search('trampoline'); ok('nothing found message', !r.length && /No .*trampoline/.test(await p.textContent('#row')));
    let d = await dbg(), t = at(d, 'coffee');
    await place('mug', 'mug', [t.x, t.y + 6]); d = await dbg(); const m = at(d, 'mug'); ok('mug dragged from the menu lands on the table', m && m.p === 1 && m.pos[1] > .35, JSON.stringify(m && m.pos));
    await search('books'); await (await p.$('[data-id=books]')).tap(); await calm(); d = await dbg(); ok('tap adds books', !!at(d, 'books'));
    t = at(d, 'coffee'); await drag([t.x - 60, t.y - 30], [t.x + 70, t.y + 50]); d = await dbg(); const m2 = at(d, 'mug'), t2 = at(d, 'coffee');
    ok('moving the table carries the mug', Math.hypot(t2.pos[0] - t.pos[0], t2.pos[2] - t.pos[2]) > .15 && Math.abs((m2.pos[0] - t2.pos[0]) - (m.pos[0] - t.pos[0])) < .01, JSON.stringify([t.pos, t2.pos]));
    await p.tap('#undo'); await W(900); d = await dbg(); ok('undo puts it back', Math.abs(at(d, 'coffee').pos[0] - t.pos[0]) < .01);
    await p.tap('#redo'); await W(900); const n = (await dbg()).items.length;
    await p.reload(); await ready(); await calm(); d = await dbg(); ok('still there after reload', d.items.length === n, n);
    await p.screenshot({ path: S + 'pa.png' });
  }
  if (only === 'b') {
    await open({ i: [it(1, 'booktall', 0, 0, -2.5), it(2, 'cbin', .9, 0, -1.6), it(3, 'hooks', 1.7, 1.5, -2.7, 0, 0)], w: '#b7c4cb', f: 1 });
    await view({ yaw: .1, pitch: .32, dist: 3.8, t: [.6, .55, -2] });
    let d = await dbg(); const s = at(d, 'booktall');
    await place('camera', 'cam', [s.x, s.y + 34]); d = await dbg(); const c1 = at(d, 'cam'); ok('camera goes onto a shelf', c1 && c1.p === 1 && c1.pos[1] > .05 && c1.pos[1] < 1.95, JSON.stringify(c1 && c1.pos));
    let bi = at(d, 'cbin');
    for (const [q, id] of [['apple', 'apple'], ['baseball', 'bball'], ['lemon', 'lemon']]) await place(q, id, [bi.x, bi.y + 26]);
    d = await dbg(); const L = ['apple', 'bball', 'lemon'].map(i => at(d, i)); ok('three things in the clear bin', L.every(x => x && x.p > 0 && x.p !== 1), JSON.stringify(L.map(x => x && [x.p, ...x.pos.map(v => +v.toFixed(3))])));
    const h = at(d, 'hooks'); await place('tote', 'tote', [h.x + 4, h.y + 26]); d = await dbg(); const to = at(d, 'tote'); ok('tote hangs on a hook', to && to.p === 3 && to.wl === 0, JSON.stringify(to));
    bi = at(d, 'cbin'); await drag([bi.x - 26, bi.y + 12], [bi.x - 110, bi.y + 60]); d = await dbg(); const b2 = at(d, 'cbin');
    ok('bin carries what is inside', Math.hypot(b2.pos[0] - bi.pos[0], b2.pos[2] - bi.pos[2]) > .1 && Math.abs((at(d, 'apple').pos[0] - b2.pos[0]) - (L[0].pos[0] - bi.pos[0])) < .02, JSON.stringify([bi.pos, b2.pos]));
    await p.screenshot({ path: S + 'pb.png' });
  }
  if (only === 'c') {
    await open({ i: [it(1, 'sofa', 0, 0, -2.1), it(2, 'teddy', 1.9, 0, -1)], w: '#8f9d8c', f: 2 });
    await view({ yaw: .1, pitch: .4, dist: 4.6, t: [.2, .5, -.8] });
    let d = await dbg(), s = at(d, 'sofa'), a = at(d, 'teddy');
    await tap(s.x, s.y); ok('tap selects', (await dbg()).sel === 1 && await p.isVisible('#tools'));
    await (await p.$$('#tints button'))[2].tap(); await W(500); let st = await saved(); ok('colour changes', !!st.i[0][2], st.i[0][2]);
    await p.tap('#tr'); await W(500); d = await dbg(); ok('turns', Math.abs(at(d, 'sofa').yaw) > .2, at(d, 'sofa').yaw);
    await p.tap('#cp'); await W(600); d = await dbg(); ok('copy', d.items.filter(x => x.id === 'sofa').length === 2);
    await p.tap('button:has-text("Remove")'); await W(600); d = await dbg(); ok('take out', d.items.length === 2);
    await tap(a.x, a.y); await p.tap('#tip'); await W(500); st = await saved(); ok('tips over', Math.abs(st.i[1][5][0]) > .4, JSON.stringify(st.i[1][5]));
    a = at(await dbg(), 'teddy'); s = at(d, 'sofa'); await drag([a.x, a.y], [s.x + 30, s.y + 10]); d = await dbg(); ok('armchair can be stacked on the sofa', at(d, 'teddy').p === 1, JSON.stringify(at(d, 'teddy').pos));
    await p.tap('#pile'); await W(2500); for (let i = 0; i < 90 && (await dbg()).need; i++) await W(300); await W(6000); await W(1500); d = await dbg(); const P = d.items.filter(x => x.u > 2), ys = P.map(x => x.pos[1]);
    ok('pile of 24', P.length >= 24); ok('pile heaps up', Math.max(...ys) > .12 && P.some(x => x.p > 2), Math.max(...ys).toFixed(2) + ' high, ' + P.filter(x => x.p > 2).length + ' (still loading: ' + d.need + ')' + ' resting on others; highest: ' + JSON.stringify(P.sort((a, b) => b.pos[1] - a.pos[1]).slice(0, 3).map(x => [x.u, x.id, x.p, x.wl, x.pos[1]])));
    await W(500); await p.screenshot({ path: S + 'pc.png' });
  }
  if (only === 'd') {
    await open({ i: Array.from({ length: 26 }, (_, i) => it(i + 1, ['books', 'mug', 'apple'][i % 3], (i % 6) * .4 - 1, 0, Math.floor(i / 6) * .4 - 1)), w: '#8f9d8c', f: 2 }); let st;
    const v = (await dbg()).view; await drag([60, 130], [260, 130]); const v2 = (await dbg()).view; ok('dragging a wall looks around', Math.abs(v2[0] - v[0]) > .2, (v2[0] - v[0]).toFixed(2));
    await T('touchStart', [[250, 300], [450, 300]]); await W(120); for (let i = 1; i < 6; i++) { await T('touchMove', [[250 - 20 * i, 300], [450 + 20 * i, 300]]); await W(90); } await T('touchEnd', []); await W(900); ok('pinch moves closer', (await dbg()).view[2] < v2[2] - .3);
    await p.tap('#room'); await p.tap('#floors button:nth-child(4)'); await W(700); await p.tap('#walls button:nth-child(8)'); await W(500); st = await saved(); ok('wall and floor change', st.f === 3 && st.w === '#3e4c5b');
    await p.tap('#empty'); await W(700); ok('empty room', (await dbg()).items.length === 0); await p.tap('#undo'); await W(1500); ok('undo brings it back', (await dbg()).items.length === 26);
    await p.tap('#fb'); await p.tap('[data-k=look] button:nth-child(4)'); await p.fill('#note', 'test'); await p.tap('#fc'); await W(300); ok('feedback', /Copied|Copy the text/.test(await p.textContent('#fc')));
  }
  console.log(only, 'errors:', [...new Set(er)].join('|') || 'none'); await b.close();
})().catch(e => { console.error('CRASH', e.message); process.exit(1); });
