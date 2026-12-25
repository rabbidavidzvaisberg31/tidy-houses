# Tidy Houses

A 3D organizing game to try in the browser on iPhone and iPad. Four houses, three ways to play each, and a short survey after every one. Made with Godot 4.5.

- The files at the top level are the finished website. GitHub Pages serves them as they are.
- Answers stay on the player's own device. "Copy results to send" turns them into text to share.
- `source/` holds everything the site is built from. After `./build.sh`, copy `source/dist/` over the top-level files.
  - `./build.sh` needs `GODOT` (the Godot 4.5 program) and `ENGINE` (a folder with a web export's `godot.js` and `godot.wasm`). The top-level `engine.js` and `engine.wasm` are a slimmed build of that engine and can be renamed and reused.
  - `./build.sh art` also rebuilds the 3D models, and needs Python with numpy and embreex. Make an empty `source/godot/raw/` folder first.

## My House (`room/`)

A sandbox with more than 700 things to put in it, no goals and no score. Houses, chosen from the map button:

- **Modern beach house**: eight rooms, a hallway, a back deck over the water and a front patio.
- **Victorian house**: two stories and a cellar joined by stairs, a turret, a porch and a garden. Zoom out to see it from the street with its roof on, and paint the siding, shingles, roof, brick and trim.
- **Craftsman bungalow**: a deep front porch, a garage, a back deck and a finished basement with a workshop.
- **Mediterranean villa**: a walled courtyard with a fountain, an arched loggia, a roof terrace, two stories and a wine cellar.

The houses stand on **the street**, a cul-de-sac with a showroom at the end. Tap a house to go in, or walk up to its front door. Each house shows the outside colors you gave it. To get there from any house, tap the map button, then Go to the street.

On a walk, furniture is solid: you go around tables and beds, step over rugs and small things, and pass under hanging lights.

Search or browse, drag things anywhere, stack them, hang them, fill bins and shelves, or dump a pile (things that belong in the room, or anything at all) and sort it (or not). Tap ? for how to play. The house is saved on the player's own device.

Any wall, floor or piece can be painted or given one of 99 finishes, or painted by hand with a brush, roller, spray can and eraser. Doorways take real doors, plain, paneled, louvered, glass or barn style, that open and close, and closet rods and racks hold clothes on hangers. Whole rooms can be recolored from a palette, rugs come in several sizes, and things can be sorted by room, style, period, color and type.

Mirrors show true reflections, the light can be set (time of day, brightness, warmth, each lamp), things turn on all three axes, and small things turn themselves to hang properly on hooks and pegs. When things sit on something, you choose which of them move with it, and sets such as a stack of plates can be separated. Any piece can be given any color. Things stay in the room you are in while you move them, and can be sent to another room with a button. A piece, or all the furniture in a room, can be locked in place so it can't be moved by accident, and an option makes things move only after they have been tapped. A room can be locked so nothing in it changes, or cleared on its own.

- `room/` is the finished page. Each item is downloaded the first time it is used.
- `source/room/` builds it: `get.py` and `gettex.py` download models and textures, `conv.py`, `mats.py` and `room.py` prepare them, `make.py`, `kit.py`, `kit2.py`, `kit3.py`, `kit4.py`, `kit5.py` and `kit6.py` model furniture, clothes, doors, lights, food, dishes, plants, pianos, electronics, bagels and outdoor things, `split.py` divides sets into their pieces, `meta.py` files each thing by room, style and period, `mats2.py`, `mats3.py` and `mats4.py` make the finishes, `house.py`, `vic.py`, `craft.py`, `villa.py` and `ext.py` build and light the houses, `street.py` builds the street from the outsides of the houses, `start_vic.py`, `start_craft.py` and `start_villa.py` furnish them, `settled.py` writes in where things come to rest, `settle.py` fixes resting heights in the starting house, and `build.sh` packs the Godot project.
- Scanned models, textures and sky photos are from [Poly Haven](https://polyhaven.com) (CC0).
