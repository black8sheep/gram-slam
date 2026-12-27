// Gram Slam: static files are served straight from the assets. These reach this script:
//   /?r=CODE      the game's own page, with link preview tags for that result
//   /r/CODE.png   the result card for that code
//   /api/run        one death, finish or play (20 s of hands-on play in a real run, not the tutorial), added to that day's totals
//   /api/runs/DATE  that day's totals: { d: deaths, f: finishes, n: players (anyone who played 20 s by hand, died or finished), w: players who finished, one: [deaths, finishes] in One Shot, s: { stage: deaths }, refs: { tag: players } }
//   refs counts each player once a day, by the tag of the first link that ever brought them (?ref=bsky); no tag is direct, a shared result is share
// A code holds only the floors lit, the result and the percentage, so nothing is uploaded or stored.
// Full Code   f<windows lit on each floor>-<s stage | g growth>-<percent>     f863000000-s3-14
// One Shot    o<floors>-<stage reached | w ending>                            o9-4, o9-w5
// The card is cut into rows that tools/share.py draws and compresses ahead of time; here they are only strung together into one PNG.

const FULL = /^f([0-8]{7,8}[0-6])-([sg])([0-9])-(100|[1-9]?[0-9])$/, ONE = /^o([89])-(w[345]|[1-9])$/;
const packs = {};
async function pack(env, origin, n) {
  if (!packs[n]) packs[n] = (async () => {
    const r = await env.ASSETS.fetch(new URL(`/share/${n}.bin`, origin)); if (!r.ok) return null;
    const b = new Uint8Array(await r.arrayBuffer()), len = new DataView(b.buffer).getUint32(0);
    return { ix: JSON.parse(new TextDecoder().decode(b.subarray(4, 4 + len))), at: 4 + len, b };
  })().catch(() => null);
  const p = await packs[n]; if (!p) delete packs[n]; return p;
}
function parts(code) {
  let m = FULL.exec(code); if (m) return { n: m[1].length, keys: ['F', 'top', ...[...m[1]].map((k, i) => `${i}.${k}`), m[2] + m[3], 'p' + m[4]] };
  m = ONE.exec(code); return m ? { n: +m[1], keys: ['O', 'o' + m[2]] } : null;
}
const T = Array.from({ length: 256 }, (_, n) => { for (let k = 0; k < 8; k++) n = n & 1 ? 0xedb88320 ^ (n >>> 1) : n >>> 1; return n >>> 0; });
const crc = a => { let c = ~0; for (const v of a) c = T[(c ^ v) & 255] ^ (c >>> 8); return ~c >>> 0; };
const MOD = 65521, be = v => [v >>> 24, v >>> 16 & 255, v >>> 8 & 255, v & 255];
// the checksum of two pieces joined, from the checksum of each
const join = (x, y, len) => { const r = len % MOD, a1 = x & 65535, b1 = x >>> 16, a2 = y & 65535, b2 = y >>> 16; const a = (a1 + a2 + MOD - 1) % MOD, b = (r * a1 % MOD + b1 + b2 + MOD - r) % MOD; return (b * 65536 + a) >>> 0; };
const chunk = (type, data) => { const t = [...type].map(c => c.charCodeAt(0)); return new Uint8Array([...be(data.length), ...t, ...data, ...be(crc([...t, ...data]))]); };
export async function card(env, origin, code) {
  const q = parts(code), p = q && await pack(env, origin, q.n); if (!p) return null;
  const rows = q.keys.map(k => p.ix.k[k]); if (rows.some(r => !r)) return null;
  const cut = r => p.b.subarray(p.at + r[0], p.at + r[0] + r[1]); let sum = 1; const out = [cut(rows[0]), chunk('IDAT', [0x78, 0xda])];
  for (const r of rows.slice(1)) { out.push(cut(r)); sum = join(sum, r[2], r[3]); }
  out.push(chunk('IDAT', [3, 0, ...be(sum)]), chunk('IEND', [])); return { png: out, title: q.keys.length > 2 ? `Full Code, ${q.keys.at(-1).slice(1)}% cleared` : p.ix.one[q.keys[1]] };
}
const set = v => ({ element(e) { e.setAttribute('content', v); } });

