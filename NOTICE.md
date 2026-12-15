# DSH Desktop Pets — modification notice

DSH Desktop Pets is a modified version of **Clawd on Desk** by rullerzhou-afk
(https://github.com/rullerzhou-afk/clawd-on-desk), forked from its `main` branch
at commit 211aebb and changed from 2026-12-14 on. Like the original, the program
code is licensed under **AGPL-3.0-only** (see `LICENSE`).

Main changes:

- Renamed to DSH Desktop Pets: product name and user-facing text, app icon,
  data folder (`DSH-desktop-pets`, migrated from Clawd on Desk on first start).
- Three character themes (`themes/dsh-whale`, `themes/dsh-claude`, `themes/dsh-gpt`)
  and a character switcher in the pet's right-click menu.
- Type-along: the pet types while you type (`src/user-typing.js`; reads only
  the time of the last input, never which keys).
- Reaction learning: Thompson-sampling choice of idle animations and click
  reactions from how you respond (`src/reaction-learner.js`).
- Gravity changes: a slow drag no longer drops the pet, only a fast fling.
- Click sounds, size presets in the right-click menu.

## Art in DSH Desktop Pets

The character art is **not** covered by the AGPL. Each theme folder has a
`LICENSE-assets.md` with the creators and the license:

| Character | Creators | License |
|---|---|---|
| 鲸鱼娘 (`themes/dsh-whale`, app icon) | 「溟月」 by 上善无形; maid whale design by ZipZipPipe; chibi sheet via TreapGoGo/deepseek-whale-girl | CC BY-NC-SA 4.0 |
| Claude 娘 (`themes/dsh-claude`) | CrossPet (lokicorvus/crosspet) art; animation by hunmer/aboutme-pets | CC BY-NC-SA 4.0 |
| GPT 龙娘 (`themes/dsh-gpt`) | 「御姐白龙」 by ZipZipPipe; CrossPet art; animation by hunmer/aboutme-pets | CC BY-NC-SA 4.0 |

Non-commercial use only. "Claude", "GPT" and "DeepSeek" are trademarks of their
companies; this project is not affiliated with Anthropic, OpenAI or DeepSeek.
Creators who object to how their work is used here can open an issue to have it
changed or removed.

The click sounds `assets/sounds/dsh-poke-*.wav` are synthesized by
`custom/dsh-sounds/make-sounds.py` and dedicated to the public domain (CC0-1.0).

The original Clawd artwork in `assets/` keeps its own terms (`assets/LICENSE`).

---

# Notices

This project includes third-party materials.

## Fluent Emoji palette and paintbrush

The palette and paintbrush embedded in `assets/svg/clawd-designing.svg` are
derived from Microsoft Fluent Emoji Color artwork:

- https://github.com/microsoft/fluentui-emoji/blob/main/assets/Artist%20palette/Color/artist_palette_color.svg
- https://github.com/microsoft/fluentui-emoji/blob/main/assets/Paintbrush/Color/paintbrush_color.svg

MIT License

Copyright (c) Microsoft Corporation.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Remote SSH stdio bridge

`hooks/remote-ssh-stdio-bridge.js` bundles the 16 npm packages listed below.
The bridge file header includes this notice so remote deployments carry it with the bridge.

### MIT

- `core-util-is@1.0.3` — Copyright Node.js contributors. All rights reserved.
- `duplexify@3.7.1` — Copyright (c) 2014 Mathias Buus
- `end-of-stream@1.4.5` — Copyright (c) 2014 Mathias Buus
- `isarray@1.0.0` — Copyright (c) 2013 Julian Gruber &lt;julian@juliangruber.com&gt;
- `process-nextick-args@2.0.1` — Copyright (c) 2015 Calvin Metcalf
- `safe-buffer@5.1.2` — Copyright (c) Feross Aboukhadijeh
- `stream-shift@1.0.3` — Copyright (c) 2016 Mathias Buus
- `util-deprecate@1.0.2` — Copyright (c) 2014 Nathan Rajlich &lt;nathan@tootallnate.net&gt;
- `xtend@4.0.2` — Copyright (c) 2012-2014 Raynos.
- `varint@4.0.1` — the published npm package identifies Chris Dickinson as the author and declares MIT. The package contains no copyright line or full license text. [Upstream repository](https://github.com/chrisdickinson/varint)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to
deal in the Software without restriction, including without limitation the
rights to use, copy, modify, merge, publish, distribute, sublicense, and/or
sell copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS
IN THE SOFTWARE.

The following notice is identical in the `readable-stream@2.3.8` and `string_decoder@1.1.1` LICENSE files.

```text
Node.js is licensed for use as follows:

"""
Copyright Node.js contributors. All rights reserved.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to
deal in the Software without restriction, including without limitation the
rights to use, copy, modify, merge, publish, distribute, sublicense, and/or
sell copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS
IN THE SOFTWARE.
"""

This license applies to parts of Node.js originating from the
https://github.com/joyent/node repository:

"""
Copyright Joyent, Inc. and other Node contributors. All rights reserved.
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to
deal in the Software without restriction, including without limitation the
rights to use, copy, modify, merge, publish, distribute, sublicense, and/or
sell copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS
IN THE SOFTWARE.
"""
```

### ISC

- `inherits@2.0.4` — Copyright (c) Isaac Z. Schlueter
- `once@1.4.0` — Copyright (c) Isaac Z. Schlueter and Contributors
- `wrappy@1.0.2` — Copyright (c) Isaac Z. Schlueter and Contributors

Permission to use, copy, modify, and/or distribute this software for any
purpose with or without fee is hereby granted, provided that the above
copyright notice and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH
REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND
FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT,
INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM
LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR
OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR
PERFORMANCE OF THIS SOFTWARE.

### BSD-2-Clause

- `multiplex@6.7.0` — the published npm package identifies Max Ogden as the author and declares “BSD 2-Clause”. It lists Max Ogden and Ayman Mackouly as contributors. The package contains no copyright line or full license text. [Upstream repository](https://github.com/maxogden/multiplex)

Standard terms for the declared BSD-2-Clause license

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
  and/or other materials provided with the distribution.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

## Freesound Notification Sounds

The default completion sound at `assets/sounds/complete.mp3` uses
"DELETRAZ_Ludivine_2019_2020_notification.wav" by iut_Paris8:

- Source: https://freesound.org/people/iut_Paris8/sounds/510287/
- License: Creative Commons CC0 1.0 Universal
- License URL: https://creativecommons.org/publicdomain/zero/1.0/

The repository also preserves three CC0 completion-sound candidates from
AlfredHitch, TheArbuzikYT, and Fupicat. Their source links, hashes, and metadata
are recorded in `assets/source/SOUND-CANDIDATES.md` and the corresponding
`assets/source/freesound-*` directories.

## Lobe Icons

Selected Agent icon source assets come from
`@lobehub/icons-static-png@1.95.0` (`light/` variant), with editable SVG
companions obtained from the official Lobe Icons website at
`https://lobehub.com/icons`. Generated runtime PNGs derived from these sources
are stored under `assets/icons/agents/`.

The included package assets are:

- `antigravity-color.png`
- `claude-color.png`
- `codebuddy-color.png`
- `openai.png`
- `githubcopilot.png`
- `cursor.png`
- `geminicli-color.png`
- `hermesagent.png`
- `kimi-color.png` (archived source candidate)
- `kiro-color.png`
- `minimax-color.png`
- `xiaomimimo.png`
- `openclaw-color.png`
- `opencode.png`
- `pi.png`
- `qoder-color.png`
- `qwen-color.png`

Lobe Icons is licensed under the MIT License:

MIT License

Copyright (c) 2023 LobeHub

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## qrcode-generator

The pairing QR code in Settings is generated with `qrcode-generator@2.0.4` by
Kazuhiko Arase, bundled in the app:

- https://github.com/kazuhikoarase/qrcode-generator
- License: MIT (declared in the package's `package.json`; the source header of
  `dist/qrcode.js` reads "Licensed under the MIT license")

The word "QR Code" is a registered trademark of DENSO WAVE INCORPORATED.

MIT License

Copyright (c) 2009 Kazuhiko Arase

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## VS Code chat pet

The throw in `src/gravity.js` (the release-velocity rules, `advanceThrow` and
the wall pose) is adapted from the chat pet of Visual Studio Code:

- https://github.com/microsoft/vscode/blob/968fb17/src/vs/workbench/contrib/chat/browser/widget/chatPetWidget.ts
- License: MIT, Copyright (c) 2015 - present Microsoft Corporation; the full
  text is reproduced at the end of `src/gravity.js`
