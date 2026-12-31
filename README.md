# Gram Slam

A first-person action game about matching the right antibiotic to each microbe, by blacksheep. A static site plus one small Cloudflare Worker (`worker/index.js`) for shared-result previews and the daily run count.

- `index.html` and the `.js` files are the whole game. `med.js` holds the medicine, `sim.js` the rules, `art.js` and `city.js` the scenery, `card.js` the result card, `view.js` the camera, input and menus. `three.min.js` is Three.js r128 (MIT).
- `minicut.js` holds the mini boss scenes (each alveolar sac seals while its guardian is up; intro and defeat scenes; the four RIPE keys). It extends `sim.js` from outside and is joined to `view.js` by `tools/minicut_hooks.py`, which `build.py` runs on every build, so a fresh game folder keeps the scenes.
- Never edit `index.html` by hand. The page's HTML and CSS come from `tools/page.py`; `tools/build.py` copies a game folder in and adds the public head.
- Pushing to `main` deploys the Cloudflare Worker `gram-slam`.
- Live at https://gramslam.org. Build with `python3 tools/build.py GAME_FOLDER https://gramslam.org`.

Fonts: Pixelify Sans and Atkinson Hyperlegible, SIL Open Font License 1.1 (`fonts/`).
