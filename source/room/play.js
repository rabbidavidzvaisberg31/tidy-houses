// node play.js a|b|c   plays the sandbox with simulated finger touches
const { chromium } = require('playwright');
const S = '/tmp/claude-0/s/865137171667/scratchpad/', only = process.argv[2];
const base = process.argv[3] || 'http://localhost:8123/?house=room';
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
  const place = async (q, id, to) => { await search(q); const e = await p.waitForSelector(`[data-id=${id}]`, { state: 'attached', timeout: 8000 }); await e.scrollIntoViewIfNeeded(); const bb = await e.boundingBox(); await drag([bb.x + 40, bb.y + 40], to); await calm(); };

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
    await tap(a.x, a.y); await p.tap('#tip'); await W(300); await p.tap('#tipq'); await W(500); await p.tap('#dx'); st = await saved(); ok('tips over', Math.abs(st.i[1][5][0]) > .4, JSON.stringify(st.i[1][5]));
    a = at(await dbg(), 'teddy'); s = at(d, 'sofa'); await drag([a.x, a.y], [s.x + 30, s.y + 10]); d = await dbg(); ok('armchair can be stacked on the sofa', at(d, 'teddy').p === 1, JSON.stringify(at(d, 'teddy').pos));
    await p.tap('#pile'); await p.tap('#dps [data-v=any]'); await p.tap('#dpg'); await W(2500); for (let i = 0; i < 90 && (await dbg()).need; i++) await W(300); await W(6000); await W(1500); d = await dbg(); const P = d.items.filter(x => x.u > 2), ys = P.map(x => x.pos[1]);
    ok('pile of 24', P.length >= 24); ok('pile heaps up', Math.max(...ys) > .12 && P.some(x => x.p > 2), Math.max(...ys).toFixed(2) + ' high, ' + P.filter(x => x.p > 2).length + ' (still loading: ' + d.need + ')' + ' resting on others; highest: ' + JSON.stringify(P.sort((a, b) => b.pos[1] - a.pos[1]).slice(0, 3).map(x => [x.u, x.id, x.p, x.wl, x.pos[1]])));
    await W(500); await p.screenshot({ path: S + 'pc.png' });
  }
  if (only === 'd') {
    await open({ i: Array.from({ length: 26 }, (_, i) => it(i + 1, ['books', 'mug', 'apple'][i % 3], (i % 6) * .4 - 1, 0, Math.floor(i / 6) * .4 - 1)), w: '#8f9d8c', f: 2 }); let st;
    const v = (await dbg()).view; await drag([60, 130], [260, 130]); const v2 = (await dbg()).view; ok('dragging a wall looks around', Math.abs(v2[0] - v[0]) > .2, (v2[0] - v[0]).toFixed(2));
    await T('touchStart', [[250, 300], [450, 300]]); await W(120); for (let i = 1; i < 6; i++) { await T('touchMove', [[250 - 20 * i, 300], [450 + 20 * i, 300]]); await W(90); } await T('touchEnd', []); await W(900); ok('pinch moves closer', (await dbg()).view[2] < v2[2] - .3);
    await p.tap('#room'); await W(300); await p.tap('#empty'); await W(700); ok('empty room', (await dbg()).items.length === 0); await p.tap('#undo'); await W(1500); ok('undo brings it back', (await dbg()).items.length === 26); st = await saved(); ok('old wall and floor choices carried over', st.s['living.0'][1] === '#8f9d8c' && st.s['living.5'][0] === 'w_floor2', JSON.stringify(st.s));
    await p.tap('#room'); await W(300); await p.tap('#fb'); await p.tap('[data-k=look] button:nth-child(4)'); await p.fill('#note', 'test'); await p.tap('#fc'); await W(300); ok('feedback', /Copied|Copy the text/.test(await p.textContent('#fc')));
  }
  if (only === 'mir2') {   // a second apple stands, hidden behind the wall, exactly where the first one's reflection belongs
    const { execFileSync } = require('child_process'); const zp = -2.7 + .0148;
    for (const [ax, ay, az, v] of [[-2.6, 1.35, -1.5, { yaw: .25, pitch: .02, dist: 2.2, t: [-2.35, 1.4, -2.6] }], [-2.0, 1.5, -1.3, { yaw: -.3, pitch: .12, dist: 2, t: [-2.4, 1.4, -2.6] }], [-2.6, 1.2, .5, { yaw: .1, pitch: -.05, dist: 1.6, t: [-2.4, 1.4, -2.6] }]]) {
      await p.goto('about:blank').catch(() => {}); await p.goto(base); await ready(); await p.evaluate(s => G.call('load', s), { i: [it(1, 'mirr', -2.4, 1.4, -2.7, 0, 0), it(2, 'apple', ax, ay, az), it(3, 'apple', ax, ay, 2 * zp - az)], w: '#efece6', f: 0 }); await calm(); await view(v); await W(700); const d = await dbg(), e = d.items.find(x => x.u === 3), real = d.items.find(x => x.u === 2);
      await p.screenshot({ path: S + 'mm.png' }); const c = JSON.parse(execFileSync('python3', ['-c', `
from PIL import Image;import numpy as np,json
a=np.asarray(Image.open('${S}mm.png').convert('RGB')).astype(float);m=(a[...,0]>a[...,1]*1.9)&(a[...,0]>60);y,x=np.nonzero(m);k=np.hypot(x-${e.x},y-${e.y})<45;x,y=x[k],y[k]
print(json.dumps([float(x.min()+x.max())/2,float(y.min()+y.max())/2,int(len(x))]) if len(x) else '[0,0,0]')`]).toString());
      ok('reflection is where it belongs', c[2] > 20 && Math.hypot(c[0] - e.x, c[1] - e.y) < 3, `off by ${Math.hypot(c[0] - e.x, c[1] - e.y).toFixed(1)} px (${c[2]} red pixels)`); }
  }
  if (only === 'mir') {   // mirrors: a marker's reflection must appear where geometry says it should
    await open({ i: [it(1, 'mirr', -2.45, 1.4, -2.7, 0, 0), it(2, 'mirg', 1.9, 1.5, -2.7, 0, 0), it(3, 'mirf', .2 + 2.5, 0, -1.2, -1.1), it(4, 'sofav', .3, 0, 1.4, Math.PI), it(5, 'ptree', -1.6, 0, .6), it(6, 'bookr', 1.2, 0, -.6)], w: '#efece6', f: 0 });
    await calm(); await view({ yaw: -.15, pitch: .08, dist: 2.6, t: [1.6, 1.25, -2.4] }); await W(900); await p.screenshot({ path: S + 'm1.png' });
    await view({ yaw: .5, pitch: .1, dist: 2.4, t: [-2.2, 1.2, -2.4] }); await W(900); await p.screenshot({ path: S + 'm2.png' });
    await view({ yaw: -.8, pitch: .1, dist: 2.6, t: [2.4, .9, -1.4] }); await W(900); await p.screenshot({ path: S + 'm3.png' });
  }
  if (only === 'lit') {
    await p.goto(base); await ready(); await calm(); await p.tap('#light'); await W(500); const names = await p.$$eval('#tod button', b => b.map(x => x.textContent));
    for (const [i, n] of names.entries()) { await p.tap(`#tod button:nth-child(${i + 1})`); await W(1300); await p.screenshot({ path: S + 'l' + i + '.png' }); }
    let d = await dbg(); ok('night turns the lamps on', d.lit >= 3, d.lit + ' lamps'); let st = await saved(); ok('time of day is saved', st.l && st.l.t === 1);
    await p.tap('#lall'); await W(800); d = await dbg(); ok('all lamps off', d.lit === 0); await p.tap('#lall'); await W(700);
    await p.tap('#lx'); await W(400); d = await dbg(); const f = at(d, 'flamp'); await tap(f.x, f.y - 47); d = await dbg(); const on = d.lit; const vis = await p.isVisible('#lamp'); if (vis) await p.tap('#lamp'); await W(800); d = await dbg(); ok('one lamp has its own switch', vis && d.lit === on - 1, on + ' -> ' + d.lit);
    await p.tap('#undo'); await W(900); ok('undo turns it back on', (await dbg()).lit === on);
  }
  if (only === 'lit2') {
    await open({ i: [it(1, 'tlamp', 0, 0, 0).concat(1), it(2, 'flamp', 1, 0, -1).concat(0)], w: '#efece6', f: 0, l: { t: 1, b: .2, w: -.4, k: 1 } }); let d = await dbg(); ok('only the lamp left on is on', d.lit === 1, d.lit); await p.tap('#light'); await W(300);
    ok('sliders show the saved light', await p.$eval('#l_w', e => +e.value) === -.4); await p.evaluate(() => { const e = document.getElementById('l_b'); e.value = -.5; e.dispatchEvent(new Event('input')); e.dispatchEvent(new Event('change')); }); await W(600); await p.reload(); await ready(); await W(900); const st = await saved(); ok('light is kept after reload', st.l.t === 1 && st.l.b === -.5 && (await dbg()).lit === 1, JSON.stringify(st.l));
  }
  if (only === 'rot') {
    await open({ i: [it(1, 'booktall', 0, 0, -2.5), it(2, 'cbin', 1, 0, -1.6), it(3, 'apple', 1, .01, -1.6, 0, -1, 2), it(4, 'frame_sea', -1.9, 1.6, -2.7, 0, 0)], w: '#efece6', f: 0 }); await view({ yaw: .1, pitch: .3, dist: 4, t: [.2, .9, -1.8] });
    let d = await dbg(), b = at(d, 'cbin'); await tap(b.x - 24, b.y + 8); await p.tap('#tip'); await W(400); ok('dials open', await p.isVisible('#dials'));
    const dial = async (ax, px) => { const e = await (await p.$(`[data-ax=${ax}]`)).boundingBox(); const x = e.x + e.width / 2 - px / 2, y = e.y + e.height / 2; await T('touchStart', [[x, y]]); await W(80); for (let i = 1; i <= 6; i++) { await T('touchMove', [[x + px * i / 6, y]]); await W(70); } await T('touchEnd', []); await W(400); };
    await dial('spin', 50); d = await dbg(); ok('spin 40 degrees', Math.abs(at(d, 'cbin').yaw - 40 * Math.PI / 180) < .03, at(d, 'cbin').yaw.toFixed(3));
    await dial('tip', 75); d = await dbg(); b = at(d, 'cbin'); ok('tip to any angle (60)', Math.abs(b.up[1] - .5) < .03, b.up.map(v => v.toFixed(2)).join()); ok('still rests on the floor', Math.abs(b.low) < .004, b.low);
    const a = at(d, 'apple'); ok('what is inside turns with it', Math.hypot(...a.up.map((v, i) => v - b.up[i])) < .01);
    await dial('roll', -62); d = await dbg(); b = at(d, 'cbin'); ok('roll as well', Math.abs(b.low) < .004 && b.up.every(v => Math.abs(v) < .999), b.up.map(v => v.toFixed(2)).join()); await p.screenshot({ path: S + 'r1.png' });
    await p.tap('#strt'); await W(400); d = await dbg(); ok('straighten', at(d, 'cbin').up[1] > .9999);
    await dial('tip', 225); d = await dbg(); ok('upside down snaps square', at(d, 'cbin').up[1] < -.9999, at(d, 'cbin').up[1]); await p.tap('#dx');
    let f = at(d, 'frame_sea'); await tap(f.x, f.y); await p.tap('#tip'); await W(300); await dial('roll', 38); d = await dbg(); f = at(d, 'frame_sea'); ok('picture tilts on the wall', f.wl === 0 && Math.abs(f.up[1] - Math.cos(30 * Math.PI / 180)) < .03, f.up.map(v => v.toFixed(2)).join());
    b = at(d, 'cbin'); await p.tap('#dx'); await drag([b.x - 24, b.y + 6], [b.x - 60, b.y + 40]); d = await dbg(); ok('keeps its angle when dragged', at(d, 'cbin').up[1] < -.99);
  }
  if (only === 'peg') {
    await open({ i: [it(1, 'peg', -.5, 1.5, -2.7, 0, 0), it(2, 'hooks', .75, 1.6, -2.7, 0, 0), it(3, 'hook', 1.5, 1.6, -2.7, 0, 0)], w: '#b7c4cb', f: 1 }); await view({ yaw: 0, pitch: .22, dist: 3, t: [.2, 1.1, -2.6] });
    let d = await dbg(); const P = at(d, 'peg'), H = at(d, 'hooks'), K = at(d, 'hook'), s = 700 / 2.7 * .62;
    const scale = (H.x - P.x) / 1.25; const X = (o, dx, dy) => [o.x + dx * scale, o.y - dy * scale + 26];
    const go = [['hat', 'hat', X(P, -.35, .15)], ['headphones', 'phones', X(P, -.15, .15)], ['watch', 'watch', X(P, .25, .15)], ['mug', 'mug', X(P, .35, .15)], ['tote', 'tote', X(H, -.28, 0)], ['camera', 'cam', X(H, 0, 0)], ['gloves', 'gloves', X(H, .28, 0)], ['ukulele', 'uke', X(K, 0, 0)]];
    for (const [q, id, to] of go) await place(q, id, to);
    d = await dbg(); for (const [, id] of go) { const x = at(d, id); ok(id + ' hangs', x && x.p > 0 && x.p < 4 && x.wl === 0, x && JSON.stringify([x.p, x.pos.map(v => +v.toFixed(2)), x.up.map(v => +v.toFixed(1))])); }
    await p.tap('#clr'); await tap(60, 130); await W(300); await p.screenshot({ path: S + 'p1.png' });
    const h = at(d, 'hat'); await drag([h.x, h.y], [h.x + 60, 474]); d = await dbg(); const h2 = at(d, 'hat'); ok('hat off the peg sits upright again', h2.p === 0 && h2.wl < 0 && h2.up[1] > .99, JSON.stringify([h2.p, h2.wl, h2.up])); await drag([h2.x, h2.y], [P.x - .25 * scale, P.y - .15 * scale]); d = await dbg(); ok('and hangs again', at(d, 'hat').p === 1, JSON.stringify([h2, at(d, 'hat')])); await p.screenshot({ path: S + 'p2.png' });
  }
  if (only === 'sort') {
    await open({ i: [it(1, 'sofa', 0, 0, -2.1)], w: '#efece6', f: 0 }); await calm();
    const chips = await p.$$eval('#chips button', a => a.map(x => x.textContent)); ok('new groups shown', ['Food', 'Dishes', 'Rugs', 'Kids', 'Lights and fans'].every(x => chips.includes(x)), chips.length);
    for (const [q, w] of [['ceiling fan', 'fan5'], ['fridge food', 'eggs'], ['cereal', 'cereal'], ['hanging plant', 'hpoth'], ['plates', 'plates'], ['tv', 'tv'], ['bunk', 'bunk'], ['chandelier', 'chan2'], ['backpack', 'backpk'], ['runner', 'rugw'], ['round rug', 'rugr']]) { const r = await search(q); ok('search ' + q, r.includes(w), r.length + ': ' + r.slice(0, 4)); }
    await search(''); await p.tap('[data-f]'); ok('sort window opens', await p.isVisible('#fl')); await p.waitForTimeout(200); await p.screenshot({ path: S + 'ps1.png' });
    const pick = async (k, v) => { await p.tap(`#fbox [data-k=${k}][data-v="${v}"]`); await W(150); return p.textContent('#fgo'); };
    const n1 = await pick('r', 'Kitchen'), n2 = await pick('y', 'Farmhouse'); ok('choices narrow the list', parseInt(n1.slice(5)) > parseInt(n2.slice(5)) && parseInt(n2.slice(5)) > 0, n1 + ' -> ' + n2);
    await p.tap('#fgo'); await W(300); const row = await p.$$eval('#row button', a => a.map(x => x.dataset.id)); ok('list matches the count', row.length === parseInt(n2.slice(5)), row.join(' '));
    await p.screenshot({ path: S + 'ps2.png' }); await p.tap('[data-x=y]'); await W(200); ok('X removes one choice', (await p.$$eval('#row button', a => a.length)) >= 50);
    await p.tap('[data-f]'); await p.tap('#fclr'); await pick('p', 'Antique'); await pick('c', 'green'); await p.tap('#fgo'); await W(200); ok('period with color', (await p.$$('#row button')).length > 0 || /Nothing matches/.test(await p.textContent('#row')));
    await p.tap('[data-f]'); await p.tap('#fclr'); await pick('o', 'big'); await p.tap('#fgo'); await W(200); const big = await p.$$eval('#row button', a => a.slice(0, 3).map(x => x.dataset.id)); ok('biggest first', !big.includes('mug'), big.join(' ')); 
    await p.reload(); await ready(); await W(800); ok('sorting is remembered', (await p.$$eval('#row button', a => a.slice(0, 3).map(x => x.dataset.id))).join() === big.join());
  }
  if (only === 'rug') {
    await open({ i: [it(1, 'rugw', 0, 0, -.8), it(2, 'coffee', 0, 0.014, -.8, 0, -1, 1), it(3, 'sofa', 0, 0, -2.2)], w: '#efece6', f: 0 }); await view({ yaw: 0, pitch: .75, dist: 5, t: [0, .2, -.8] }); await calm();
    let d = await dbg(); { const k = at(d, 'rugw'); await tap(k.x - 130, k.y + 25); await W(300); await p.screenshot({ path: S + 'pr1.png' }); }
    ok('sizes offered for a rug', await p.isVisible('#sizes') && (await p.$$('#sizes button')).length === 5, await p.textContent('#sizes')); await p.screenshot({ path: S + 'pr1.png' });
    for (const [n, id] of [['Extra large', 'rugw4'], ['Runner', 'rugw5'], ['Small', 'rugw1']]) { await p.tap(`#sizes button:text-is("${n}")`); await calm(); d = await dbg(); ok(n, !!at(d, id) && d.sel === 1 && (await p.textContent('#sizes [aria-pressed=true]')) === n); await p.screenshot({ path: S + 'pr_' + id + '.png' }); }
    d = await dbg(); ok('table stays put on it', Math.abs(at(d, 'coffee').pos[0]) < .02 && at(d, 'coffee').pos[1] < .03, JSON.stringify(at(d, 'coffee').pos));
    await p.tap('#undo'); await W(900); d = await dbg(); ok('undo goes back a size', !!at(d, 'rugw5')); await p.reload(); await ready(); await calm(); ok('size kept after reload', !!at(await dbg(), 'rugw5'));
  }
  if (only === 'pal') {
    await open({ i: [it(1, 'rugw', 0, 0, -.8), it(2, 'sofa', 0, 0, -2.1), it(3, 'pillow', -.5, .6, -2.0), it(4, 'coffm2', 0, 0.02, -.8), it(5, 'apple', 0, .5, -.8)], w: '#efece6', f: 0 }); await view({ yaw: 0, pitch: .4, dist: 5, t: [0, .5, -.8] }); await calm();
    await p.screenshot({ path: S + 'pp0.png' }); await p.tap('#paint'); await W(500); await p.tap('#ptab [data-g=Palettes]'); await W(300); ok('palettes listed', (await p.$$('#pfin .pal')).length === 13);
    await p.tap('#pfin [data-p="Navy and gold"]'); await W(200); await p.tap('#pmr'); await W(1200); await p.screenshot({ path: S + 'pp1.png' }); let s = await saved(); const t = id => s.i.find(x => x[1] === id)[2];
    ok('room recolored', t('sofa') === '#3a4659' && s.s['living.0'][1] === '#eceae4', JSON.stringify(s.i.map(x => [x[1], x[2]]))); ok('scanned table and fruit left alone', !t('coffm2') && !t('apple'));
    await p.tap('#ptx'); await W(300); await p.tap('#undo'); await W(900); s = await saved(); ok('one undo puts it all back', t('sofa') !== '#3a4659');
    await search('armchair'); await (await p.$('#row button')).tap(); await calm(); ok('new things arrive in the palette', (await saved()).i.pop()[2] === '#3a4659', JSON.stringify((await saved()).i.pop().slice(1, 3)));
    ok('house colors in the color row', (await p.$$('#tints [data-c]')).length > 6); await p.evaluate(() => { const e = document.getElementById('tany'); e.value = '#aa3377'; e.dispatchEvent(new Event('change')); }); await W(600); ok('any color works', (await saved()).i.pop()[2] === '=#aa3377'); await p.screenshot({ path: S + 'pp2.png' });
  }
  if (only === 'eat') {
    await open({ i: [it(1, 'fridge_o', -.3, 0, -2.25), it(2, 'halltr', 1.4, 0, -2.45)], w: '#efece6', f: 0 }); await view({ yaw: 0, pitch: .12, dist: 3.6, t: [.4, 1, -2.2] }); await calm(); let d = await dbg(); const f = at(d, 'fridge_o');
    await place('eggs', 'eggs', [f.x - 10, f.y + 8]); d = await dbg(); const e = at(d, 'eggs'); ok('eggs land on a fridge shelf', e && e.p === 1 && e.pos[1] > .5 && e.pos[1] < 1.6, JSON.stringify(e)); await p.screenshot({ path: S + 'pe1.png' });
    const h = at(d, 'halltr'), sc = 760 / 3.6 * .72; await place('dress', 'dress', [h.x, h.y - .62 * sc]); d = await dbg(); const q = at(d, 'dress'); ok('dress hangs on the hall tree', q && q.p === 2, JSON.stringify(q)); await p.screenshot({ path: S + 'pe2.png' });
  }
  if (/^lamps\d$/.test(only)) {   // each new light, alone at night: the room must get brighter when it is switched on
    const K = +only[5], L = (await (await fetch(base.split('?')[0] + 'catalog.json')).json()).filter(x => x.l).filter((x, i) => i % 3 === K), sharp = require('zlib');
    const lum = async () => { await W(450); return p.evaluate(async () => { const c = document.getElementById('canvas'); return new Promise(r => requestAnimationFrame(() => { const o = document.createElement('canvas'); o.width = 90; o.height = 60; const x = o.getContext('2d'); x.drawImage(c, 0, 0, 90, 60); const d = x.getImageData(0, 0, 90, 60).data; let s = 0; for (let i = 0; i < d.length; i += 4) s += d[i] + d[i + 1] + d[i + 2]; r(s / 16200); })); }); };
    await open({ i: [it(1, 'sofa', 0, 0, -2.1)], w: '#efece6', f: 0 }); await calm(); await view({ yaw: 0, pitch: .08, dist: 5, t: [0, 1.3, -1.4] });
    for (const x of L) {
      const mk = on => ({ i: [it(1, 'sofa', 0, 0, -2.1), [...it(2, x.id, 0, x.k === 'c' ? 2.75 : x.k === 'w' ? 1.6 : 0, x.k === 'w' ? -2.7 : -1.2, 0, x.k === 'w' ? 0 : -1), on]], s: {}, l: { t: 1, b: 0, w: 0, k: 1 } });
      await p.evaluate(v => G.call('load', v), mk(0)); await calm(); const a = await lum(); await p.evaluate(v => G.call('load', v), mk(1)); await calm(); const z = await lum(); ok(x.id, z > a * 1.12 + .3, a.toFixed(1) + ' -> ' + z.toFixed(1)); if (x.id === 'chan2' || x.id === 'fan5' || x.id === 'neonh' || x.id === 'pipel') await p.screenshot({ path: S + 'pl_' + x.id + '.png' });
    }
  }
  await require('./tests2.js')({ only, p, open, it, view, calm, dbg, at, tap, drag, W, ok, S, search, place, ready, base });
  console.log(only, 'errors:', [...new Set(er)].join('|') || 'none'); await b.close();
})().catch(e => { console.error('CRASH', e.message); process.exit(1); });
