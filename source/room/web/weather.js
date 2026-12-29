// The weather outside. By itself it follows the real weather near the player's town; the town is guessed from the device's time zone, never from its location.
(() => {
  const FIX = {   // cl clouds, fall 1 rain 2 snow, amt how much, wet/snow/ice on the ground, mist, dark, wind
    clear: { n: 'Clear' }, aurora: { n: 'Northern lights', aur: 1, snow: 1, pave: 0, veh: 0 }, some: { n: 'Some clouds', cl: .42 }, grey: { n: 'Cloudy', cl: 1 }, fog: { n: 'Fog', cl: 1, mist: 1.1, wet: .25, wind: 0 },
    rain: { n: 'Rain', cl: 1, fall: 1, amt: .7, wet: 1, mist: .09, dark: .2 }, storm: { n: 'Heavy rain', cl: 1, fall: 1, amt: 1, wet: 1, mist: .13, dark: .6, wind: 1 }, bolt: { n: 'Thunderstorm', cl: 1, fall: 1, amt: 1, wet: 1, mist: .15, dark: .85, tint: [.80, .85, .94], wind: 1.1, bolt: 1 },
    snow: { n: 'Snowing', cl: 1, fall: 2, amt: 1, snow: 1, mist: .11, wind: .3 }, white: { n: 'Snow on the ground', cl: .1, snow: 1, pave: 0, veh: 0 }, ice: { n: 'Ice', cl: .5, ice: 1, snow: .32, pave: 0, veh: 0 },
    smog: { n: 'Smog', cl: .55, mist: .36, tint: [1.02, .90, .70], wind: 0, dark: .15 }, sand: { n: 'Sandstorm', cl: .5, fall: 4, amt: 1, snow: .5, sand: 1, mist: 1.1, tint: [1.12, .80, .50], wind: 1.2, dark: .3 }
  };
  let turn = 0, send, store, now = {}, got = null, tell = () => {}, towns = null, zones = null, timer, last = 0;
  const lines = async f => (await (await fetch(f)).text()).split('\n').map(l => l.split('|'));
  const pick = () => store.get('house.wx', 'auto'), town = () => store.get('house.town', null);
  async function place() {   // the town that was chosen, or the middle of the time zone
    const t = town(); if (t) return t;
    zones = zones || await lines('zones.txt'); let z = ''; try { z = Intl.DateTimeFormat().resolvedOptions().timeZone } catch (e) {}
    const q = zones.find(x => x[0] === z); return q ? { n: z.split('/').pop().replace(/_/g, ' '), la: +q[2], lo: +q[3], c: q[1], guess: 1 } : null;
  }
  function read(j, at) {   // from a forecast to what the street looks like
    const L = j.properties.timeseries, k = Math.max(0, L.findIndex(x => Date.parse(x.time) > at) - 1), d = L[k].data, i = d.instant.details, h = d.next_1_hours || d.next_6_hours || { summary: {}, details: {} };
    const s = h.summary.symbol_code || '', mm = (h.details || {}).precipitation_amount || 0, T = i.air_temperature, w = { cl: Math.min(1, (i.cloud_area_fraction || 0) / 100) ** 1.2, wind: Math.min(1.2, (i.wind_speed || 0) / 9), t: T };
    if (/snow/.test(s)) Object.assign(w, { fall: 2, amt: Math.min(1, .45 + mm * .4), mist: .10, cl: Math.max(w.cl, .9) });
    else if (/rain|sleet/.test(s)) Object.assign(w, { fall: 1, amt: Math.min(1, .4 + mm * .22), mist: .06 + Math.min(.14, mm * .025), cl: Math.max(w.cl, .8), dark: Math.min(.6, mm * .1) + (/thunder/.test(s) ? .2 : 0), bolt: /thunder/.test(s) ? 1 : 0 });
    if (/fog/.test(s)) Object.assign(w, { mist: 1.1, cl: 1, wet: .25 });
    // what has gathered on the ground since the last look
    const o = store.get('house.ground', null), hr = o ? Math.min(240, (at - o.at) / 36e5) : 0; let sn = o ? o.sn : T <= -5 ? .6 : 0, we = o ? o.we : 0;
    sn = Math.max(0, sn - hr * Math.max(0, T) * .03); we = Math.max(0, we - hr * .5);
    if (w.fall === 2 && T < 2) sn = Math.min(1, Math.max(sn, .55) + hr * .2 + mm * .2); if (w.fall === 1) { we = 1; if (T > 0) sn = Math.max(0, sn - .15) }
    const ls = w.fall === 2 ? at : o ? o.ls || 0 : 0, dug = at - ls > 36e5 ? 0 : 1;   // an hour after the last flakes, walks, drives and cars are cleared
    store.set('house.ground', { sn, we, at, ls }); w.snow = sn; w.pave = w.veh = dug; if (T <= 0 && we > .2) { w.ice = we; w.wet = 0 } else w.wet = Math.max(w.wet || 0, we); return w;
  }
  // the season outside: leaves turn and fall where winters are cold enough for it, at the time of year that suits how far from the equator it is
  const SEAS = { auto: 'By the date', green: 'Spring and summer', fall: 'Fall colors', bare: 'Bare trees' };
  function season(la, d) {
    const a = Math.abs(la); if (a < 31 || a > 68) return {}; const n = (d - new Date(d.getFullYear(), 0, 0)) / 864e5, y = (n + (la < 0 ? 182.6 : 0)) % 365.25, on = 268 + (52 - a) * 1.5, f = (p, q) => Math.max(0, Math.min(1, (y - p) / (q - p)));
    if (y < 105 + (a - 42) * 1.2) return { bare: .97 }; if (y < on) return {}; const b = f(on + 26, on + 62); return { aut: f(on, on + 22), bare: b * .97, leaves: b > .02 && b < .98 ? 1 : f(on + 8, on + 26) * .5 };
  }
  function dress(w) {   // the season goes on top of any weather
    const k = store.get('house.season', 'auto'), t = store.get('house.town', null), c = store.get('house.wxnow', null), la = t ? t.la : c && c.key ? +c.key.split(',')[0] : got && got.at ? got.at.la : 0;
    const q = k === 'fall' ? { aut: 1, bare: .30, leaves: 1 } : k === 'bare' ? { bare: .97 } : k === 'green' ? {} : navigator.webdriver && !window.SEASON ? {} : season(la, window.SEASON ? new Date(window.SEASON) : new Date()), o = { ...w, aut: q.aut || 0, bare: q.bare || 0 };
    if (!o.aur && k0() && (Math.abs(la) > 62 || window.ARCTIC && ARCTIC())) o.aur = .6;   // on clear nights they also come by themselves in the far north, and where a house from there stands
    if (q.leaves && !o.fall) { o.fall = 3; o.amt = .035 * q.leaves * (1 + (o.wind || 0)) } return o;
  }
  const k0 = () => pick() === 'auto' || pick() === 'clear' || pick() === 'white';
  const NAME = w => w.fall === 2 ? 'snowing' : w.fall === 1 ? (w.bolt ? 'thunderstorm' : w.amt > .8 ? 'heavy rain' : 'rain') : w.mist > .6 ? 'fog' : w.snow > .4 ? 'snow on the ground' : w.ice > .4 ? 'icy' : w.cl > .85 ? 'cloudy' : w.cl > .4 ? 'some clouds' : 'clear';
  async function real(force) {
    // one report serves three hours, as the weather service asks
    const p = await place(); if (!p) return null; const c = store.get('house.wxnow', null), at = Date.now(), key = p.la.toFixed(1) + ',' + p.lo.toFixed(1); let j = c && c.key === key && at - c.at < 108e5 && !force ? c.j : null;
    if (!j) {
      const r = await fetch(`https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=${p.la.toFixed(1)}&lon=${p.lo.toFixed(1)}`); if (!r.ok) throw Error('weather ' + r.status);
      const f = await r.json(); j = { properties: { timeseries: f.properties.timeseries.slice(0, 18) } }; if (c && c.key !== key) store.set('house.ground', null); store.set('house.wxnow', { key, at, j });
    }
    return { ...read(j, at), at: p };
  }
  function put(w) { now = { ...w, set: 1 }; send('weather', { cl: 0, fall: 0, amt: 0, wet: 0, snow: 0, ice: 0, mist: 0, dark: 0, wind: .25, pave: 1, veh: 1, tint: [1, 1, 1], sand: 0, bolt: 0, aur: 0, ...dress(w) }); if (window.Sound && Sound.rain) Sound.rain(w.fall === 1 ? w.amt : 0, w.wind || .2) }
  async function run(force) {
    const k = pick(), my = ++turn; clearTimeout(timer); last = Date.now();
    if (k !== 'auto') { got = null; put(FIX[k] || {}); return tell() }
    let g = null, bad = 0; try { g = await real(force) } catch (e) { bad = 1 } if (my !== turn) return; got = g; if (!bad) put(g || {}); else if (!now.set) put({}); tell();   // a report that comes in after the player has chosen something else is dropped
    timer = setTimeout(run, now.fall === 2 || now.pave ? 12e5 : 36e5);
  }
  window.Weather = {
    FIX, SEAS, season: () => store.get('house.season', 'auto'), setSeason(k) { store.set('house.season', k); put(now) }, start(s, st, cb) { send = s; store = st; tell = cb || tell; return run() }, now: () => now,
    pick, set(k) { store.set('house.wx', k); return run() }, async town(t) { store.set('house.town', t); store.set('house.wx', 'auto'); return run() },
    async label() { if (pick() !== 'auto') return ''; const p = await place(); return p ? (got ? `${p.n}: ${NAME(got)}, ${Math.round(got.t * (/^(US|LR|MM)$/.test(p.c || '') || p.f ? 1.8 : 1) + (/^(US|LR|MM)$/.test(p.c || '') || p.f ? 32 : 0))}°. Change town` : `${p.n}: can’t reach the weather right now. Change town`) : 'Choose your town' },
    async find(q) { towns = towns || await lines('towns.txt'); const f = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); q = f(q.trim()); if (q.length < 2) return []; const a = towns.filter(t => f(t[0]).startsWith(q)); return [...a, ...towns.filter(t => !a.includes(t) && f(t[0]).includes(q))].slice(0, 8).map(t => ({ n: t[0], la: +t[1], lo: +t[2] })) },
    async country() { zones = zones || await lines('zones.txt'); let z = ''; try { z = Intl.DateTimeFormat().resolvedOptions().timeZone } catch (e) {} const q = zones.find(x => x[0] === z); return q ? q[1] : '' }
  };
  addEventListener('visibilitychange', () => { if (!document.hidden && send && pick() === 'auto' && Date.now() - last > 18e5) run() });
})();
// what the light outside is like right now at the player's own clock: 0 morning, .3 day, .62 sunset, .8 dusk, 1 night
window.sunTime = (store, d = new Date()) => {
  const c = store.get('house.town', null), w = store.get('house.wxnow', null), y = d.getFullYear(), off = -Math.max(new Date(y, 0, 1).getTimezoneOffset(), new Date(y, 6, 1).getTimezoneOffset()) / 60;
  let la = 40, lo = off * 15; const k = c ? [c.la, c.lo] : w && w.key ? w.key.split(',').map(Number) : null; if (k && isFinite(k[0]) && Math.abs(k[1] - lo) < 24) { la = k[0]; lo = k[1] } la = Math.max(-58, Math.min(58, la));
  const h = (((d.getUTCHours() + d.getUTCMinutes() / 60 + lo / 15) % 24) + 24) % 24, n = (d - new Date(y, 0, 0)) / 864e5, R = Math.PI / 180, de = -23.44 * Math.cos(2 * Math.PI * (n + 10) / 365) * R, f = la * R;
  const el = x => Math.asin(Math.sin(f) * Math.sin(de) + Math.cos(f) * Math.cos(de) * Math.cos((x - 12) * 15 * R)) / R, e = el(h), top = Math.min(30, el(12) * .85), am = h < 12, m = (a, b, p, q) => p + (q - p) * Math.max(0, Math.min(1, (e - a) / (b - a)));
  const r = e >= top ? .3 : e < -5 ? m(-12, -5, 1, .8) : am ? (e < 3 ? m(-5, 3, .8, .62) : m(3, top, 0, .3)) : e < 5 ? m(-5, 5, .8, .62) : m(5, top, .62, .3); return Math.round(r * 1000) / 1000;
};
