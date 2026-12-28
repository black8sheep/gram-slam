"""Run before every push: fails if a built file has lost something that is already live.
   python3 tools/check_build.py [FOLDER]   (FOLDER defaults to the repo)
   Each line is a feature Gene approved and a few exact strings that only exist while it is there.
   When a feature is added or changed on purpose, update its line here in the same commit."""
import sys, pathlib
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent)
NEED = {
    'page head (share card, icons, local fonts)': [('index.html', '<meta property="og:title" content="Gram Slam">'), ('index.html', 'manifest.webmanifest'), ('index.html', 'fonts/pixelify-sans-600.woff2')],
    'local three.js': [('index.html', '<script src="three.min.js"></script>'), ('three.min.js', 'THREE')],
    'mini boss scenes and doors': [('index.html', '<script src="minicut.js"></script>'), ('view.js', '/* minicut */'), ('minicut.js', 'MC.demo')],
    'RIPE key strip (key icon + letters, small, under Immunity, in play only, after the first key)': [('minicut.js', 'const RIPEG'), ('minicut.js', '#mcKeys .ico'), ('minicut.js', "show = got.length > 0 && k.mode === 'play'"), ('minicut.js', 'vit.appendChild(el)')],
    'four alveoli arenas, jumping microbes': [('sim.js', 'OLD_SAC'), ('sim.js', 'perchOf()'), ('sim.js', 'onTop(e)')],
    'Gram stain start page': [('view.js', 'slideCover')],
    'living body (heave, cilia)': [('sim.js', 'heave('), ('sim.js', 'spinReach'), ('art.js', 'spinReach')],
    'tongue papillae': [('art.js', 'papill')],
    'amber case and heal windows': [('index.html', 'id="chart"'), ('index.html', 'Heal now')],
    'amber shop, short rows': [('index.html', 'id="shop"'), ('view.js', 'const ROW = ')],
    'quick boots and Adrenaline': [('sim.js', 'nodash'), ('sim.js', "id: 'calm'")],
    'engagement count for daily players': [('view.js', 'engaged(dt)')],
    'tip screen': [('index.html', 'buymeacoffee.com/sleepblacksheep')],
    'death rewinds to the last save point, no saving in boss fights': [('sim.js', 'rewind() {'), ('sim.js', 'if (this.ckpt && !this.one) return this.rewind();'), ('sim.js', 'snap() { if (this.mini || this.boss) return false;'), ('view.js', "case 'noSave':"), ('view.js', 'putSave(sim.keep())')],
    'boss themes, silent TB scene': [('view.js', 'function bossMusic(th)'), ('view.js', "mute = !!(sim && sim.boss && sim.boss.st === 'show')")],
    'smooth mini boss cameras': [('minicut.js', 'c.cmV[i] += (W * W * (pos[i] - c.cmP[i])'), ('minicut.js', 'dt = Math.min(dt, 1 / 30); c.dt = dt;'), ('minicut.js', 'the guardian shrinks into the key as it appears'), ('minicut.js', 'one eased arc up and over to the floor'), ('view.js', 'get R() { return R; }'), ('tools/minicut_hooks.py', 'get R() { return R; }')],
    'antigen pay boost (PAY 1.75)': [('sim.js', 'PAY = 1.75'), ('sim.js', 'n * PAY *')],
    'stats typed in live, black after credits': [('view.js', 'function typeIn('), ('view.js', "classList.add('post')"), ('index.html', 'body.post::before')],
    'IV bag throw (hold a vial: hands open the bag, twist the cap, throw)': [('view.js', 'function poseThrow('), ('view.js', 'function drawBomb('), ('view.js', 'key(THROW, t, f)'), ('view.js', 'drawBomb(p, dt)'), ('view.js', 'function letGo('), ('sim.js', 'toss(dt, inp)'), ('sim.js', 'launch()')],
    'skip hint by device, menu fits sideways': [('index.html', 'body.show:not(.touch) #hud::after{content:"Double-click or press Space twice to skip"}'), ('index.html', '#menu .card.s>h2,#menu .card.s>[data-close]{grid-column:1/-1}')],
    'menu tiles to the other games': [('index.html', 'id="menuBS"'), ('index.html', 'id="menuCN"'), ('index.html', '?ref=gs')],
    'helmet off: monitor fades, fond tune': [('view.js', 'function fond('), ('view.js', 'at(Q.pop + .45, fond)')],
}
miss = []
for feat, checks in NEED.items():
    for f, s in checks:
        p = root / f
        if not p.exists() or s not in p.read_text(errors='ignore'): miss.append(f'{feat}: {f} lacks {s!r}')
# a second function with the same name silently replaces the first: the end-stats key() did that to the camera and IV bag keyframes (pink opening, no throw)
import re, shutil, subprocess
from collections import Counter
for f in ('view.js', 'minicut.js', 'sim.js', 'art.js', 'city.js', 'card.js', 'ward.js', 'med.js', 'account.js'):
    p = root / f
    if not p.exists(): continue
    t = p.read_text(errors='ignore')
    for n, c in Counter(re.findall(r'\bfunction\s+([A-Za-z_$][\w$]*)\s*\(', t)).items():
        if c > 1: miss.append(f'{f}: function {n}() is declared {c} times; the last one replaces the others')
    if shutil.which('node'):
        r = subprocess.run(['node', '--check', str(p)], capture_output=True, text=True)
        if r.returncode: miss.append(f'{f}: does not parse: ' + (r.stderr.strip().splitlines() or ['?'])[-1])
# the same id twice in the page: getElementById finds the first, which is how the RIPE strip landed on the home page
h = (root / 'index.html').read_text(errors='ignore') if (root / 'index.html').exists() else ''
for n, c in Counter(re.findall(r'\bid="([^"]+)"', h)).items():
    if c > 1 and n != 'tl': miss.append(f'index.html: id="{n}" is used {c} times')  # #tl is both the start page's and the HUD's top-left row (CSS only); no script may look it up by id
for f in ('view.js', 'minicut.js'):
    if (root / f).exists() and re.search(r"getElementById\('tl'\)|\$\('tl'\)", (root / f).read_text(errors='ignore')): miss.append(f'{f}: looks up #tl by id, which finds the start page row, not the HUD')
if 'MC_TEST' in h: miss.append('index.html: turns on the MC_TEST preview buttons')
if miss: print('MISSING, do not push:\n  ' + '\n  '.join(miss)); sys.exit(1)
print(f'check_build: all {sum(map(len, NEED.values()))} checks pass')
