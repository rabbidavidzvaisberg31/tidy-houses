// Every sound is synthesised here, so there are no audio files to download.
(() => {
  let ac, out, mus, on = true, step = 0, timer;
  const scale = [0, 2, 4, 7, 9], midi = m => 440 * 2 ** ((m - 69) / 12), note = i => midi(72 + scale[i % 5] + 12 * Math.floor(i / 5));
  const rnd = (a, b) => a + Math.random() * (b - a);
  function init() {
    if (ac) { if (ac.state !== 'running') ac.resume(); return; }
    ac = new (window.AudioContext || window.webkitAudioContext)();
    const c = ac.createDynamicsCompressor(); out = ac.createGain(); out.gain.value = on ? .8 : 0; out.connect(c); c.connect(ac.destination);
    const len = ac.sampleRate * 1.6, ir = ac.createBuffer(2, len, ac.sampleRate);
    for (let k = 0; k < 2; k++) { const d = ir.getChannelData(k); for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / len) ** 3; }
    const rv = ac.createConvolver(); rv.buffer = ir; const wet = ac.createGain(); wet.gain.value = .22; out.rev = rv; rv.connect(wet); wet.connect(out);
    mus = ac.createGain(); mus.gain.value = .5; mus.connect(out); mus.connect(rv);
  }
  function tone(f, t, d, v, type = 'sine', to = out, f2) {
    const o = ac.createOscillator(), g = ac.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + d);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .004); g.gain.exponentialRampToValueAtTime(.0001, t + d); o.connect(g); g.connect(to); if (to === out) g.connect(out.rev); o.start(t); o.stop(t + d + .02);
  }
  let nb;
  function noise(t, d, v, f, q = 1, type = 'bandpass', f2) {
    if (!nb) { nb = ac.createBuffer(1, ac.sampleRate, ac.sampleRate); const a = nb.getChannelData(0); for (let i = 0; i < a.length; i++) a[i] = Math.random() * 2 - 1; }
    const s = ac.createBufferSource(), b = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = nb; b.type = type; b.Q.value = q; b.frequency.setValueAtTime(f, t); if (f2) b.frequency.exponentialRampToValueAtTime(f2, t + d);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + Math.min(.01, d / 4)); g.gain.exponentialRampToValueAtTime(.0001, t + d); s.connect(b); b.connect(g); g.connect(out); s.start(t, Math.random() * .5, d + .02);
  }
  const bell = (f, t, v = .16) => { tone(f, t, .7, v); tone(f * 2, t, .35, v * .4); tone(f * 4.1, t, .12, v * .18); };
  const S = {
    pop: (t, p) => { tone(300 + p * 60, t, .1, .3, 'sine', out, 700 + p * 90); noise(t, .03, .12, 2400); },
    snap: (t, p) => { tone(190, t, .07, .4, 'sine', out, 95); noise(t, .025, .3, 3200, .8); bell(note(p), t + .02); },
    mat_soft: t => noise(t, .14, .22, 700, .6, 'lowpass'), mat_glass: t => { tone(rnd(2300, 2700), t, .22, .07); tone(rnd(3700, 4100), t, .15, .035); },
    mat_metal: t => { tone(1750, t, .18, .05, 'triangle'); tone(2930, t, .22, .035); }, mat_wood: t => { tone(420, t, .05, .2, 'triangle', out, 260); noise(t, .02, .14, 1500); },
    pick: (t, p) => { tone(520 + p * 18, t, .06, .13, 'sine', out, 780 + p * 18); }, whoosh: t => noise(t, .24, .13, 500, 1, 'bandpass', 1700),
    boop: (t, p) => tone(330 + p * 34, t, .13, .18, 'sine', out, 480 + p * 34), tick: t => { noise(t, .02, .2, 3800); tone(900, t, .03, .08); }, thunk: t => tone(170, t, .12, .3, 'sine', out, 110),
    garage: t => { noise(t, 1.6, .16, 170, .8, 'lowpass', 320); for (let i = 0; i < 16; i++) noise(t + i * .1, .035, .07, 1100 + (i % 3) * 250, 2); tone(74, t, 1.5, .10, 'triangle', out, 86); tone(120, t + 1.55, .14, .3, 'sine', out, 70); },
    tape: t => { for (let i = 0; i < 13; i++) noise(t + i * .024, .024, .16 + i * .012, 1700 + i * 170, 2); }, paper: t => { for (let i = 0; i < 9; i++) noise(t + i * .035 + rnd(0, .02), .05, rnd(.08, .2), rnd(2200, 5200), .8); },
    chest: t => { tone(210, t, .3, .07, 'sawtooth', out, 330); bell(note(5), t + .25); bell(note(7), t + .35); bell(note(9), t + .45); }, drop: t => { tone(120, t + .16, .16, .45, 'sine', out, 60); noise(t + .16, .09, .24, 500, .6, 'lowpass'); },
    flatten: t => { noise(t, .18, .3, 900, .7, 'lowpass'); tone(140, t, .14, .3, 'sine', out, 70); }, cloth: (t, p) => { noise(t, .17, .24, 1100 + p * 250, .7); },
    scrub: (t, p) => { noise(t, .1, .13, 1900 + p * 170, 3, 'bandpass', 2700 + p * 200); tone(620 + p * 45, t, .07, .035, 'triangle', out, 800 + p * 50); }, leaf: t => { noise(t, .08, .15, rnd(3000, 5200), .7); noise(t + .04, .06, .1, rnd(2500, 4000), .7); },
    oar: (t, p) => { noise(t, .05 + .07 * p, .42, 760, .8, 'bandpass', 1500); noise(t + .30, .03 + .03 * p, .3, 2400, 1.4, 'bandpass', 1300); tone(rnd(300, 420), t + .06, .09, .02, 'sine', out, 700); },
    pour: (t, p) => { tone(note(0) * .5 * 2 ** (p / 20), t, .05, .09, 'triangle'); noise(t, .03, .1, 2600 + p * 110, 2); },
    ding: t => { bell(midi(84), t, .16); bell(midi(79), t + .22, .14); }, sparkle: t => [0, 2, 4, 7].forEach((n, i) => bell(note(n + 5), t + i * .05, .08)), arp: (t, p) => bell(note(2 + p % 13), t, .09), clue: t => [0, 4, 7].forEach((n, i) => bell(midi(76 + n), t + i * .08, .15)),
    paint: t => { noise(t, .32, .16, 600, .8, 'lowpass', 1800); bell(note(6), t + .22, .1); }, win: t => { [0, 2, 4, 5, 7, 9, 10, 12].forEach((n, i) => bell(note(n), t + i * .09, .15)); [60, 64, 67, 72].forEach(m => tone(midi(m), t + .75, 1.8, .09, 'triangle')); },
    tap: (t, p) => { tone(p ? 520 : 390, t, .05, .08, 'triangle', out, p ? 700 : 300); noise(t, .03, .10, 2600, 2); if (!p) noise(t + .18, .05, .06, 1500, 5); },
    curtain: (t, p) => { noise(t, .85, .10, p ? 1700 : 2300, .9, 'bandpass', p ? 2500 : 1500); for (let i = 0; i < 7; i++) tone(rnd(3100, 4300), t + .06 + i * .11 + rnd(0, .03), .035, .018, 'triangle'); },
    window: (t, p) => { noise(t, .42, .15, p ? 420 : 900, 1.2, 'bandpass', p ? 1300 : 380); tone(p ? 210 : 150, t + (p ? .02 : .40), .07, .16, 'triangle', out, p ? 150 : 95); noise(t + (p ? 0 : .42), .03, .14, 1500); },
    ui: t => { tone(620, t, .06, .12, 'sine', out, 860); }
  };
  const chords = { beach: [[60, 64, 67, 71], [57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 67]], pent: [[65, 69, 72, 76], [62, 65, 69, 72], [58, 62, 65, 69], [60, 64, 67, 70]], tree: [[55, 59, 62, 64], [52, 55, 59, 62], [48, 52, 55, 59], [50, 54, 57, 60]], castle: [[62, 66, 69, 73], [59, 62, 66, 69], [55, 59, 62, 66], [57, 61, 64, 67]] };
  const pluck = (m, t, v) => { tone(midi(m), t, .9, v, 'triangle', mus); tone(midi(m + 12), t, .3, v * .3, 'sine', mus); };
  function music(game) {
    clearInterval(timer); if (!game || !ac) return; let next = ac.currentTime + .4; step = 0; const C = chords[game], b = { beach: .30, pent: .26, tree: .34, castle: .32 }[game];
    timer = setInterval(() => { if (ac.state !== 'running') { next = ac.currentTime + .2; return; } if (next < ac.currentTime) next = ac.currentTime + .1;
      while (next < ac.currentTime + .5) { const c = C[Math.floor(step / 16) % 4], s = step % 8; if (s === 0) tone(midi(c[0] - 12), next, b * 7, .11, 'sine', mus); if ([0, 3, 4, 6].includes(s) || Math.random() < .2) pluck(c[(s * 3 + (step >> 3)) % 4] + 12 * (Math.random() < .3 ? 1 : 0), next, .055); if (Math.random() < .13) pluck(c[Math.floor(rnd(0, 4))] + 24, next, .03); next += b; step++; } }, 120);
  }
  let rn, rv = 0, air_ = 0; const air = n => { air_ = n; if (rn) rain(rv); };   // rain: soft noise that never stops, louder outdoors
  function rain(v) {
    rv = v; if (!ac) return; if (!rn) { if (!v) return; const len = ac.sampleRate * 3, b = ac.createBuffer(1, len, ac.sampleRate), d = b.getChannelData(0); let p = 0; for (let i = 0; i < len; i++) { const w = Math.random() * 2 - 1; p = p * .94 + w * .06; d[i] = p * 2.2 + w * .22 * (Math.random() < .02 ? 3 : .5); }
      for (let i = 0; i < 4000; i++) { const k = i / 4000; d[i] = d[i] * k + d[len - 4000 + i] * (1 - k); }
      const s = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = b; s.loop = true; s.loopEnd = (len - 4000) / ac.sampleRate; f.type = 'lowpass'; f.frequency.value = 5200; g.gain.value = 0; s.connect(f); f.connect(g); g.connect(out); s.start(); rn = { f, g }; }
    const inn = !/[?&]house=street/.test(location.search); rn.f.frequency.setTargetAtTime(inn ? (air_ ? 3400 : 1100) : 5200, ac.currentTime, .4); rn.g.gain.setTargetAtTime(v * (inn ? (air_ ? .15 : .10) : .16), ac.currentTime, .8);
  }
  let wn, wv = 0;   // running water: a taller, brighter noise than rain, with a slow gurgle in it
  function water(v) {
    wv = v; if (!ac) return; if (!wn) { if (!v) return; const len = ac.sampleRate * 2, b = ac.createBuffer(1, len, ac.sampleRate), d = b.getChannelData(0); for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * (.55 + .45 * Math.sin(i / ac.sampleRate * 2 * Math.PI * 7.5) * Math.sin(i / ac.sampleRate * 2 * Math.PI * 3));
      const s = ac.createBufferSource(), f = ac.createBiquadFilter(), h = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = b; s.loop = true; f.type = 'bandpass'; f.frequency.value = 1500; f.Q.value = .5; h.type = 'highpass'; h.frequency.value = 420; g.gain.value = 0; s.connect(f); f.connect(h); h.connect(g); g.connect(out); s.start();
      const o = ac.createOscillator(), q = ac.createGain(); o.frequency.value = .9; q.gain.value = 260; o.connect(q); q.connect(f.frequency); o.start(); wn = { g }; }
    wn.g.gain.setTargetAtTime(v * .13, ac.currentTime, .25);
  }
  function thunder(t0) {   // a low, soft roll some seconds after the light
    if (!ac || !on) return; const t = ac.currentTime + (t0 || 1), d = 4.2, len = Math.floor(ac.sampleRate * d), b = ac.createBuffer(1, len, ac.sampleRate), x = b.getChannelData(0); let p = 0;
    for (let i = 0; i < len; i++) { const u = i / len; p = p * .985 + (Math.random() * 2 - 1) * .015; x[i] = p * 9 * Math.min(1, u * 14) * Math.pow(1 - u, 1.8) * (.6 + .4 * Math.sin(u * 23 + 3 * Math.sin(u * 9))); }
    const s = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = b; f.type = 'lowpass'; f.frequency.value = 260; g.gain.value = air_ || /[?&]house=street/.test(location.search) ? .5 : .28; s.connect(f); f.connect(g); g.connect(out); s.start(t);
  }
  let mo, wa;   // the golf cart's electric hum, higher as it goes faster; a boat's motor is deeper, and one without only has the water along its sides
  function motor(v, k) {
    if (ac && (k || wa)) {
      if (!wa) { const len = Math.floor(ac.sampleRate * 2.5), b = ac.createBuffer(1, len, ac.sampleRate), x = b.getChannelData(0); let p = 0; for (let i = 0; i < len; i++) { p = p * .96 + (Math.random() * 2 - 1) * .04; x[i] = p * 5 * (.7 + .3 * Math.sin(i / len * 6.2832 * 3)); } for (let i = 0; i < 3000; i++) { const q = i / 3000; x[i] = x[i] * q + x[len - 3000 + i] * (1 - q); }
        const s = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = b; s.loop = true; s.loopEnd = (len - 3000) / ac.sampleRate; f.type = 'lowpass'; g.gain.value = 0; s.connect(f); f.connect(g); g.connect(out); s.start(); wa = { f, g }; }
      wa.f.frequency.setTargetAtTime(500 + 1500 * v, ac.currentTime, .3); wa.g.gain.setTargetAtTime(k ? .03 + .16 * v : 0, ac.currentTime, .3); if (k && k !== 'm' && k !== 'e') return;
      if (k === 'm') v = v ? .05 + v * .45 : 0;
    }
    if (!ac) return; if (!mo) { if (!v) return; const a = ac.createOscillator(), b = ac.createOscillator(), f = ac.createBiquadFilter(), g = ac.createGain(); a.type = 'triangle'; b.type = 'sawtooth'; f.type = 'lowpass'; f.frequency.value = 520; g.gain.value = 0; a.connect(f); b.connect(f); f.connect(g); g.connect(out); a.start(); b.start(); mo = { a, b, f, g }; }
    const t = ac.currentTime; mo.a.frequency.setTargetAtTime(70 + 190 * v, t, .15); mo.b.frequency.setTargetAtTime(141 + 384 * v, t, .15); mo.f.frequency.setTargetAtTime(300 + 700 * v, t, .2); mo.g.gain.setTargetAtTime(v ? .025 + .045 * v : 0, t, .12);
  }
  const mute = v => { on = !v; if (ac) out.gain.setTargetAtTime(on ? .8 : 0, ac.currentTime, .05); };
  const wakeup = () => { init(); if (rv && !rn) rain(rv); if (wv && !wn) water(wv); }; addEventListener('pointerdown', wakeup, true); addEventListener('touchend', wakeup, true);
  document.addEventListener('visibilitychange', () => { if (ac) document.hidden ? ac.suspend() : ac.resume(); });
  window.Sound = { play(n, p = 0) { if (!ac || !on || !S[n]) return; try { S[n](ac.currentTime + .004, +p || 0); } catch (e) {} }, music, mute, rain, water, thunder, motor, air };
})();
