"""Copies the game into this folder and gives the page its public head.
   python3 tools/build.py GAME_FOLDER [https://domain]   (the domain is added once it is bought)"""
import re, shutil, sys, pathlib
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(__file__).resolve().parent.parent
site = sys.argv[2].rstrip('/') if len(sys.argv) > 2 else ''
for f in ('med', 'sim', 'art', 'city', 'card', 'ward', 'account', 'view'): shutil.copy(src / f'{f}.js', out / f'{f}.js')
if (src / 'minicut.js').exists(): shutil.copy(src / 'minicut.js', out / 'minicut.js')   # the mini boss scenes; otherwise the copy already here is kept
h = (src / 'index.html').read_text()
h = re.sub(r'<meta name="claude:search"[^>]*>\n?', '', h)
face = lambda fam, w, f: f'@font-face{{font-family:"{fam}";font-weight:{w};font-display:swap;src:url(fonts/{f}.woff2) format("woff2")}}'
fonts = '\n'.join([face('Pixelify Sans', w, f'pixelify-sans-{w}') for w in (400, 500, 600)] + [face('Atkinson Hyperlegible', w, f'atkinson-{w}') for w in (400, 700)])
D = 'A first-person game about antibiotics. Work your way down the airway and match the right drug to each microbe.'
head = f'''<meta name="description" content="{D}">
<meta property="og:type" content="website">
<meta property="og:title" content="Gram Slam">
<meta property="og:description" content="{D}">
''' + (f'<meta property="og:url" content="{site}/">\n<meta property="og:image" content="{site}/icons/share-card.jpg?v=4">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<link rel="canonical" href="{site}/">\n' if site else '') + f'''<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0d1526">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Gram Slam">
<link rel="icon" href="icons/favicon.svg?v=4" type="image/svg+xml">
<link rel="icon" href="icons/icon-192.png?v=4" sizes="192x192">
<link rel="apple-touch-icon" href="icons/icon-180.png?v=4">
<link rel="manifest" href="manifest.webmanifest">
<link rel="preload" href="fonts/pixelify-sans-600.woff2" as="font" type="font/woff2" crossorigin>
<style>{fonts}</style>'''
h, n = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis[^>]*>', lambda m: head, h); assert n == 1
h, n = re.subn(r'https://cdnjs[^"]*three\.min\.js', 'three.min.js', h); assert n == 1
SIGNIN = True   # turn on once Google allows this address (Authorized JavaScript origins)
if not SIGNIN:
    h, n = re.subn(r'<button class="frame k" id="acctB">', '<button class="frame k" id="acctB" hidden style="display:none">', h); assert n == 1
    h, n = re.subn(r' unless you sign in\.</p><p><b>If you sign in with Google</b>.*?</p>', '.</p>', h, flags=re.S); assert n == 1
    h, n = re.subn(r'</style>(?!.*</style>)', '.two #play{flex:0 1 62%}</style>', h, flags=re.S); assert n == 1
    h, n = re.subn(r', but not an account\. The game', '. The game', h); assert n == 1
(out / 'index.html').write_text(h)
# join the mini boss scenes to whatever view.js and page just came in (does nothing if they are already joined)
import subprocess; subprocess.run([sys.executable, str(out / 'tools' / 'minicut_hooks.py'), str(out)], check=True)
# the same terms as a page of their own, at /privacy and /terms, which Google asks for
t = re.search(r'<section[^>]*id="terms"[^>]*><div class="card[^"]*">(.*?)</div></section>', h, re.S).group(1); t = re.sub(r'<button.*?</button>', '', t, flags=re.S)
page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Terms and privacy | Gram Slam</title><meta name="theme-color" content="#0d1526"><link rel="icon" href="icons/favicon.svg?v=4" type="image/svg+xml">
<style>{fonts}
body{{margin:0;background:#0d1526;color:#d6deeb;font:17px/1.55 "Atkinson Hyperlegible",system-ui,sans-serif}}main{{max-width:680px;margin:0 auto;padding:32px 20px 60px}}h1,h2,h3{{font-family:"Pixelify Sans",system-ui,sans-serif;font-weight:600;color:#f0c674;line-height:1.2}}a{{color:#f0c674}}b{{color:#fff}}</style></head>
<body><main><p><a href="/">Play Gram Slam</a></p>{t}</main></body></html>
'''
for f in ('privacy', 'terms'): (out / f'{f}.html').write_text(page)
