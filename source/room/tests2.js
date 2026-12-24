// play.js tests added with pianos, piles and take-apart sets; loaded by play.js
module.exports = async ({ only, p, open, it, view, calm, dbg, at, tap, drag, W, ok, S, search, place, ready, base }) => {
  if (only === 'tie') {
    await open({ i: [it(1, 'coffee', 0, 0, -1), it(2, 'plates', -.25, .4, -1, 0, -1, 1), it(3, 'books', .2, .4, -1, 0, -1, 1), it(4, 'apple', .2, .52, -1, 0, -1, 3)], w: '#efece6', f: 0 }); await view({ yaw: 0, pitch: .5, dist: 3.4, t: [0, .3, -.8] }); await calm();
    let d = await dbg(), c = at(d, 'coffee'); await tap(c.x, c.y - 18); ok('says what comes along', await p.isVisible('#wtog'), await p.textContent('#wn')); await p.screenshot({ path: S + 'pt0.png' }); await p.tap('#wtog'); await W(300); ok('list of what is on the table', await p.isVisible('#wl') && (await p.$$('#wl button')).length === 3, await p.textContent('#wn')); await p.screenshot({ path: S + 'pt1.png' });
    await p.tap('#wl button[data-u="2"]'); await W(300); ok('untick the plates', (await p.getAttribute('#wl button[data-u="2"]', 'aria-pressed')) === 'false', await p.textContent('#wn'));
    d = await dbg(); c = at(d, 'coffee'); const b0 = at(d, 'books'); await drag([c.x, c.y - 18], [c.x + 190, c.y + 40]); d = await dbg(); const P = at(d, 'plates'), B = at(d, 'books'), A = at(d, 'apple');
    ok('table moves, books and apple too', B.pos[0] - b0.pos[0] > .3 && Math.abs(A.pos[0] - B.pos[0]) < .05, JSON.stringify([B.pos, A.pos])); ok('plates stay and drop to the floor', Math.abs(P.pos[0] + .25) < .02 && P.pos[1] < .05, JSON.stringify(P.pos)); await p.screenshot({ path: S + 'pt2.png' });
    await p.tap('#wnone'); await W(300); ok('only this', (await p.textContent('#wn')) === 'Moves on its own'); await p.tap('#wall'); await W(300); ok('all', /^2 things/.test(await p.textContent('#wn')));
    await tap(100, 450); await W(300); ok('tap the floor closes the panel', !await p.isVisible('#tools')); d = await dbg(); await tap(at(d, 'plates').x, at(d, 'plates').y); await W(300); ok('Separate offered', await p.isVisible('#spl')); await p.tap('#spl'); await W(1500); await calm(); d = await dbg(); const pl = d.items.filter(x => /^plates-/.test(x.id)); ok('six plates', pl.length === 6 && !at(d, 'plates'), JSON.stringify(pl.map(x => +x.pos[1].toFixed(3)))); await p.screenshot({ path: S + 'pt3.png' });
    await p.tap('#undo'); await W(1000); await calm(); ok('undo puts the stack back', !!at(await dbg(), 'plates')); await p.tap('#redo'); await W(1000); await calm(); await p.reload(); await ready(); await calm(); ok('pieces kept after reload', (await dbg()).items.filter(x => /^plates-/.test(x.id)).length === 6);
  }
  const done = async n => { for (let i = 0; i < 160; i++) { const s = await p.evaluate(() => { try { return JSON.parse(localStorage['house.room']).i.length } catch (e) { return 0 } }); if (s === 28 * n) break; await W(250); } await W(400); };
  if (only === 'heap') {
    await open({ i: [], w: '#efece6', f: 0 }); const cat = await (await fetch(base.split('?')[0] + 'catalog.json')).json(), fit = new Set(cat.filter(x => (x.b || []).includes('Living')).flatMap(x => [x.id, ...(x.sp || []).map(q => q[0])]));
    await p.tap('#pile'); await W(200); ok('pile choices open', await p.isVisible('#dp'), await p.textContent('#dpt')); await p.screenshot({ path: S + 'ph1.png' }); await p.tap('#dps [data-v=room]'); await p.tap('#dpg'); await done(1); let d = await dbg();
    ok('28 things, all fit a living room', d.items.length === 28 && d.items.every(x => fit.has(x.id)), d.items.length + ' ' + d.items.filter(x => !fit.has(x.id)).map(x => x.id)); await p.screenshot({ path: S + 'ph2.png' });
    ok('heaped things are not tied', d.items.filter(x => x.p && x.lo).length > 3, d.items.filter(x => x.lo).length + ' loose');
    const top = d.items.filter(x => x.lo)[0], u = d.items.find(x => x.u === top.p); await drag([u.x, u.y], [Math.min(u.x + 200, 640), Math.min(u.y + 40, 470)]); d = await dbg(); ok('nothing floats after pulling one out', d.items.every(x => x.p || x.low < .02), JSON.stringify(d.items.filter(x => !x.p && x.low >= .02)));
    await p.tap('#pile'); await p.tap('#dps [data-v=any]'); await p.tap('#dpg'); await done(2); d = await dbg(); ok('anything: a wider mix', d.items.some(x => !fit.has(x.id)), d.items.slice(28).map(x => x.id).join(' '));
    await p.tap('#help'); await W(300); ok('how to play opens', await p.isVisible('#hw')); await p.screenshot({ path: S + 'ph3.png' }); await p.tap('#hwx'); ok('and closes', !await p.isVisible('#hw'));
  }
  if (only === 'music') {
    await open({ i: [it(1, 'grandp', -1.4, 0, -1.4, .5), it(2, 'parlor', 1.2, 0, -2.4), it(3, 'pstool', -.9, 0, -.4), it(4, 'digpi', 2.6, 0, -.9, -1.2)], w: '#efece6', f: 0 }); await calm(); await view({ yaw: 0, pitch: .3, dist: 5.4, t: [.2, .8, -1.2] }); await p.screenshot({ path: S + 'pm1.png' });
    await p.evaluate(v => G.call('load', v), { i: [it(1, 'tvw', 0, 1.6, -2.68, 0, 0), it(2, 'wfire', 0, .6, -2.69, 0, 0), it(3, 'sbar', 0, 1.1, -2.69, 0, 0), it(4, 'dclock', 1.3, 2.1, -2.69, 0, 0), it(5, 'wrecp', 1.1, 1.5, -2.69, 0, 0), it(6, 'wphone', 1.65, 1.5, -2.69, 0, 0), it(7, 'minis', -1.6, 2.3, -2.69, 0, 0), it(8, 'tvart', -1.5, 1.3, -2.69, 0, 0), it(9, 'whub', 2.0, 1.4, -2.69, 0, 0), it(10, 'thermo', 2.0, 1.7, -2.69, 0, 0), it(11, 'wspk', .85, 1.9, -2.69, 0, 0)], s: { 'living.0': ['paint', '#8f9d8c'] }, l: { t: .3, b: 0, w: 0, k: 1 } }); await calm(); await view({ yaw: 0, pitch: .05, dist: 4.2, t: [.1, 1.2, -2.4] }); await p.screenshot({ path: S + 'pm2.png' });
    for (const [q, w] of [['piano', 'grandp'], ['wall tv', 'tvw'], ['projector', 'pscreen'], ['thermostat', 'thermo']]) { const r = await search(q); ok('search ' + q, r.includes(w), r.join(' ')); }
    await p.evaluate(() => G.call('load', { i: [], s: {}, l: { t: .3, b: 0, w: 0, k: 1 } })); await place('wall tv', 'tvw', [150, 200]); const d = await dbg(), t = at(d, 'tvw'); ok('TV hangs on the wall', t && t.wl >= 0, JSON.stringify(t && t.pos)); ok('TV sizes', await p.isVisible('#sizes') && (await p.$$('#sizes button')).length === 5);
  }
  if (only === 'color') {   // any piece can become any color, scanned ones too
    await open({ i: [it(1, 'greench', -1.6, 0, -1.5), it(2, 'chest6', 0, 0, -2.3), it(3, 'sofa_a', 1.9, 0, -1.6), it(4, 'dtable', 0, 0, -.6)], w: '#efece6', f: 0 }); await calm(); await view({ yaw: 0, pitch: .3, dist: 5.4, t: [.1, .5, -1.4] }); await p.screenshot({ path: S + 'pc0.png' });
    let d; for (const [id, c, x, z] of [['greench', '#f3eee3', -1.6, -1.5], ['chest6', '#f7dbe0', 0, -2.3], ['sofa_a', '#2a4f80', 1.9, -1.6], ['dtable', '#fbfaf7', 0, -.6]]) {
      await view({ yaw: 0, pitch: id === 'dtable' ? 1.1 : .45, dist: 2.6, t: [x, .5, z] }); await W(300); d = await dbg(); const q = at(d, id); for (const o of [0, 25, 45, -30, 70]) { await tap(q.x, q.y + o); await W(600); if (await p.isVisible('#tools')) break; } if (!await p.isVisible('#mcl')) await p.tap('#mcb', { timeout: 4000 }); await W(200);
      if (id === 'greench') { ok('72 more colors', (await p.$$('#mcl button')).length === 72); await p.screenshot({ path: S + 'pc1.png' }); } await p.evaluate(c => document.querySelector(`#mcl [data-c="=${c}"]`).click(), c); await W(300); await p.evaluate(() => G.call('desel', {})); await W(300); }
    await view({ yaw: 0, pitch: .3, dist: 5.4, t: [.1, .5, -1.4] }); await W(400);
    const s = await p.evaluate(() => JSON.parse(localStorage['house.room'])); ok('colors kept', s.i.every(x => /^=#/.test(x[2])), s.i.map(x => x[2]).join(' ')); await p.screenshot({ path: S + 'pc2.png' });
  }
  if (only === 'lock') {
    const sv = () => p.evaluate(() => JSON.parse(localStorage['house.room']));
    await open({ i: [it(1, 'coffee', 0, 0, -1), it(2, 'plates', 0, .4, -1, 0, -1, 1)], w: '#efece6', f: 0 }); await calm(); await view({ yaw: 0, pitch: .5, dist: 3.4, t: [0, .3, -.8] });
    await p.tap('#room'); await W(300); await p.screenshot({ path: S + 'pl0.png' }); await p.tap('#lkb'); await W(400); let s = await sv(); ok('locked', (s.k || []).length === 1, JSON.stringify(s.k)); await p.screenshot({ path: S + 'pl1.png' });
    let d = await dbg(), c = at(d, 'coffee'); await tap(c.x, c.y - 18); ok('cannot be picked', !await p.isVisible('#tools'), await p.textContent('#hint')); await view({ yaw: 0, pitch: .5, dist: 3.4, t: [0, .3, -.8] }); await drag([c.x, c.y - 18], [c.x + 180, c.y]); d = await dbg(); ok('cannot be dragged', at(d, 'coffee').pos[0] === c.pos[0]);
    await view({ yaw: 0, pitch: .5, dist: 3.4, t: [0, .3, -.8] }); await place('apple', 'apple', [350, 420]); await W(900); d = await dbg(); ok('nothing can be added', d.items.length === 2, d.items.map(x => x.id).join()); await p.tap('#tray [data-id=apple], [data-id=apple]').catch(() => {}); await W(500); ok('not by tapping either', (await dbg()).items.length === 2);
    await p.tap('#pile'); await p.tap('#dpg'); await W(1500); ok('no pile', (await dbg()).items.length === 2);
    s = await sv(); const s0 = JSON.stringify(s.s); await p.tap('#paint'); await W(700); await tap(200, 170); s = await sv(); ok('no painting', JSON.stringify(s.s) === s0 && (await dbg()).items.length === 2, JSON.stringify(s.s)); await p.tap('#ptx'); await W(300);
    await p.tap('#room'); await p.tap('#empty'); await W(1200); await calm(); ok('Take everything out spares it', (await dbg()).items.length === 2);
    await p.reload(); await ready(); await calm(); s = await sv(); ok('still locked after reload', (s.k || []).length === 1); await p.tap('#room'); await W(200); ok('clear is off while locked', await p.$eval('#clrm', e => e.disabled)); await p.tap('#lkb'); await W(300); s = await sv(); ok('unlocked', !s.k);
    await p.tap('#room'); await W(200); await p.tap('#clrm'); await W(1000); ok('cleared', (await dbg()).items.length === 0); await p.tap('#undo'); await W(1200); await calm(); ok('undo brings it back', (await dbg()).items.length === 2);
  }
  if (/^tv/.test(only)) {   // televisions land on top of furniture, wherever on it you point
    const F = ['tvst', 'credenza', 'chest6', 'dtable', 'consol', 'sidet'], cat = await (await fetch(base.split('?')[0] + 'catalog.json')).json(), H = id => cat.find(x => x.id === id).s;
    for (const f of (process.env.F || { tv1: 'tvst,dtable,chest6', tv2: 'consol,sidet,credenza', tv3: 'tvst,dtable,credenza' }[only]).split(',')) for (const tv of (process.env.V || (only === 'tv3' ? 'oldtv' : 'tv')).split(',')) { const z = -2.65 + H(f)[2] / 2;
      if (!open.on) { open.on = 1; await open({ i: [], w: '#efece6', f: 0 }); } await p.evaluate(v => G.call('load', { ...v, s: {}, l: { t: .3, b: 0, w: 0, k: 1 } }), { i: [it(1, f, 0, 0, z), it(2, tv, 1.9, 0, -.4, .6)] }); await calm(); await view({ yaw: .15, pitch: .3, dist: 4, t: [.3, .6, -1.4] }); const out = [];
      for (const [n, y] of [['front', H(f)[1] * .45], ['top', H(f)[1]], ['wall above', H(f)[1] + .22]]) {
        let d = await dbg(), a = at(d, tv); const s = await p.evaluate(q => new Promise(r => { const o = G.on; G.on = (n, s) => { if (n === 'spot') { G.on = o; r(JSON.parse(s)) } else o(n, s) }; G.call('spot', { p: q }) }), [0, y, n === 'top' ? z : n === 'front' ? z + H(f)[2] / 2 : -2.69]);
        const g = await p.evaluate(q => new Promise(r => { const o = G.on; G.on = (n, s) => { if (n === 'spot') { G.on = o; r(JSON.parse(s)) } else o(n, s) }; G.call('spot', { p: q }) }), [a.pos[0], a.pos[1], a.pos[2]]);
        await drag([a.x, a.y], [a.x + s.x - g.x, a.y + s.y - g.y]); d = await dbg(); a = at(d, tv); out.push(n + (a.p === 1 && a.low > H(f)[1] * .55 && a.low < H(f)[1] + .03 || n === 'front' && !a.p && H(tv)[1] < H(f)[1] - .1 ? ' ok' : ' BAD ' + JSON.stringify([a.p, a.low, a.pos]))); await view({ yaw: .15, pitch: .3, dist: 4, t: [.3, .6, -1.4] });
      }
      ok(tv + ' on ' + f, !/BAD/.test(out), out.join(', ')); if (tv === 'tv') await p.screenshot({ path: S + 'tv_' + f + '.png' });
    }
  }
};
