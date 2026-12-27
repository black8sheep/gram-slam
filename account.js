/* Sign-in with Google, so a saved run follows the player to any browser. Optional: signed out, everything stays on this device.
   The account is the one Black Sheep and Constellation already use, kept by sleepblacksheep.org. This file only talks to it. */
'use strict';
const Account = (() => {
  const API = 'https://sleepblacksheep.org', GCID = '241341988439-5s9v6i7nj2p0nndfkku013kng26k9vf5.apps.googleusercontent.com', HERE = /(^|\.)gramslam\.org$|^127\.0\.0\.1$/.test(location.hostname);
  const P = 'cshock-', $ = id => document.getElementById(id), get = (k, d = null) => { try { return JSON.parse(localStorage.getItem(P + k)) ?? d; } catch { return d; } }, set = (k, v) => { try { v == null ? localStorage.removeItem(P + k) : localStorage.setItem(P + k, JSON.stringify(v)); } catch {} };
  const esc = s => String(s || '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]), same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
  const SLOTS = ['save', 'save-one']; /* Full Code and One Shot each keep a run */
  let H = null, timer = 0, busy = null, clash = null, note = '', gsi = null, armed = false;
  const tok = () => get('tok', ''), on = () => !!(tok() && get('acct'));

  /* what goes to the account: the run in progress, the cheat sheet, the answered questions, the best results */
  const mine = () => { const me = get('me', {}); return { runs: Object.fromEntries(SLOTS.map(k => [k, get(k)])), met: me.met || [], log: me.log || [], map: me.map || [], one: get('best'), full: get('best-culture'), tut: get('opt', {}).tut === false, ...(me.self == null ? {} : { self: me.self }) }; };
  const better = (a, b, f) => !a ? b : !b ? a : f(b, a) ? b : a;
  /* everything but the run itself simply adds up, so neither device loses anything */
  function blend(c) {
    const m = mine(), met = [...new Set([...(c.met || []), ...m.met])].filter(k => typeof k === 'string').slice(0, 60), log = [...(c.log || []).filter(r => r && !m.log.some(q => q.q === r.q)), ...m.log].slice(-200);
    const one = better(m.one, c.one, (x, y) => x.rung > y.rung || x.rung === y.rung && x.at > y.at), full = better(m.full, c.full, (x, y) => x.score > y.score);
    H.me.met = met; H.me.log = log; H.me.map = [...new Set([...(c.map || []), ...m.map])].filter(k => typeof k === 'string').slice(0, 9); if (m.self == null && c.self != null) H.me.self = c.self; set('me', H.me); if (one) set('best', one); if (full) set('best-culture', full); if (c.tut && H.opt.tut) { H.opt.tut = false; set('opt', H.opt); H.ui(); }
    const n = mine(); return !(same(n.met, c.met) && same(n.map, c.map || []) && same(n.log, c.log) && same(n.one, c.one || null) && same(n.full, c.full || null) && n.tut === !!c.tut && (n.self ?? null) === (c.self ?? null));
  }
  async function api(path, o = {}) {
    const h = { 'content-type': 'application/json' }, t = tok(); if (t) h.authorization = 'Bearer ' + t;
    const r = await fetch(API + path, { ...o, headers: h }); if (r.status === 401 && t) { gone(); face(); } return r;
  }
  function gone() { set('tok', null); set('acct', null); set('ver', null); set('dirty', 1); clash = null; }

  /* read the account's copy and settle it with this device's. Only ever swaps the run while the start page is up */
  async function pull() {
    if (!on()) return; const r = await api('/api/me/save?g=gs'); if (!r.ok) return; const c = await r.json(); if (c.u) set('acct', c.u); return settle(c);
  }
  async function settle(c) {
const v = get('ver', 0), dirty = !!get('dirty', 1); if (!c.d) { set('ver', c.v); return push(true); }
    const more = blend(c.d), left = [];
    if (c.v !== v && H.free()) for (const k of SLOTS) { const s = (c.d.runs || {})[k] || null, m = get(k); if (same(s, m)) continue; if (!dirty || !m) set(k, s); else if (s) left.push({ k, s }); /* a run only this device has is kept */ }
    set('ver', c.v); const n = mine(); H.menu(); face(); if (left.length) { clash = left; return ask(); }
    if (more || !same(n.runs, c.d.runs)) { if (H.free() || dirty) return push(true); } else set('dirty', 0);
  }
  async function push(now, last) {
    clearTimeout(timer); if (!on() || clash) return; if (!now) { timer = setTimeout(() => push(true).catch(() => {}), 2500); return; }
    const body = JSON.stringify({ g: 'gs', v: get('ver', 0), d: mine() }); set('dirty', 0); let r; try { r = await api('/api/me/save', { method: 'POST', body, keepalive: !!last && body.length < 60000 }); } catch (e) { set('dirty', 1); note = 'offline'; face(); return; }
    if (r.status === 409) { set('dirty', 1); const c = await r.json(); if (H.free()) return settle(c); blend(c.d || {}); set('ver', c.v); return push(true); /* playing here right now, so this run is the current one */ }
    if (r.ok) { const d = await r.json(); set('ver', d.v); if (d.u) set('acct', d.u); note = ''; } else { set('dirty', 1); note = 'offline'; } face();
  }
  /* called whenever the game stores something worth keeping */
  const touch = () => { set('dirty', 1); push().catch(() => {}); };
  const run = f => busy = Promise.resolve().then(f).catch(() => { note = 'offline'; face(); }).finally(() => { busy = null; });

  /* two different runs, one on each side: the player picks */
  function ask() { const q = clash[0], d = (s, w) => `<button class="btn pickS" data-w="${w}"><b>${w === 'here' ? 'This device' : 'Your account'}</b><span>${esc(H.about(s))}</span></button>`; $('pkB').innerHTML = d(get(q.k), 'here') + d(q.s, 'acct'); for (const b of $('pkB').children) b.onclick = () => { if (!clash) return; if (b.dataset.w === 'acct') set(q.k, q.s); clash.shift(); if (clash.length) return ask(); clash = null; set('dirty', 1); H.close(); H.menu(); face(); run(() => push(true)); }; H.show($('pickS')); }

  function face() {
    const b = $('acctB'); if (b) b.querySelector('span').textContent = on() ? 'ACCOUNT' : 'SIGN IN'; const B = $('acB'); if (!B || $('acct').hidden) return; $('acT').textContent = on() ? 'Account' : 'Sign in'; const a = get('acct') || {};
    if (on()) { const g = H.progress(); B.innerHTML = `<p class="acE">${esc(a.e || a.n)}</p><div class="siD acP">${g.rows.map(r => `<div class="siR ${r.cls}"><span>${r.name}</span><i><b style="width:${r.pct}%"></b></i><em>${r.val}</em>${r.sub ? `<small>${esc(r.sub)}</small>` : ''}</div>`).join('')}${g.best.map(t => `<p class="acR">${esc(t)}</p>`).join('')}</div><p class="dim">${note === 'offline' ? 'Could not reach your account. Progress is safe on this device and will be sent later.' : 'Your saved game, cheat sheet and best results are kept with this account. Sign in anywhere to pick up where you left off.'}</p><div class="grid2"><button class="btn" id="acOut">Sign out</button><button class="btn" id="acDel">Delete account</button></div><p class="dim" id="acM" role="status"></p>`;
      $('acOut').onclick = async () => { $('acOut').disabled = true; try { await push(true); await api('/api/auth/logout', { method: 'POST' }); } catch {} gone(); face(); };
      $('acDel').onclick = () => { const x = $('acDel'); if (!x.dataset.sure) { x.dataset.sure = 1; x.textContent = 'Yes, delete it'; $('acM').textContent = 'This removes your one account for Gram Slam, Black Sheep and Constellation, with everything saved in it. It cannot be undone.'; return; } x.disabled = true; api('/api/me', { method: 'DELETE' }).then(r => { if (!r.ok) throw 0; gone(); face(); if ($('acM')) $('acM').textContent = 'Account deleted.'; }).catch(() => { x.disabled = false; $('acM').textContent = 'Could not delete it right now. Try again later.'; }); };
    } else { B.innerHTML = `<div class="si"><p class="siL">Pick up your run where you left it, on any device.</p><div class="siD" aria-hidden="true"><p class="siT">Example</p><div class="siR"><span>Full Code</span><i><b style="width:62%"></b></i><em>Stage 6</em></div><div class="siR b"><span>One Shot</span><i><b style="width:34%"></b></i><em>Stage 3</em></div><div class="siR c"><span>Cheat sheet</span><i><b style="width:80%"></b></i><em>12/15</em></div></div><ul class="siP"><li>Both saved runs, on your phone and laptop</li><li>Your cheat sheet, answered questions and best results</li><li>One account for Gram Slam, Black Sheep and Constellation</li></ul><div id="gbtn"><span class="siH">Continue with Google</span></div><p class="siF" id="acM" role="status">${HERE ? '' : 'The button works on gramslam.org, not in this preview.'}</p><p class="siF">Free. Google shares only your name and email with us, and you can delete your account anytime.</p></div>`; if (HERE) button(); }
  }
  /* Google's script loads only when a signed-out player opens this panel */
  function button() {
    gsi = gsi || new Promise((ok, no) => { const s = document.createElement('script'); s.src = 'https://accounts.google.com/gsi/client'; s.async = true; s.onload = ok; s.onerror = () => { gsi = null; no(); }; document.head.append(s); });
    gsi.then(() => { const g = $('gbtn'); if (!g) return; const id = google.accounts.id; if (!armed) { armed = true; id.initialize({ client_id: GCID, callback: done, ux_mode: 'popup', auto_select: false, itp_support: true }); } g.querySelectorAll('.siW').forEach(x => x.remove()); const w = document.createElement('div'); w.className = 'siW'; g.append(w); id.renderButton(w, { theme: 'filled_black', size: 'large', text: 'continue_with', shape: 'pill', logo_alignment: 'left', width: 260 });
      /* the same swap as Black Sheep: Google's button draws twice while its frame loads, so it stays hidden over a look-alike until the frame is ready, then fades in on top */
      let shown = false; const show = () => { if (shown) return; shown = true; w.classList.add('on'); setTimeout(() => { const p = g.querySelector('.siH'); if (p) p.remove(); }, 220); }, f = w.querySelector('iframe'); if (f) f.addEventListener('load', () => setTimeout(show, 150), { once: true }); setTimeout(show, f ? 2500 : 0); })
      .catch(e => { if (e) console.log('gsi ' + e); if ($('acM')) $('acM').textContent = 'Google sign-in could not load. Check your connection or ad blocker.'; });
  }
  async function done(res) {
    if ($('acM')) $('acM').textContent = 'Signing in\u2026';
    try { const r = await fetch(API + '/api/auth/google', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ credential: res && res.credential }) }); if (!r.ok) throw 0; const d = await r.json(); set('tok', d.tok); set('acct', { n: d.n, e: d.e, pn: d.pn, pr: d.pr }); set('ver', 0); set('dirty', 1); note = ''; face(); await pull(); face(); }
    catch { if ($('acM')) $('acM').textContent = 'Sign-in did not work. Try again.'; }
  }
  function init(h) {
    H = h; $('acctB').onclick = () => { H.show($('acct')); face(); }; face(); if (on()) run(pull);
    document.addEventListener('visibilitychange', () => { if (!on()) return; if (document.hidden) { if (get('dirty')) push(true, true).catch(() => {}); } else if (H.free() && !clash) run(pull); });
    addEventListener('online', () => { if (on() && get('dirty')) push().catch(() => {}); });
  }
  /* START waits a moment for a run that is still on its way down */
  const ready = ms => busy ? Promise.race([busy, new Promise(r => setTimeout(r, ms))]) : null;
  return { init, touch, ready, done, pull: () => run(pull), get on() { return on(); } };
})();
