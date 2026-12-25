// the outside view: a neighbour can be tapped, a painted outside changes at once and can be undone
const { chromium } = require('playwright');
(async () => {
  const [, , u, h] = process.argv, S = '/tmp/claude-0/s/865137171667/scratchpad/';
  const ok = (n, c, d) => console.log(c ? 'ok  ' : 'FAIL', n, d ?? '');
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1100, height: 720 } });
  p.on('pageerror', e => ok('page error', 0, e.message));
  await p.addInitScript(() => {
    window.LOG = [];
    const t = setInterval(() => { if (window.G && !G.w) { G.w = 1; const o = G.on.bind(G); G.on = (n, d) => { if (['nbr', 'painted', 'mode'].includes(n)) LOG.push([n, d.slice(0, 120)]); return o(n, d); }; clearInterval(t); } }, 5);
  });
  await p.goto(u + '?hq&house=' + h);
  await p.waitForFunction(() => window.READY, null, { timeout: 200000 });
  await p.waitForFunction(() => window.HOOD, null, { timeout: 150000 });
  await p.evaluate(() => G.call('outside', { on: true }));
  await p.waitForTimeout(9000);
  await p.mouse.click(...(h === 'craft' ? [860, 270] : [250, 320])); await p.waitForTimeout(3000);
  const l = await p.evaluate(() => LOG.filter(x => x[0] === 'nbr').map(x => JSON.parse(x[1]).h));
  ok('neighbour card', l.length && l[0], [l, await p.evaluate(() => (document.getElementById('sc') || document.body).innerText.slice(0, 90))]);
  await p.screenshot({ path: S + 'nbr0.png' });
  await p.mouse.click(1050, 250); await p.waitForTimeout(1200);
  await p.click('#paint'); await p.waitForTimeout(1500);
  const sw = await p.$$('#pcol button'); if (sw.length) await sw[Math.min(8, sw.length - 1)].click();
  await p.waitForTimeout(700); await p.mouse.click(...(h === 'craft' ? [485, 325] : [690, 350])); await p.waitForTimeout(4000);
  ok('painted outside', await p.evaluate(() => LOG.some(x => x[0] === 'painted')), sw.length);
  await p.screenshot({ path: S + 'nbr1.png' });
  await p.click('#undo'); await p.waitForTimeout(4000);
  await p.screenshot({ path: S + 'nbr2.png' });
  await b.close();
})();
