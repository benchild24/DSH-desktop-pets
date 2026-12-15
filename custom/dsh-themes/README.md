# DSH character themes

Built-in themes in `themes/`: `dsh-whale` (default), `dsh-claude`, `dsh-gpt`.
Switch from the pet's right-click menu → 切换形象.

Claude and GPT sprites come from https://github.com/hunmer/aboutme-pets
(`pets/claude`, `pets/gpt`; non-commercial, attribution required).

Rebuild:
1. Download the spritesheets listed in `map.json` (`pets/<pet>/spritesheet/<id>.webp`)
   to `<dl>/<pet>/<slug>.webp`.
2. `python convert.py <dl>/claude <out>/claude` and the same for `gpt`
   (crops each 640x360 frame to 480x360, writes animated WebP; also makes `dizzy.webp`).
3. `node build-themes.js <out>`
