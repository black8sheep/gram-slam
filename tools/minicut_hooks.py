"""Joins minicut.js (the mini boss scenes) to a copy of the game. Safe to run more than once.
   python3 tools/minicut_hooks.py FOLDER    patches FOLDER/view.js and FOLDER/index.html in place
   build.py runs it on every build, so a fresh view.js from the game folder keeps the scenes."""
import re, sys, pathlib

MARK = '/* minicut */'

def view(s):
    if MARK in s: return s
    def one(old, new, flags=0):
        nonlocal s
        n = len(re.findall(old, s, flags))
        assert n == 1, f'minicut_hooks: expected one match for {old[:70]!r}, found {n}'
        s = re.sub(old, lambda m: new(m) if callable(new) else new, s, count=1, flags=flags)
    # the first-person gun is not drawn while the camera is outside his head, and is lowered on the way
    one(r"if \(mode !== 'title' && mode !== 'intro'", "if (mode !== 'title' && mode !== 'intro' && !(window.MiniCut && MiniCut.tp)")
    one(r"R\.clearDepth\(\); const lo = ([^;]*);", lambda m: f"R.clearDepth(); const lo = (window.MiniCut && MiniCut.low || 0) + ({m.group(1)});")
    # a scene draws its own frames, from the very frame it starts on
    one(r"advance\(dt\); if \(mode === 'title'\) return;", "advance(dt); if (mode === 'title') return; if (mode === 'mcut' && window.MiniCut) { MiniCut.step(0); return; }")
    one(r"else if \(mode === 'intro'\) introStep\(dt\);", "else if (mode === 'mcut') { if (window.MiniCut && MiniCut.step(dt)) return; } else if (mode === 'intro') introStep(dt);")
    # seals, keys on the ground, every frame
    one(r"(dust\.count = 90; dust\.instanceMatrix\.needsUpdate = true;)", lambda m: m.group(1) + " if (window.MiniCut) MiniCut.tick(dt);")
    # the stage barriers stay as they are while a scene plays
    one(r"\(mode === 'play' \|\| mode === 'demo' \|\| mode === 'hold'\) && \(u\.exit", "(mode === 'play' || mode === 'demo' || mode === 'hold' || mode === 'mcut') && (u.exit")
    # the guardian appears / is beaten
    one(r"case 'mini': toast\(", "case 'mini': if (window.MiniCut && MiniCut.intro(e)) break; toast(")
    one(r"case 'miniDown': (\[392, 523, 659, 784\]\.forEach\(\(f, i\) => tone\(f, \.3, \.18, 'triangle', f, i \* \.1\)\); toast\(Med\.RIPE\[e\.l\]\.n \+ ' dropped\. Walk over to pick it up', 3\);)(.*?)\}, 3400\); store0\(\); break;",
        lambda m: "case 'miniDown': { const mcd = window.MiniCut && MiniCut.defeat(e); if (!mcd) { " + m.group(1) + " }" + m.group(2) + "}, mcd ? 12600 : 3400); store0(); break; }")
    # each RIPE letter drops as its own key
    one(r"if \(o\.k === 'ripe'\) return A\.ripeVial\(o\.l\);", "if (o.k === 'ripe') return window.MiniCut ? MiniCut.dropMesh(o.l) : A.ripeVial(o.l);")
    # what the scenes may use
    one(r"(\nwindow\.ZOI = \{[^\n]*\n)", lambda m: m.group(1) + MARK + " ZOI.mc = { burst, shock, tone, hiss, sync, enemyMesh, drawEnemy, foeMesh, drawFoe, orbMesh, world, paint, motes: typeof motes === 'function' ? motes : () => {}, toast, cam, scene, actor, look, hud, calm, get sim() { return sim; }, get mode() { return mode; }, setMode(m) { mode = m; }, get W() { return W; }, get H() { return H; }, get R() { return R; }, get tut() { return tut; }, get shake() { return shake; }, set shake(v) { shake = v; }, still() { btn.fire = btn.focus = 0; btn.bomb = null; coast = null; looks.clear(); st.id = null; st.mx = st.mz = 0; $('stick').hidden = true; for (const k in keys) keys[k] = 0; }, raise() { vmGun = -1; for (const k of kit) k.group.visible = false; } };\n")
    return s

def page(h):
    if 'minicut.js' in h: return h
    h, n = re.subn(r'(<script src="view\.js"></script>)', r'\1\n<script src="minicut.js"></script>', h); assert n == 1, 'minicut_hooks: no view.js script tag'
    return h

if __name__ == '__main__':
    d = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent)
    for name, fn in (('view.js', view), ('index.html', page)):
        p = d / name; s = p.read_text(); t = fn(s)
        if t != s: p.write_text(t); print('joined', name)
