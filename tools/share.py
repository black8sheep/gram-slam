"""Draws the result card in every state with the game's own card.js, cuts it into rows and packs them for worker/index.js.
   python3 tools/share.py GAME_FOLDER OUT.bin [CHECK_FOLDER]     run it again whenever card.js, the stage names or the endings change"""
import re, sys, json, zlib, base64, struct, pathlib, io
from PIL import Image
from playwright.sync_api import sync_playwright
game, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); fonts = pathlib.Path(__file__).resolve().parent.parent / 'fonts'
if not fonts.exists(): fonts = pathlib.Path('/home/claude/gram-slam/fonts')
v = (game / 'view.js').read_text(); arr = lambda name: re.search(rf'const {name} = (\[.*?\]);\n', v, re.S).group(1)
b64 = lambda f: base64.b64encode((fonts / f'{f}.woff2').read_bytes()).decode()
css = ''.join(f'@font-face{{font-family:"{a}";font-weight:{w};src:url(data:font/woff2;base64,{b64(f)})}}' for a, w, f in [('Pixelify Sans', 600, 'pixelify-sans-600'), ('Atkinson Hyperlegible', 700, 'atkinson-700')])
P = sync_playwright().start(); B = P.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = B.new_page()
pg.set_content(f'<style>{css}</style><b style="font-family:Pixelify Sans;font-weight:600">a</b><b style="font-family:Atkinson Hyperlegible;font-weight:700">a</b>')
pg.add_script_tag(content=(game / 'card.js').read_text()); pg.evaluate('document.fonts.ready.then(()=>1)')
S, PL, D, G = [pg.evaluate(arr(k)) for k in ('STAGES', 'PLACE', 'DISPO', 'GROWTH')] if 'const STAGES' in v else [None] * 4
n = len(PL); LAST = n - 1
def shot(o): return Image.open(io.BytesIO(base64.b64decode(pg.evaluate("o=>Card.draw(o).toDataURL('image/png').split(',')[1]", o)))).convert('RGB')
full = lambda k, name='Stage 1: Mouth', sub='Full Code, 50% cleared': dict(f=[(x / (6 if i == LAST else 8)) for i, x in enumerate(k)], full=True, name=name, sub=sub)
by, fh = 250, pg.evaluate('Card.FH'); cuts = [0] + [round(by + i * fh) - 20 for i in range(n)] + [1040, 1205, 1350]
row = lambda im, i: im.crop((0, cuts[i], 1080, cuts[i + 1]))
pal = lambda ims: (lambda W: [W.paste(m, (j % 4 * 540, j // 4 * 675)) for j, m in enumerate(m.resize((540, 675)) for m in ims)] and W.quantize(200, method=Image.MEDIANCUT))(Image.new('RGB', (2160, 675 * ((len(ims) + 3) // 4))))
def exact(ims, flat):
    """200 colours chosen from the pictures plus the card's own flat colours, so large areas stay exact"""
    q = pal(ims); base = q.getpalette()[:600]; top = [c for _, c in sorted(((k, c) for m in flat for k, c in m.getcolors(1 << 24)), reverse=True)]; seen = []
    for c in top:
        if c not in seen: seen.append(c)
        if len(seen) == 56: break
    p = [x for c in seen for x in c] + base; p += [0] * (768 - len(p)); r = Image.new('P', (1, 1)); r.putpalette(p); return r, bytes(p)
chunk = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
ix, blob = {}, bytearray()
def add(k, data, *more): ix[k] = [len(blob), len(data), *more]; blob.extend(data)
def head(k, p): add(k, b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', 1080, 1350, 8, 3, 0, 0, 0)) + chunk(b'PLTE', p))
def strip(k, im, ref):
    a = im.quantize(palette=ref, dither=Image.Dither.NONE).tobytes(); w = im.width; raw = b''.join(b'\0' + a[y * w:(y + 1) * w] for y in range(im.height))
    z = zlib.compressobj(9, zlib.DEFLATED, -15, 9); add(k, chunk(b'IDAT', z.compress(raw) + z.flush(zlib.Z_FULL_FLUSH)), zlib.adler32(raw), len(raw))
# Full Code: every floor at every level, then every name, then every percentage
lv = [shot(full([min(k, 6 if i == LAST else 8) for i in range(n)])) for k in range(9)]; ref, p = exact(lv, [lv[0], lv[8]]); head('F', p); strip('top', row(lv[0], 0), ref)
for i in range(n):
    for k in range(7 if i == LAST else 9): strip(f'{i}.{k}', row(lv[k], i + 1), ref)
for i, t in enumerate(PL): strip(f's{i + 1}', row(shot(full([0] * n, f'Stage {i + 1}: {t}')), n + 1), ref)
for i, g in enumerate(G): strip(f'g{i}', row(shot(full([0] * n, g[1])), n + 1), ref)
for k in range(101): strip(f'p{k}', row(shot(full([0] * n, sub=f'Full Code, {k}% cleared')), n + 2), ref)
# One Shot: a whole card for each of its endings
one, pics = {}, {}
def rung(at): return 0 if at <= 3 else 1 if at <= 6 else 2
for at in range(1, n + 1): one[f'o{at}'] = f'One Shot, stage {at} of {n}'; pics[f'o{at}'] = dict(f=[1 if i < at - 1 else .5 if i == at - 1 else 0 for i in range(n)], at=at, win=False, name=D[rung(at)][0], sub=one[f'o{at}'])
for r in (3, 4, 5): one[f'ow{r}'] = 'One Shot, lung cleared'; pics[f'ow{r}'] = dict(f=[1] * n, at=n, win=True, name=D[r][0], sub='One Shot, lung cleared')
ims = {k: shot(o) for k, o in pics.items()}; ref1, p = exact([ims[k] for k in list(ims)[::2]], [ims['o1'], ims['ow5'], ims[f'o{n}']]); head('O', p)
for k, im in ims.items(): strip(k, im, ref1)
j = json.dumps(dict(k=ix, one=one), separators=(',', ':')).encode(); out.write_bytes(struct.pack('>I', len(j)) + j + blob); print(n, 'floors', len(out.read_bytes()) // 1024, 'KB', 'cuts', cuts)
if len(sys.argv) > 3:   # the same cards drawn in one go, to compare with what the site strings together
    c = pathlib.Path(sys.argv[3]); c.mkdir(exist_ok=True); L = [8, 8, 7, 5, 3, 1, 0, 0, 0][:n - 1] + [0]; W = [8, 7, 8, 6, 8, 5, 8, 7, 8][:n - 1] + [6]; s = lambda k: ''.join(map(str, k))
    shot(full(L, f'Stage 6: {PL[5]}', 'Full Code, 47% cleared')).save(c / f'f{s(L)}-s6-47.png'); shot(full(W, G[1][1], 'Full Code, 91% cleared')).save(c / f'f{s(W)}-g1-91.png'); ims['o4'].save(c / f'o{n}-4.png'); ims['ow5'].save(c / f'o{n}-w5.png')
B.close(); P.stop()
