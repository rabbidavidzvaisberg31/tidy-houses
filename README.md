# Tidy Houses

A 3D organizing game to try in the browser on iPhone and iPad. Four houses, three ways to play each, and a short survey after every one. Made with Godot 4.5.

- The files at the top level are the finished website. GitHub Pages serves them as they are.
- Answers stay on the player's own device. "Copy results to send" turns them into text to share.
- `source/` holds everything the site is built from. After `./build.sh`, copy `source/dist/` over the top-level files.
  - `./build.sh` needs `GODOT` (the Godot 4.5 program) and `ENGINE` (a folder with a web export's `godot.js` and `godot.wasm`). The top-level `engine.js` and `engine.wasm` are a slimmed build of that engine and can be renamed and reused.
  - `./build.sh art` also rebuilds the 3D models, and needs Python with numpy and embreex. Make an empty `source/godot/raw/` folder first.

## My House (`room/`)

A sandbox: a furnished modern beach house with eight rooms, more than 600 things to put in it, no goals and no score. Search or browse, drag things anywhere, stack them, hang them, fill bins and shelves, or dump a pile (things that belong in the room, or anything at all) and sort it (or not). Tap ? for how to play. The house is saved on the player's own device.

Any wall, floor or piece can be painted or given one of 87 finishes. Whole rooms can be recolored from a palette, rugs come in several sizes, and things can be sorted by room, style, period, color and type.

Mirrors show true reflections, the light can be set (time of day, brightness, warmth, each lamp), things turn on all three axes, and small things turn themselves to hang properly on hooks and pegs. When things sit on something, you choose which of them move with it, and sets such as a stack of plates can be separated. Any piece can be given any color. A room can be locked so nothing in it changes, or cleared on its own.

- `room/` is the finished page. Each item is downloaded the first time it is used.
- `source/room/` builds it: `get.py` and `gettex.py` download models and textures, `conv.py`, `mats.py` and `room.py` prepare them, `make.py`, `kit.py`, `kit2.py`, `kit3.py` and `kit4.py` model furniture, lights, food, dishes, plants, pianos, electronics and bagels, `split.py` divides sets into their pieces, `meta.py` files each thing by room, style and period, `mats2.py` makes the finishes, and `build.sh` packs the Godot project.
- Scanned models, textures and sky photos are from [Poly Haven](https://polyhaven.com) (CC0).
