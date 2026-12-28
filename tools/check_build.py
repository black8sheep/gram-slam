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
    'Intraosseous gun and marrow cave (secret shortcut)': [('sim.js', "id: 'io'"), ('sim.js', 'const MARROW'), ('sim.js', 'marrowTick()'), ('art.js', 'if (i === 5)'), ('view.js', 'function plugView()'), ('view.js', 'gun5:')],
    'tip screen': [('index.html', 'buymeacoffee.com/sleepblacksheep')],
    'death rewinds to the last save point, no saving in boss fights': [('sim.js', 'rewind() {'), ('sim.js', 'if (this.ckpt && !this.one) return this.rewind();'), ('sim.js', 'snap() { if (this.fighting()) return false;'), ('view.js', "case 'noSave':"), ('view.js', 'putSave(sim.keep())')],
    'boss themes, silent TB scene': [('view.js', 'function bossMusic(th)'), ('view.js', "mute = !!(sim && sim.boss && sim.boss.st === 'show')")],
    'smooth mini boss cameras': [('minicut.js', 'c.cmV[i] += (W * W * (pos[i] - c.cmP[i])'), ('minicut.js', 'dt = Math.min(dt, 1 / 30); c.dt = dt;'), ('minicut.js', 'the guardian shrinks into the key as it appears'), ('minicut.js', 'one eased arc up and over to the floor'), ('view.js', 'get R() { return R; }'), ('tools/minicut_hooks.py', 'get R() { return R; }')],
    'antigen pay boost (PAY 1.75)': [('sim.js', 'PAY = 1.75'), ('sim.js', 'n * PAY *')],
    'stats typed in live, black after credits': [('view.js', 'function typeIn('), ('view.js', "classList.add('post')"), ('index.html', 'body.post::before')],
    'helmet off: monitor fades, fond tune': [('view.js', 'function fond('), ('view.js', 'at(Q.pop + .45, fond)')],
    'marrow guardian follows the boss rules, with its own theme': [('sim.js', 'marrowRise() { this.marrow = 1;'), ('sim.js', 'this.marrow === 1 || this.marrow === .5'), ('view.js', "sim.marrow === 1 ? 'marrowB'")],
}
miss = []
for feat, checks in NEED.items():
    for f, s in checks:
        p = root / f
        if not p.exists() or s not in p.read_text(errors='ignore'): miss.append(f'{feat}: {f} lacks {s!r}')
if miss: print('MISSING, do not push:\n  ' + '\n  '.join(miss)); sys.exit(1)
print(f'check_build: all {sum(map(len, NEED.values()))} checks pass')