// One Durable Object per day (New York time). It keeps totals for good, and for a few days the random number of each browser it has seen,
// so a player counts once in n and nobody can add more than a day's worth of runs.
const CORS = { 'content-type': 'application/json', 'cache-control': 'no-store' }, J = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: CORS });
const today = () => new Intl.DateTimeFormat('en-CA', { timeZone: 'America/New_York', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
const NONE = () => ({ d: 0, f: 0, n: 0, w: 0, one: [0, 0], s: {}, refs: {} }), CAP = { death: 150, finish: 12, play: 1 };
export class Runs {
  constructor(ctx) { this.ctx = ctx; }
  async fetch(req) {
    const st = this.ctx.storage; if (req.method !== 'POST') return J((await st.get('t')) || NONE());
    const b = await req.json(), key = 'p:' + b.id, p = { death: 0, finish: 0, play: 0, ...((await st.get(key)) || {}) }, t = (await st.get('t')) || NONE();
    if (p[b.k] >= CAP[b.k]) return J({ ok: 0 });
    if (!p.death && !p.finish && !p.play) { if (!t.n) await st.setAlarm(Date.now() + 4 * 864e5); t.n++; const r = b.r || 'direct', refs = t.refs || (t.refs = {}); if (refs[r] !== undefined || Object.keys(refs).length < 50) refs[r] = (refs[r] || 0) + 1; } if (b.k === 'finish' && !p.finish) t.w = (t.w || 0) + 1; p[b.k]++;
    if (b.k === 'play') {} else if (b.k === 'death') { t.d++; t.s[b.s] = (t.s[b.s] || 0) + 1; if (b.o) t.one[0]++; } else { t.f++; if (b.o) t.one[1]++; }
    await st.put({ t, [key]: p }); return J({ ok: 1 });
  }
  async alarm() { const l = await this.ctx.storage.list({ prefix: 'p:', limit: 1000 }); for (let k = [...l.keys()]; k.length; k = k.slice(128)) await this.ctx.storage.delete(k.slice(0, 128)); if (l.size === 1000) await this.ctx.storage.setAlarm(Date.now() + 1000); }
}
async function runs(req, env, url) {
  const g = /^\/api\/runs\/(\d{4}-\d\d-\d\d)$/.exec(url.pathname), day = d => env.RUNS.get(env.RUNS.idFromName(d));
  if (g) return req.method === 'GET' && g[1] >= '2026-12-26' && g[1] <= today() ? day(g[1]).fetch('https://runs/') : J({ error: 'no such day' }, 404);
  if (req.method !== 'POST' || (req.headers.get('origin') || '') !== url.origin) return J({ error: 'no' }, 403);
  let b; try { b = JSON.parse((await req.text()).slice(0, 300)); } catch { return J({ error: 'bad body' }, 400); }
  if (!b || !/^[0-9a-f]{12}$/.test(b.id) || !['death', 'finish', 'play'].includes(b.k) || !(Number.isInteger(b.s) && b.s >= 1 && b.s <= 8)) return J({ error: 'bad run' }, 400);
  return day(today()).fetch('https://runs/', { method: 'POST', body: JSON.stringify({ id: b.id, k: b.k, s: b.s, o: b.o ? 1 : 0, r: String(b.r || '').toLowerCase().replace(/[^a-z0-9-]/g, '').slice(0, 20) || 'direct' }) });
}

export default {
  async fetch(req, env) {
    { const u = new URL(req.url); if (u.pathname === '/api/run' || u.pathname.startsWith('/api/runs/')) return runs(req, env, u); }
    const url = new URL(req.url), m = /^\/r\/([a-z0-9-]{4,24})\.png$/.exec(url.pathname);
    if (m) { const c = await card(env, url.origin, m[1]); return c ? new Response(new Blob(c.png), { headers: { 'Content-Type': 'image/png', 'Cache-Control': 'public, max-age=604800' } }) : new Response('Not found', { status: 404 }); }
    const page = await env.ASSETS.fetch(req), code = url.searchParams.get('r') || ''; if (!code || page.status !== 200 || !/html/.test(page.headers.get('Content-Type') || '')) return page;
    const c = await card(env, url.origin, code).catch(() => null); if (!c) return page;
    const R = new HTMLRewriter(), here = `${url.origin}/?r=${code}`, t = `Gram Slam: ${c.title}`, put = (p, v) => R.on(`meta[property="og:${p}"]`, set(v));
    put('title', t); put('url', here); put('image', `${url.origin}/r/${code}.png`); put('image:width', '1080'); put('image:height', '1350');
    R.on('link[rel="canonical"]', { element(e) { e.setAttribute('href', here); } }).on('head', { element(e) { e.append(`<meta property="og:image:type" content="image/png"><meta property="og:image:alt" content="${t}"><meta name="robots" content="noindex">`, { html: true }); } });
    const r = R.transform(page), h = new Headers(r.headers); h.delete('ETag'); h.delete('Content-Length'); return new Response(r.body, { status: 200, headers: h });
  }
};
