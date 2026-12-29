extends Node3D
## How a house is put up. Every kind of house has its own recipe (below): how the ground is made ready, what holds the house up, how walls and roof are closed, which crane, scaffold and stocks stand about, and what is said meanwhile.
## A layer is [way of building, color, begins, ends, finish begins, finish ends, way of finishing]; "x" holds parts of one material that come at their own time, "k" parts that are lifted in whole.
const PAL = [Vector3(.30, .31, .33), Vector3(.50, .34, .19), Vector3(.17, .10, .055), Vector3(.115, .075, .046), Vector3(.42, .41, .39), Vector3(.36, .13, .08), Vector3(.55, .47, .34), Vector3(.50, .37, .15), Vector3(.05, .05, .055), Vector3(.42, .15, .07), Vector3(.13, .15, .17), Vector3(.62, .40, .03), Vector3(.45, .62, .70), Vector3(.60, .58, .54), Vector3(.10, .17, .05), Vector3(.26, .25, .235)]
const HUE = {"steel": 0, "pine": 1, "dark": 2, "earth": 3, "conc": 4, "brick": 5, "stone": 6, "straw": 7, "black": 8, "terra": 9, "slate": 10, "yellow": 11, "glass": 12, "lime": 13, "turf": 14, "gray": 15}
const MORE = {"primer": Vector3(.30, .085, .05), "rust": Vector3(.17, .085, .05), "coral": Vector3(.58, .52, .42), "adobe": Vector3(.36, .22, .125), "ply": Vector3(.52, .38, .22), "redwood": Vector3(.34, .15, .085), "tufa": Vector3(.68, .62, .49), "bamboo": Vector3(.44, .38, .15), "clay": Vector3(.40, .27, .15), "gravel": Vector3(.47, .43, .36), "white": Vector3(.72, .71, .68), "gold": Vector3(.62, .50, .32), "block": Vector3(.40, .39, .37), "log": Vector3(.42, .25, .12), "sod": Vector3(.15, .125, .05)}
# way: [pattern, its width, its height, order, step]    order: 0 row by row round the house, 1 from the back to the front, 2 from one side to the other, 3 piece by piece, 4 triangle by triangle, 5 upward
const WAY = {"balloon": [1, .6, 1.3, 5, 1.0], "platform": [1, .6, 1.3, 0, 2.9], "studz": [1, .6, 1.3, 1, 3.4], "studx": [1, .6, 1.3, 2, 3.4], "bents": [2, 1.7, 1.45, 1, 2.6], "bentx": [2, 1.7, 1.45, 2, 2.6], "posts": [2, 1.9, 2.9, 0, 2.9], "iron": [3, 1.6, 3.2, 0, 3.2], "steel": [3, 3.4, 3.0, 0, 3.0], "shell": [12, .5, .5, 5, 1.0], "mesh": [4, .34, .34, 5, 1.0], "cast": [5, 2.4, 1.2, 0, 2.9], "panel": [5, 3.0, 2.9, 3, 2.9], "block": [5, .42, .21, 0, .42], "brick": [5, .27, .10, 0, .40], "stone": [5, .86, .42, 0, .42], "rubble": [5, .46, .28, 0, .28], "adobe": [5, .48, .17, 0, .34], "wings": [5, .86, .42, 2, 13.0], "bays": [5, .27, .10, 2, 4.2], "log": [8, 9.0, .30, 0, .30], "lath": [9, .5, .08, 5, 1.0], "poured": [10, 1.0, .5, 0, .5], "tri": [11, 1.0, 1.0, 4, 1.0], "raft": [7, .6, .34, 5, 1.0], "raftz": [7, .6, .34, 1, 1.2], "raftx": [7, .6, .34, 2, 1.2], "deck": [5, 2.4, 1.2, 2, 2.4], "boards": [5, 2.6, .18, 0, .54], "sod": [5, .52, .20, 0, .20]}
const FIN = {"up": [5, 1.0], "rows": [0, .34], "courses": [0, .42], "floors": [0, 2.9], "x": [2, .05], "z": [1, .05], "pieces": [3, 1.0], "sheets": [2, .7], "tri": [4, 1.0], "wings": [2, 13.0], "bays": [2, 4.2]}
const R = {
"beach": {"m": ["wwcu", "ws_hat"], "f": ["slab", "conc"], "w": ["steel", "white", 2.6, 4.4, 6.6, 8.4, "x"], "r": ["deck", "conc", 4.2, 5.8, 6.4, 7.4, "x"], "t": [7.6, 9.4], "g": 9.2, "c": ["tower", "glass", 2.8, 9.4], "p": ["steel", "glass", "mixer"], "s": [[0, "dig", "The ground is made level."], [1.4, "pour", "One flat slab of concrete is poured."], [2.8, "metal", "A few slim steel posts carry everything."], [4.4, "metal", "The flat roof is laid on the posts."], [6.6, "soft", "The few solid walls are plastered smooth."], [8.7, "glass", "Glass closes the rest, floor to ceiling."]]},
"vic": {"d": false, "m": ["wwccuus", "cl_fla"], "f": ["cellar", "brick"], "w": ["balloon", "pine", 2.8, 5.4, 7.4, 9.6, "rows"], "r": ["raftz", "pine", 5.0, 6.6, 6.8, 8.6, "rows"], "t": [9.2, 11.2], "a": ["pole", 5.6, 7.2, 9.8, 11.0], "p": ["lumber", "bricks", "saw"], "s": [[0, "dig", "A cellar is dug."], [1.6, "stone", "Its walls are laid in brick."], [2.9, "wood", "Long, light studs run from cellar to roof."], [5.1, "wood", "Rafters and gables take shape."], [7.0, "wood", "Siding and shingles go on in rows."], [9.3, "soft", "Brackets and turned posts, straight from the catalog."]]},
"craft": {"m": ["wwccus", "cl_fla"], "f": ["cellar", "conc"], "w": ["studx", "pine", 2.8, 5.0, 7.2, 9.2, "rows"], "r": ["raftx", "pine", 4.8, 6.4, 6.6, 8.4, "rows"], "t": [8.8, 10.6], "p": ["lumber", "bricks", "saw", "ladder"], "s": [[0, "dig", "A cellar is dug under the house."], [1.6, "pour", "Concrete makes the cellar walls."], [2.9, "wood", "Walls are nailed together flat, then tipped up."], [4.9, "wood", "Low rafters reach far past the walls."], [6.8, "wood", "Shingles above, boards below."], [8.9, "wood", "The porch gets its sturdy posts."]]},
"villa": {"m": ["wwwccu", "cl_shs"], "f": ["stone", "stone"], "w": ["rubble", "stone", 2.0, 5.6, 7.6, 9.8, "x"], "r": ["raft", "dark", 5.2, 6.4, 6.6, 8.6, "rows"], "t": [9.0, 10.8], "a": ["pole", 3.0, 5.0, 9.6, 10.6], "p": ["stones", "tiles", "sand", "tubs"], "s": [[0, "dig", "Trenches are dug for thick walls."], [1.8, "stone", "The walls are laid in stone and lime."], [5.3, "wood", "Timbers for a gentle roof."], [6.7, "stone", "Clay tiles are laid from the eaves up."], [8.0, "soft", "Plaster hides the stones."], [9.8, "metal", "Shutters and iron go on."]]},
"ranch": {"m": ["wwccus", "cap"], "f": ["slab", "conc"], "w": ["studx", "pine", 2.6, 4.8, 6.8, 9.0, "x"], "r": ["raftx", "pine", 4.4, 6.0, 6.4, 8.2, "sheets"], "t": [8.6, 10.2], "p": ["lumber", "bricks", "mixer", "saw"], "s": [[0, "dig", "The desert ground is made level."], [1.4, "pour", "A slab is poured: no stairs, one floor."], [2.7, "wood", "The long, low frame grows sideways."], [4.6, "wood", "Rafters hang far out, for shade."], [6.8, "soft", "Walls are closed against the heat."], [8.7, "glass", "A big window for the view."]]},
"lodge": {"m": ["ppppwwc", "cl_fla"], "f": ["stone", "gray"], "w": ["log", "log", 1.8, 6.2, 6.6, 8.6, "courses"], "r": ["raftz", "log", 5.8, 7.2, 7.4, 9.4, "rows"], "t": [8.4, 10.4], "c": ["hoist", "log", 1.8, 7.0], "p": ["logs", "logs", "stones"], "s": [[0, "stone", "Boulders from the slope make the footing."], [1.9, "wood", "Whole logs are notched and stacked."], [4.2, "wood", "Corner by corner, log on log."], [6.0, "wood", "The roof is steep, so the snow slides off."], [7.6, "wood", "Shingles go on from the eaves up."], [9.0, "stone", "The gaps between the logs are sealed."]]},
"school": {"d": false, "m": ["wwwcccuu", "cl_fla"], "f": ["cellar", "gray"], "w": ["brick", "brick", 2.6, 6.8, 7.4, 9.4, "courses"], "r": ["raft", "dark", 6.4, 7.6, 7.8, 9.6, "rows"], "t": [8.6, 10.4], "a": ["pole", 3.2, 6.2, 9.4, 10.6], "c": ["wood", "stone", 2.8, 9.0], "p": ["bricks", "bricks", "sand", "tubs"], "s": [[0, "dig", "A cellar is dug for the big furnace."], [1.6, "stone", "Stone footings carry the weight."], [2.8, "stone", "Thick brick walls rise row by row."], [5.2, "stone", "Tall openings are left for daylight."], [6.8, "wood", "The roof and the bell tower."], [9.0, "glass", "High windows, set close together."]]},
"factory": {"d": false, "m": ["wwwcccuu", "cl_fla"], "f": ["cellar", "gray"], "w": ["posts", "dark", 2.4, 5.4, 5.8, 9.6, "courses"], "r": ["deck", "pine", 5.2, 6.4, 7.6, 8.8, "sheets"], "t": [9.0, 10.6], "a": ["pole", 5.6, 8.0, 9.8, 10.8], "c": ["wood", "timber", 2.4, 8.8], "p": ["timber", "bricks", "bricks", "tubs"], "s": [[0, "dig", "Deep footings, for heavy machines."], [2.5, "wood", "Very thick timbers go up first."], [4.4, "wood", "Thick wood chars slowly in a fire."], [6.0, "stone", "Then brick walls close around them."], [8.0, "soft", "A flat roof keeps out the rain."], [9.4, "glass", "Rows of tall windows, now for lofts."]]},
"pent": {"d": false, "T": 15.5, "m": ["wwwwcccuu", "cl_fla"], "f": ["cellar", "conc"], "w": ["steel", "primer", 2.4, 7.8, 8.2, 12.0, "courses"], "r": ["deck", "conc", 7.6, 9.0, 9.2, 10.8, "x"], "t": [10.8, 13.4], "a": ["pole", 8.0, 9.4, 12.4, 13.8], "c": ["wood", "beam", 2.4, 13.2], "p": ["steel", "bricks", "bricks", "tubs"], "s": [[0, "dig", "The cellar is dug down to firm ground."], [2.4, "metal", "A steel frame goes up, floor after floor."], [5.4, "metal", "Glowing rivets hold the beams together."], [8.2, "stone", "Brick closes the frame. The steel carries it."], [10.8, "soft", "The top steps back and leaves room for terraces."], [12.6, "wood", "Last of all, the water tank."]]},
"barca": {"d": false, "m": ["wwccuuu", "cl_fla"], "f": ["cellar", "gray"], "w": ["iron", "primer", 2.4, 5.0, 5.8, 9.0, "pieces"], "r": ["deck", "brick", 5.0, 6.2, 7.4, 8.8, "pieces"], "t": [8.6, 10.6], "a": ["pole", 5.4, 7.8, 9.8, 10.8], "c": ["wood", "stone", 2.6, 9.0], "p": ["steel", "stones", "tubs"], "s": [[0, "dig", "The cellar is dug."], [2.5, "metal", "Stone pillars and iron beams hold up the floors."], [4.4, "metal", "So the front can be any shape at all."], [6.0, "stone", "Stone blocks are tied to the frame."], [7.8, "stone", "Masons carve them into waves."], [9.4, "metal", "Curling iron for the balconies."]]},
"deco": {"m": ["wwwccu", "cl_new"], "f": ["cellar", "conc"], "w": ["block", "block", 2.6, 6.0, 7.2, 9.4, "x"], "r": ["deck", "conc", 5.8, 7.0, 7.2, 8.4, "x"], "t": [9.0, 10.6], "a": ["steel", 3.4, 5.6, 9.2, 10.2], "p": ["blocks", "mixer", "sand"], "s": [[0, "dig", "The round corner is drawn with a string."], [1.6, "pour", "Concrete makes the cellar walls."], [2.8, "stone", "Blocks follow the curve."], [5.9, "pour", "A flat roof, like the deck of a ship."], [7.3, "soft", "Stucco is smoothed until no joint shows."], [9.2, "metal", "Rails, stripes and round windows."]]},
"greek": {"d": false, "m": ["ppppwwcu", "cl_shs"], "f": ["cellar", "brick"], "w": ["bents", "dark", 2.6, 5.0, 7.0, 9.0, "rows"], "r": ["raftz", "dark", 4.8, 6.2, 6.4, 8.2, "rows"], "t": [8.0, 10.4], "c": ["wood", "column", 2.6, 10.2], "p": ["timber", "columns", "lumber"], "s": [[0, "dig", "A cellar with brick walls."], [2.7, "wood", "Heavy timber frames are raised one by one."], [4.9, "wood", "Rafters make the front of a temple."], [6.8, "wood", "Smooth boards cover the frame."], [8.4, "wood", "Hollow wooden columns are set up."], [9.9, "soft", "White paint makes it look like marble."]]},
"glas": {"d": false, "m": ["wwwccuu", "cl_fla"], "f": ["cellar", "gray"], "w": ["rubble", "gray", 2.4, 6.2, 7.4, 9.6, "x"], "r": ["raftx", "dark", 5.8, 7.0, 7.2, 9.0, "rows"], "t": [9.0, 10.8], "a": ["pole", 3.2, 6.0, 9.8, 10.8], "p": ["stones", "slates", "tubs"], "s": [[0, "dig", "The cellar is dug."], [2.5, "stone", "Thick stone walls, like an old Scottish tower."], [5.9, "wood", "Steep rafters go up."], [7.2, "stone", "Slates are nailed on in rows."], [8.4, "soft", "A rough coat of lime keeps out the rain."], [9.8, "metal", "Slim, dark lines of iron and wood."]]},
"pomo": {"m": ["wwcus", "ws_hat"], "f": ["cellar", "conc"], "w": ["platform", "pine", 2.6, 5.0, 7.4, 9.4, "pieces"], "r": ["raftz", "pine", 4.8, 6.0, 6.2, 7.8, "sheets"], "t": [8.8, 10.4], "c": ["tower", "truss", 2.8, 9.8], "p": ["lumber", "boards", "saw"], "s": [[0, "dig", "The cellar is dug."], [1.6, "pour", "Concrete makes its walls."], [2.7, "wood", "An ordinary frame goes up."], [4.9, "wood", "Then come the shapes: gable, arch, square."], [7.4, "soft", "Candy colors, one block at a time."], [9.0, "wood", "Too large and too flat, all on purpose."]]},
"shot": {"d": false, "m": ["wwcs", "cl_fla"], "f": ["piers", "brick"], "w": ["studz", "pine", 2.2, 5.0, 7.0, 9.0, "rows"], "r": ["raftz", "pine", 4.6, 6.2, 6.6, 8.2, "rows"], "t": [8.6, 10.4], "p": ["lumber", "bricks", "saw"], "s": [[0, "stone", "Brick piers lift it off the damp ground."], [2.3, "wood", "One room is framed behind the other."], [4.7, "wood", "There is no hall, only doors in a line."], [6.7, "wood", "Boards overlap to shed the rain."], [8.7, "wood", "Brackets and shutters dress the front."]]},
"prair": {"m": ["wwccus", "cl_fla"], "f": ["cellar", "conc"], "w": ["studx", "pine", 2.6, 4.8, 7.0, 9.0, "x"], "r": ["raftx", "pine", 4.6, 6.4, 6.6, 8.6, "rows"], "t": [8.6, 10.6], "c": ["hoist", "beam", 4.2, 6.6], "p": ["lumber", "steel", "tubs"], "s": [[0, "dig", "The cellar is dug."], [2.7, "wood", "Long, low walls follow the flat land."], [4.5, "metal", "Long beams let the roof hang far out."], [6.8, "wood", "Shingles on a low, wide roof."], [7.6, "soft", "Pale stucco between dark bands of wood."], [9.2, "glass", "Colored glass in long rows."]]},
"kyoto": {"m": ["wwppcu", ""], "f": ["stone", "gray"], "w": ["bents", "dark", 1.6, 3.8, 7.4, 9.4, "z"], "r": ["raftz", "pine", 3.6, 4.8, 5.0, 7.2, "rows"], "t": [8.8, 10.6], "d": false, "p": ["timber", "tiles", "tubs", "bamboo"], "s": [[0, "stone", "Flat stones are laid under every post."], [1.7, "wood", "The frame is joined with cut wood joints."], [3.7, "wood", "Rafters go up at once."], [5.1, "stone", "It is tiled while the walls are still open."], [7.4, "soft", "Clay is pressed onto woven bamboo."], [9.2, "wood", "Lattices and sliding doors come last."]]},
"vien": {"d": false, "m": ["wwwcccuu", "cl_fla"], "f": ["cellar", "brick"], "w": ["brick", "brick", 2.4, 6.4, 7.2, 9.4, "floors"], "r": ["raft", "dark", 6.0, 7.2, 7.4, 8.8, "rows"], "t": [8.8, 10.8], "a": ["pole", 3.0, 6.2, 10.0, 11.2], "p": ["bricks", "bricks", "tubs", "sand"], "s": [[0, "dig", "Cellars are dug, for coal and wine."], [2.5, "stone", "Brick walls rise floor by floor."], [6.1, "wood", "The roof frame closes the top."], [7.3, "soft", "Plaster makes the front smooth and plain."], [8.9, "soft", "Then come flowers, leaves and gold."]]},
"brown": {"d": false, "m": ["wwwccuu", "cl_fla"], "f": ["cellar", "gray"], "w": ["brick", "brick", 2.4, 6.2, 7.0, 9.2, "pieces"], "r": ["deck", "pine", 6.0, 7.0, 7.2, 8.2, "sheets"], "t": [8.6, 10.6], "a": ["pole", 3.0, 6.0, 9.4, 10.6], "c": ["hoist", "stone", 6.6, 9.4], "p": ["bricks", "stones", "sand"], "s": [[0, "dig", "The cellar is dug below the street."], [2.5, "stone", "Brick walls stand side by side with the neighbors."], [6.1, "wood", "Beams run from wall to wall."], [7.1, "stone", "Slabs of brownstone cover the front."], [8.8, "stone", "The high steps, called a stoop."], [10.0, "metal", "Iron rails and a heavy front door."]]},
"riad": {"m": ["wwwwccc", ""], "f": ["stone", "clay"], "w": ["adobe", "adobe", 1.8, 5.6, 7.2, 9.4, "x"], "r": ["deck", "dark", 5.4, 6.6, 6.8, 8.0, "x"], "t": [8.6, 10.6], "a": ["pole", 2.8, 5.2, 9.0, 10.0], "d": false, "p": ["adobe", "tubs", "timber", "tiles"], "s": [[0, "dig", "Four sides are marked round an open court."], [1.9, "stone", "Thick walls of earth and brick."], [3.9, "stone", "Few windows outside, for shade and quiet."], [5.5, "wood", "Beams carry the flat roofs."], [7.3, "soft", "Lime plaster is rubbed smooth."], [9.0, "stone", "Tiles are cut and set by hand."]]},
"cargo": {"k": [[-1.2, 1.5, 2.76, 6.0, -6.3, 6.3, 4.0, 6.2], [-6.5, -3.5, 2.76, 6.0, -3.3, 3.3, 6.3, 8.3], [-6.5, 6.5, -0.6, 2.77, -2.62, 2.62, 1.8, 3.9], [-20, 20, -2, 9, -20, 20, 8.6, 9.0, 0]], "m": ["ww", "ws_hat"], "f": ["piers", "conc"], "w": ["", "", 0, 0, 0, .1, "up"], "r": ["", "", 0, 0, 0, .1, "up"], "t": [0, .1], "g": 9.6, "c": ["tower", "", 1.6, 9.6], "p": ["steel", "glass", "tubs"], "s": [[0, "dig", "A few concrete blocks are all it needs."], [1.8, "metal", "The first steel box swings in."], [4.2, "metal", "Boxes are stacked and locked together."], [6.8, "metal", "Openings are framed in steel."], [9.0, "glass", "Windows and doors fill the holes."]]},
"tudor": {"m": ["wwccuus", "cl_new"], "f": ["cellar", "conc"], "w": ["platform", "pine", 2.6, 5.0, 7.0, 8.8, "x"], "r": ["raftx", "pine", 4.8, 6.4, 6.6, 8.6, "rows"], "t": [8.6, 10.2], "x": {"darkw": [8.8, 10.8, "x"]}, "a": ["pole", 4.6, 6.4, 10.2, 11.0], "p": ["lumber", "bricks", "timber", "tubs"], "s": [[0, "dig", "The cellar is dug."], [2.7, "wood", "A new frame, for a house that will look old."], [4.9, "wood", "Steep gables, as in the 1500s."], [7.0, "soft", "Pale stucco covers the walls."], [8.9, "wood", "Dark timbers are set on, just for looks."]]},
"treeh": {"m": ["pppuu", "cap"], "f": ["poles", "dark"], "w": ["studz", "pine", 3.8, 6.0, 7.2, 9.2, "rows"], "r": ["raftz", "pine", 5.8, 6.8, 7.0, 8.8, "rows"], "t": [2.6, 10.4], "d": false, "c": ["hoist", "timber", 2.6, 9.0], "p": ["timber", "lumber", "ladder"], "s": [[0, "wood", "Tall poles are set between the trees."], [2.4, "wood", "A platform is hung high up."], [3.9, "wood", "Every board goes up on a rope."], [6.0, "wood", "Walls and roof, light as they can be."], [8.6, "soft", "The trees keep room to grow and sway."]]},
"seven": {"m": ["wwcuus", "cap"], "f": ["cellar", "conc"], "w": ["studx", "pine", 2.6, 5.4, 7.0, 9.2, "sheets"], "r": ["raftx", "pine", 5.0, 6.4, 6.6, 8.2, "sheets"], "t": [8.8, 10.4], "p": ["lumber", "boards", "saw", "ladder"], "s": [[0, "dig", "The cellar is dug."], [2.7, "wood", "Tall boxes are framed side by side."], [5.1, "wood", "Each roof slants its own way."], [7.0, "wood", "Bare cedar boards, left to turn gray."], [9.0, "glass", "Windows go wherever the light is good."]]},
"castle": {"m": ["wwwwcccuuu", ""], "T": 16.5, "f": ["cellar", "gray"], "w": ["stone", "stone", 2.4, 8.0, 8.6, 11.0, "courses"], "r": ["raft", "dark", 7.6, 9.2, 9.4, 11.4, "rows"], "t": [10.4, 12.4], "a": ["pole", 3.2, 7.6, 11.4, 12.8], "c": ["tread", "stone", 2.4, 10.4], "d": false, "p": ["stones", "stones", "timber", "slates"], "s": [[0, "dig", "Deep footings for a heavy house."], [2.5, "stone", "People walk in the wheel, and the stones go up."], [5.6, "stone", "Round towers rise ring by ring."], [7.8, "wood", "Carpenters frame the pointed roofs."], [9.6, "stone", "Slates are nailed on in rows."], [11.6, "glass", "And, unlike a real castle, warm-air heating."]]},
"paris": {"d": false, "m": ["wwwccuuu", "cl_fla"], "f": ["cellar", "gray"], "w": ["stone", "tufa", 2.4, 6.8, 7.2, 9.0, "courses"], "r": ["raft", "dark", 6.4, 7.6, 7.8, 9.4, "sheets"], "t": [8.8, 10.8], "a": ["pole", 3.0, 6.4, 9.6, 10.8], "c": ["wood", "stone", 2.4, 8.4], "p": ["stones", "stones", "sheets", "tubs"], "s": [[0, "dig", "Cellars are dug for coal and wine."], [2.5, "stone", "The front is built of cut limestone."], [4.7, "stone", "Every floor lines up with the next house."], [6.6, "wood", "The rules even set the slope of the roof."], [8.0, "metal", "Sheets of zinc cover it."], [9.6, "metal", "Iron balconies finish the front."]]},
"lhouse": {"m": ["wwwccuu", "cl_fla"], "f": ["stone", "gray"], "w": ["brick", "brick", 1.8, 7.0, 7.6, 9.6, "up"], "r": ["raftx", "pine", 4.4, 5.8, 6.2, 8.0, "rows"], "t": [8.4, 10.6], "a": ["pole", 2.6, 6.8, 9.6, 11.0], "c": ["wood", "bricks", 2.0, 10.6], "p": ["bricks", "bricks", "lumber", "tubs"], "s": [[0, "dig", "The tower needs firm ground."], [1.9, "stone", "Ring on ring, a little smaller each time."], [4.5, "wood", "The keeper’s house goes up beside it."], [7.7, "soft", "Paint makes the tower easy to see from the sea."], [9.4, "glass", "The iron lantern room goes on top."]]},
"chalet": {"d": false, "m": ["ppppwwu", "cl_fla"], "f": ["cellar", "gray"], "w": ["log", "log", 2.6, 6.0, 6.8, 8.8, "courses"], "r": ["raftz", "log", 5.6, 7.0, 7.2, 9.0, "rows"], "t": [8.4, 10.4], "p": ["logs", "timber", "stones"], "c": ["hoist", "log", 2.6, 6.4], "s": [[0, "dig", "The cellar is dug into the slope."], [1.5, "stone", "Stone below, against damp and snow."], [2.7, "wood", "Squared timbers, locked at the corners."], [5.8, "wood", "A wide roof keeps snow off the walls."], [8.6, "wood", "The balcony, where washing and herbs dry."]]},
"spanish": {"m": ["wwwccus", "cl_fla"], "f": ["cellar", "conc"], "w": ["platform", "pine", 2.6, 4.8, 7.4, 9.4, "x"], "r": ["raft", "pine", 4.6, 6.0, 6.2, 8.4, "rows"], "t": [9.0, 10.8], "p": ["lumber", "tiles", "tubs", "sand"], "s": [[0, "dig", "The cellar is dug."], [2.7, "wood", "Under the white walls hides a wood frame."], [4.7, "wood", "Low rafters for a heavy roof."], [6.3, "stone", "Rounded clay tiles, row by row."], [7.6, "soft", "Wire mesh holds the stucco."], [9.3, "metal", "Black iron rails and lanterns."]]},
"finca": {"m": ["wwccuu", "cl_shs"], "f": ["stone", "gray"], "w": ["balloon", "bamboo", 1.8, 4.6, 6.8, 9.0, "x"], "r": ["raft", "bamboo", 4.4, 5.8, 6.0, 8.2, "rows"], "t": [8.4, 10.6], "d": false, "p": ["bamboo", "bamboo", "tiles", "tubs"], "s": [[0, "stone", "A low base of stone."], [1.9, "wood", "Giant bamboo, called guadua, makes the frame."], [4.5, "wood", "It is light, strong, and bends in an earthquake."], [6.1, "stone", "Clay tiles for the rain."], [7.0, "soft", "Split bamboo, coated with earth and lime."], [8.8, "wood", "Painted railings all along the porch."]]},
"palaf": {"m": ["wwccu", "cl_fla"], "f": ["poles", "dark"], "w": ["balloon", "pine", 3.4, 5.6, 7.0, 9.4, "rows"], "r": ["raftz", "pine", 5.4, 6.6, 6.8, 8.4, "sheets"], "t": [2.4, 10.6], "d": false, "p": ["timber", "lumber", "shingles"], "s": [[0, "wood", "Strong posts are set in the shore."], [2.2, "wood", "Beams tie them together, above the tide."], [3.5, "wood", "A light frame stands on top."], [6.9, "wood", "Shingles, cut like the scales of a fish."], [9.2, "soft", "And a bright coat of paint."]]},
"jer": {"m": ["wwwwwccu", ""], "f": ["stone", "gold"], "w": ["stone", "gold", 1.8, 6.4, 7.0, 9.2, "courses"], "r": ["deck", "lime", 6.2, 7.4, 7.6, 8.8, "x"], "t": [8.6, 10.6], "a": ["pole", 2.8, 6.0, 9.2, 10.4], "d": false, "p": ["stones", "stones", "stones", "tubs"], "s": [[0, "dig", "Old walls and cisterns lie below."], [1.9, "stone", "Golden stone is cut and dressed by hand."], [4.3, "stone", "Thick walls turn their backs to the street."], [6.4, "stone", "Each room is closed with a stone vault."], [7.8, "soft", "Lime plaster keeps the roofs dry."], [9.2, "stone", "The court is paved."]]},
"swah": {"m": ["wwwccu", ""], "f": ["stone", "coral"], "w": ["rubble", "coral", 1.8, 5.8, 7.2, 9.4, "x"], "r": ["raft", "dark", 5.4, 6.6, 6.8, 8.6, "rows"], "t": [8.8, 10.6], "a": ["pole", 2.8, 5.4, 9.2, 10.2], "d": false, "p": ["stones", "poles", "tubs"], "s": [[0, "dig", "The narrow lot is marked out."], [1.9, "stone", "Walls of coral stone, set in lime."], [4.0, "wood", "Mangrove poles carry the floors."], [5.5, "wood", "So rooms are only as wide as a pole is long."], [7.3, "soft", "White lime plaster throws back the heat."], [9.2, "wood", "The carved door is hung."]]},
"bauh": {"m": ["wwccu", "cl_new"], "f": ["cellar", "conc"], "w": ["steel", "conc", 2.4, 4.8, 6.8, 9.0, "x"], "r": ["deck", "conc", 4.6, 5.8, 6.2, 7.2, "x"], "t": [8.4, 10.0], "g": 9.8, "a": ["steel", 5.0, 6.4, 9.0, 10.0], "c": ["tower", "bucket", 2.4, 9.8], "p": ["blocks", "steel", "glass", "mixer"], "s": [[0, "dig", "The cellar is dug."], [2.5, "pour", "Posts and floors of concrete come first."], [4.7, "pour", "A flat roof, to be used like a garden."], [6.4, "stone", "The walls carry nothing; they only close it."], [7.4, "soft", "White plaster, and no ornament at all."], [9.2, "glass", "Big windows in thin steel frames."]]},
"eigh": {"m": ["wwcuus", "ws_hat"], "f": ["cellar", "conc"], "w": ["platform", "pine", 2.6, 5.0, 7.0, 9.0, "rows"], "r": ["raftx", "pine", 4.8, 6.2, 6.4, 8.2, "rows"], "t": [8.8, 10.4], "c": ["tower", "truss", 2.8, 8.4], "p": ["lumber", "boards", "boards", "saw"], "s": [[0, "dig", "A big cellar, for a big house."], [1.6, "pour", "Concrete is poured into wooden forms."], [2.7, "wood", "Two floors of studs, nailed with air guns."], [4.9, "wood", "Ready-made trusses: as many gables as will fit."], [7.0, "wood", "Siding goes on in long strips."], [9.0, "glass", "The tall window over the front door."]]},
"mobil": {"m": ["wwc", "ws_hat"], "s": [[0, "wood", "Blocks are set under the steel frame."], [2.4, "wood", "The crew builds steps and a porch."], [5.4, "soft", "A skirt hides the wheels."]]},
"tiny": {"m": ["wwc", "cap"], "s": [[0, "wood", "Blocks go under the trailer."], [2.6, "wood", "The crew builds the deck."], [5.6, "wood", "Steps, planters and a railing."]]},
"van": {"m": ["ww", "cap"], "s": [[0, "wood", "Chocks go behind the wheels."], [2.6, "soft", "The awning is rolled out."], [5.4, "wood", "Chairs, table and lights."]]},
"camper": {"m": ["ww", "cap"], "s": [[0, "metal", "The jacks come down."], [2.4, "metal", "Rooms slide out of the sides."], [5.0, "soft", "The awning and the patio."]]},
"sheph": {"m": ["wwc", "cl_fla"], "s": [[0, "wood", "Blocks go under the iron wheels."], [2.8, "wood", "Steps are set to the door."], [5.4, "wood", "A little porch and a fence."]]},
"cabo": {"m": ["wwwc", "cl_fla"], "s": [[0, "metal", "The caboose is set on its own short track."], [2.6, "wood", "The crew builds a platform."], [5.4, "wood", "Steps, rails and lanterns."]]},
"prk": {"m": ["wwwcccus", "cap"], "f": ["", ""], "w": ["bents", "dark", 2.4, 4.4, 6.2, 8.0, "rows"], "r": ["raftz", "dark", 4.2, 5.4, 5.8, 7.6, "rows"], "t": [2.0, 8.4], "p": ["lumber", "sand", "stones"], "s": [[0, "dig", "Paths are laid out with string."], [2.2, "wood", "A shelter for rain and birthdays."], [5.6, "wood", "Its roof is shingled."], [8.2, "soft", "Trees are planted for the next hundred years."]]},
"grdn": {"m": ["wwwwwcccc", "cl_shs"], "f": ["", ""], "w": ["studx", "pine", 2.4, 4.4, 6.2, 8.0, "rows"], "r": ["raftx", "pine", 4.2, 5.4, 5.8, 7.6, "sheets"], "t": [1.6, 8.6], "p": ["lumber", "sand", "ladder"], "s": [[0, "dig", "Neighbors clear the lot together."], [2.2, "wood", "A shed for tools comes first."], [4.6, "wood", "Beds are framed with boards."], [8.0, "soft", "Good soil, and the first seedlings."]]},
"bavar": {"d": false, "m": ["wwwwccuu", "cl_fla"], "f": ["cellar", "gray"], "w": ["rubble", "lime", 2.6, 6.0, 6.8, 9.0, "floors"], "r": ["raftz", "dark", 5.6, 7.0, 7.2, 9.0, "rows"], "t": [8.2, 10.4], "a": ["pole", 3.4, 5.6, 9.0, 10.0], "p": ["stones", "timber", "tubs", "shingles"], "s": [[0, "dig", "A cellar for milk and potatoes."], [2.7, "stone", "Thick walls for people and animals."], [5.7, "wood", "One long roof for house, stable and hay."], [7.0, "soft", "The walls are whitewashed."], [8.6, "wood", "Dark wood and a balcony for flowers."], [9.8, "soft", "Painters add frames around the windows."]]},
"chato": {"m": ["wwwwwcccccuuuu", ""], "T": 21.0, "f": ["stone", "tufa"], "w": ["wings", "tufa", 2.0, 10.6, 11.0, 14.6, "wings"], "r": ["raftx", "dark", 9.0, 12.2, 12.4, 15.4, "sheets"], "t": [13.0, 16.6], "a": ["pole", 3.0, 9.6, 14.6, 16.6], "c": ["tread", "stone", 2.2, 14.0], "d": false, "p": ["stones", "stones", "timber", "slates", "stones"], "s": [[0, "dig", "Hundreds of people level the ground."], [2.2, "stone", "White stone arrives by boat on the river."], [5.0, "stone", "Walking in the wheel lifts the blocks."], [7.8, "stone", "Wing by wing, with a tower at each corner."], [10.2, "wood", "Whole oaks go into the steep roofs."], [12.8, "stone", "Slates are nailed on, row after row."], [15.4, "stone", "Chimneys and dormers crowd the sky."]]},
"bohem": {"m": ["wwwwwcccccuuuu", ""], "T": 22.0, "f": ["stone", "gray"], "w": ["wings", "stone", 2.0, 11.4, 12.0, 15.6, "wings"], "r": ["raftx", "dark", 10.0, 13.0, 13.2, 16.2, "rows"], "t": [13.6, 17.6], "a": ["pole", 3.0, 10.2, 15.6, 17.6], "c": ["tread", "stone", 2.2, 15.0], "d": false, "p": ["stones", "stones", "timber", "tiles", "stones"], "s": [[0, "dig", "The rock is leveled for the courts."], [2.2, "stone", "A castle like this took four hundred years."], [5.2, "stone", "Each age adds a wing in its newest taste."], [8.2, "stone", "Dark towers, scrolled gables, cheerful palaces."], [11.0, "wood", "Forests of timber for the roofs."], [13.6, "stone", "Tiles, slate and green copper."], [16.0, "metal", "Weather vanes and gilded balls on top."]]},
"calco": {"m": ["wwcu", "ws_hat"], "f": ["cellar", "conc"], "w": ["steel", "primer", 2.4, 4.6, 6.6, 8.4, "pieces"], "r": ["deck", "steel", 4.4, 5.8, 6.2, 7.4, "sheets"], "t": [7.6, 9.4], "g": 9.6, "c": ["tower", "glass", 2.4, 9.8], "p": ["steel", "steel", "glass", "mixer"], "s": [[0, "dig", "The hillside is cut back."], [1.5, "pour", "Concrete walls hold the ground."], [2.6, "metal", "Steel beams reach far out."], [4.7, "metal", "Thin roofs lie on top."], [6.6, "soft", "Concrete, cedar, and little else."], [8.8, "glass", "Sheets of glass as tall as the rooms."]]},
"neco": {"d": false, "m": ["wwccuuu", "cl_fla"], "f": ["cellar", "gray"], "w": ["balloon", "pine", 2.6, 5.0, 7.0, 9.6, "rows"], "r": ["raftx", "pine", 4.8, 6.4, 6.6, 8.6, "rows"], "t": [9.0, 10.8], "a": ["pole", 5.2, 6.8, 9.8, 10.8], "p": ["lumber", "shingles", "shingles", "stones"], "s": [[0, "dig", "The cellar is dug, above the tide."], [1.6, "stone", "Its walls are of field stone."], [2.7, "wood", "A frame with many bays and corners."], [4.9, "wood", "The big roof comes down low."], [6.8, "wood", "Cedar shingles, from the roof to the ground."], [9.2, "soft", "Salt air will turn them silver."]]},
"farmh": {"d": false, "m": ["ppppwwccu", "cl_shs"], "f": ["cellar", "gray"], "w": ["balloon", "pine", 2.6, 5.0, 7.0, 9.2, "rows"], "r": ["raftz", "pine", 4.8, 6.2, 6.4, 8.0, "sheets"], "t": [8.8, 10.6], "p": ["lumber", "stones", "ladder", "saw"], "s": [[0, "dig", "A cellar to keep apples and jars."], [1.6, "stone", "Its walls are laid in stone."], [2.7, "wood", "A plain, square frame, nailed together."], [4.9, "wood", "Rafters, two by two."], [7.0, "wood", "White boards from the bottom up."], [9.0, "wood", "The porch came by train, from a catalog."]]},
"neocl": {"d": false, "m": ["ppppwwcc", ""], "f": ["cellar", "brick"], "w": ["brick", "brick", 2.4, 6.2, 7.0, 9.2, "x"], "r": ["raft", "dark", 5.8, 7.0, 7.2, 8.8, "rows"], "t": [8.8, 10.8], "a": ["pole", 3.0, 5.8, 9.0, 10.0], "c": ["wood", "column", 6.4, 10.6], "p": ["bricks", "bricks", "columns", "tubs"], "s": [[0, "dig", "The cellar is dug, exactly square."], [2.5, "stone", "Brick walls, the same on both sides."], [5.9, "wood", "A calm, even roof."], [7.2, "soft", "Pale stucco, smooth as stone."], [8.9, "stone", "Tall columns are raised at the door."]]},
"dutch": {"m": ["ppppwwcu", ""], "f": ["piles", "dark"], "w": ["brick", "brick", 2.8, 7.0, 7.4, 9.2, "courses"], "r": ["raftz", "dark", 6.6, 7.8, 8.0, 9.6, "rows"], "t": [8.8, 10.6], "a": ["pole", 3.4, 6.6, 9.6, 10.6], "c": ["gable", "crate", 7.8, 10.8], "d": false, "p": ["bricks", "poles", "tiles"], "s": [[0, "wood", "Wooden piles are driven through the soft peat."], [2.0, "wood", "Beams and planks go on top."], [2.9, "stone", "A narrow brick house, as light as possible."], [6.8, "wood", "Steep rafters behind the gable."], [8.6, "wood", "A beam in the gable lifts goods and furniture."]]},
"sanfr": {"d": false, "m": ["wwccuuus", "cl_fla"], "f": ["cellar", "conc"], "w": ["balloon", "redwood", 2.6, 5.6, 7.2, 9.4, "rows"], "r": ["raftz", "redwood", 5.4, 6.6, 6.8, 8.4, "rows"], "t": [9.0, 11.2], "a": ["pole", 5.6, 7.2, 10.4, 11.4], "p": ["lumber", "boards", "saw"], "s": [[0, "dig", "The hill is cut for a cellar."], [2.7, "wood", "Redwood came down the coast by ship."], [5.5, "wood", "Narrow lots, so the house goes up, not out."], [7.3, "wood", "Boards, shingles and bay windows."], [9.2, "wood", "Trim turned and carved by steam-powered tools."], [10.4, "soft", "Painters choose at least three colors."]]},
"dacha": {"d": false, "T": 14.5, "m": ["wwwccuu", "cl_shs"], "f": ["cellar", "stone"], "w": ["log", "log", 2.2, 6.4, 7.4, 9.4, "courses"], "r": ["raft", "pine", 6.2, 7.4, 7.6, 9.4, "rows"], "t": [9.6, 12.6], "a": ["pole", 6.8, 8.2, 11.4, 12.8], "c": ["wood", "beam", 2.4, 12.4], "p": ["logs", "timber", "tubs", "ladder"], "s": [[0, "dig", "A cellar is dug, cool enough for jam and potatoes."], [2.2, "wood", "Logs are notched to lock at the corners."], [4.4, "soft", "Moss is packed between them to keep out the wind."], [6.2, "wood", "Rafters go up over the attic bedrooms."], [7.6, "metal", "Sheets of tin are folded over the roof."], [9.4, "wood", "Boards cover the logs; the veranda gets its glass."], [11.2, "wood", "Last, the sawn lace: hundreds of small pieces."]]},
"cotta": {"roof": "trenc", "m": ["wwcuuu", "cl_shs"], "f": ["stone", "stone"], "w": ["rubble", "stone", 1.8, 5.0, 7.8, 9.4, "x"], "r": ["raft", "dark", 4.6, 5.8, 6.0, 8.8, "rows"], "t": [8.8, 10.6], "d": false, "p": ["stones", "thatch", "thatch", "ladder"], "s": [[0, "dig", "Shallow trenches are dug by hand."], [1.9, "stone", "Walls of what lies close by."], [4.7, "wood", "Rafters of rough poles."], [6.1, "soft", "Thatch is laid in bundles, from the eaves up."], [7.8, "wood", "Hazel rods pin it down."], [9.3, "soft", "The ridge is trimmed; roses are planted."]]},
"mill": {"k": [[-7, 7, 0, 22, 5.15, 7, 11.2, 12.6], [-5.4, 5.4, 12.35, 22, -6, 6, 9.0, 11.1], [-20, 20, -2, 13, -20, 20, -1, 0, 0]], "m": ["wwwccuu", ""], "T": 15.5, "f": ["stone", "gray"], "w": ["brick", "brick", 1.8, 7.8, 7.2, 9.6, "up"], "r": ["", "", 0, 0, 9.0, 9.2, "up"], "t": [7.0, 11.6], "a": ["pole", 2.6, 7.4, 9.4, 10.8], "c": ["wood", "bricks", 2.0, 12.6], "d": false, "p": ["bricks", "bricks", "timber", "poles"], "s": [[0, "dig", "A round footing is dug."], [1.9, "stone", "Ring on ring, each a little smaller."], [5.0, "stone", "It must stand above the trees, to catch the wind."], [7.8, "wood", "The gallery, to reach the sails."], [9.2, "wood", "The cap is lifted on. It turns to face the wind."], [11.2, "soft", "Four sails are fitted."]]},
"octa": {"d": false, "m": ["wwwcccu", "cl_fla"], "f": ["cellar", "gray"], "w": ["poured", "gravel", 2.4, 6.0, 7.2, 9.4, "x"], "r": ["raft", "pine", 5.8, 7.0, 7.2, 8.8, "rows"], "t": [8.4, 10.6], "a": ["pole", 3.2, 5.8, 9.4, 10.4], "p": ["sand", "sand", "boards", "tubs"], "s": [[0, "dig", "Eight corners are staked out with a rope."], [2.5, "pour", "Lime and gravel are packed between boards."], [4.6, "pour", "The boards move up, layer after layer."], [6.0, "wood", "Rafters meet in the middle."], [7.4, "soft", "The walls are coated and painted."], [9.0, "wood", "A porch on every side."]]},
"afram": {"m": ["ppppwu", "cap"], "f": ["cellar", "conc"], "w": ["studz", "pine", 4.8, 6.4, 7.4, 9.0, "x"], "r": ["raftz", "pine", 2.6, 6.0, 6.4, 9.0, "rows"], "t": [8.0, 10.2], "p": ["timber", "lumber", "shingles", "ladder"], "s": [[0, "dig", "A small cellar is dug."], [1.6, "wood", "Triangles are put together flat on the deck."], [2.8, "wood", "They are tipped up, one after another."], [6.4, "wood", "Roof and walls are the same thing here."], [8.4, "glass", "The front is nearly all glass."]]},
"svalb": {"d": false, "T": 15.0, "m": ["wwcup", "ws_hat"], "f": ["poles", "dark"], "w": ["panel", "ply", 3.4, 7.0, 8.8, 11.0, "bays"], "r": ["raftz", "pine", 6.8, 8.2, 8.4, 10.2, "sheets"], "t": [2.2, 12.4], "g": 10.6, "c": ["tower", "panel", 3.0, 10.6], "p": ["panels", "panels", "timber", "lumber"], "s": [[0, "wood", "No cellar: a warm one would thaw the frozen ground."], [1.2, "wood", "Long wooden posts are set deep into the ice below."], [3.4, "wood", "Whole walls arrive by ship, ready-made."], [5.6, "metal", "The crane stands them up, house by house."], [7.0, "wood", "The roofs are steep, with a room under each peak."], [9.0, "soft", "Boards go on, and colors taken from the land."], [11.4, "metal", "Pipes bring heat from town, above the ground."]]},
"torf": {"roof": "turf", "d": false, "m": ["wwwwwccc", "cl_fla"], "T": 16.0, "f": ["stone", "gray"], "w": ["bents", "dark", 1.8, 4.0, 8.4, 10.6, "rows"], "w3": ["sod", "sod", 3.6, 8.2, 8.0, 9.0, "x"], "r": ["raftz", "pine", 6.6, 8.6, 10.2, 13.0, "x"], "t": [10.4, 13.6], "x": {"stonec": [1.3, 3.0, "x"]}, "p": ["stones", "timber", "turf", "turf", "lumber"], "s": [[0, "stone", "No cellar here: large flat stones make a dry base."], [1.9, "wood", "A timber frame goes up. It will carry the roof."], [3.8, "soft", "Turf is cut in wet meadows near the farm."], [5.6, "soft", "Block on block, it makes walls a meter thick."], [7.4, "wood", "Rafters and boards close the roofs."], [8.8, "wood", "The gables get painted boards."], [10.6, "soft", "Grass goes on top; its roots grow it all together."], [13.4, "soft", "Such walls were built anew every few decades."]]},
"earth": {"roof": "turf", "m": ["wwwccc", "ws_hat"], "T": 15.0, "f": ["stone", "conc"], "w": ["mesh", "rust", 2.0, 4.2, 4.6, 7.0, "x"], "r": ["shell", "rust", 2.4, 7.2, 8.8, 11.8, "x"], "t": [7.4, 11.0], "p": ["steel", "mixer", "sand", "turf"], "s": [[0, "dig", "The hillside is opened."], [2.1, "metal", "A net of steel bars is bent to shape."], [4.7, "pour", "Concrete makes a strong shell."], [7.0, "soft", "It is sealed, so no water gets in."], [8.8, "dig", "Then the earth goes back on top."], [10.6, "soft", "Grass holds it all in place."]]},
"dome": {"m": ["wwwwu", "cap"], "T": 15.0, "f": ["slab", "conc"], "w": ["tri", "ply", 5.4, 8.6, 9.0, 11.4, "rows"], "r": ["tri", "ply", 5.4, 8.8, 9.0, 11.8, "rows"], "t": [10.4, 12.0], "strut": [2.6, 5.4], "p": ["lumber", "boards", "shingles", "ladder"], "s": [[0, "dig", "A round place is cleared."], [2.7, "wood", "Struts are bolted together into triangles."], [4.3, "wood", "Every triangle makes the others stiffer."], [5.6, "wood", "Plywood closes them, one by one."], [9.1, "wood", "Shingles, from the ground to the top."], [11.0, "glass", "Some triangles become windows."]]},
"cresc": {"d": false, "m": ["wwwwcccuuu", ""], "T": 16.0, "f": ["cellar", "brick"], "w": ["bays", "brick", 2.4, 8.2, 8.6, 11.0, "bays"], "r": ["raftx", "dark", 7.6, 9.2, 9.4, 11.0, "sheets"], "t": [10.4, 12.6], "a": ["pole", 3.0, 7.6, 11.4, 12.8], "p": ["bricks", "bricks", "bricks", "tubs", "slates"], "s": [[0, "dig", "The curve is drawn on the ground."], [2.5, "stone", "House after house, along the curve."], [5.4, "stone", "Many homes, but one great front."], [7.8, "wood", "The roofs hide behind a low wall."], [8.9, "soft", "Stucco is scored to look like stone."], [11.0, "metal", "Iron railings and shiny black doors."]]},
"venez": {"m": ["wwwccuu", ""], "f": ["piles", "dark"], "w": ["brick", "brick", 2.8, 6.8, 7.4, 9.6, "x"], "r": ["raft", "dark", 6.6, 7.8, 8.0, 9.4, "rows"], "t": [8.8, 11.0], "a": ["pole", 3.4, 6.4, 9.8, 11.0], "d": false, "p": ["bricks", "stones", "poles", "tiles"], "s": [[0, "wood", "Wooden piles are driven down to firm clay."], [2.0, "stone", "Planks, then blocks of white stone."], [2.9, "stone", "Light brick walls: the mud carries only so much."], [6.8, "wood", "A low roof of clay tiles."], [7.6, "soft", "Colored plaster, soft as a sunset."], [9.2, "stone", "Pointed windows, carved in white stone."]]},
"montr": {"k": [[-20, 20, -2, 3.2, 7.52, 12, 9.4, 11.2], [-20, 20, -2, 12, -20, 20, -1, 0, 0]], "m": ["wwwccu", "cl_fla"], "f": ["cellar", "gray"], "w": ["brick", "brick", 2.4, 6.2, 6.6, 8.4, "courses"], "r": ["deck", "pine", 6.0, 7.0, 7.2, 8.2, "sheets"], "t": [8.2, 9.8], "c": ["tower", "bricks", 2.4, 11.0], "p": ["bricks", "bricks", "lumber", "steel"], "s": [[0, "dig", "Cellars below the frost."], [2.5, "stone", "Two houses, one wall between them."], [4.4, "stone", "Two flats in each, one above the other."], [6.2, "wood", "A flat roof holds the snow."], [8.2, "wood", "Balconies, doors and a proud cornice."], [9.2, "metal", "The curved stairs outside swing in last."]]},
"wald": {"m": ["ppppw", "cl_shs"], "f": ["cellar", "gray"], "w": ["bents", "pine", 2.6, 4.6, 6.4, 8.6, "rows"], "r": ["raftz", "pine", 4.4, 5.8, 6.2, 8.0, "rows"], "t": [8.0, 9.8], "d": false, "p": ["logs", "boards", "stones"], "s": [[0, "dig", "A small cellar, dug by hand."], [1.7, "wood", "Pines are cut and squared with an axe."], [2.8, "wood", "Friends help to raise the frame."], [4.6, "wood", "Then rafters for one small room."], [6.4, "wood", "Boards, and shingles over them."], [8.4, "stone", "The chimney comes last, before the winter."]]},
"club": {"m": ["wwwwcccuus", "cl_fla"], "T": 18.0, "f": ["stone", "gray"], "w": ["bents", "dark", 2.2, 7.0, 9.0, 12.6, "rows"], "r": ["raftx", "dark", 6.4, 9.0, 9.2, 12.2, "rows"], "t": [11.0, 14.0], "p": ["timber", "timber", "shingles", "stones", "shingles"], "s": [[0, "dig", "Courts are leveled and the pool is dug."], [2.4, "wood", "The clubhouse gets a heavy timber frame."], [6.6, "wood", "Wide roofs for shady porches."], [9.4, "wood", "Plain wooden shingles, row by row."], [12.4, "pour", "Water runs into the pool."], [14.2, "soft", "Nets go up; the grass is rolled."]]},
"splt": {"m": ["wwccus", "cap"], "f": ["cellar", "conc"], "w": ["studx", "pine", 2.6, 5.0, 7.0, 9.0, "rows"], "r": ["raftx", "pine", 4.8, 6.2, 6.4, 8.2, "rows"], "t": [8.8, 10.4], "p": ["lumber", "blocks", "saw", "mixer"], "s": [[0, "dig", "The ground is dug at two levels."], [1.6, "pour", "The cellar stays unfinished."], [2.7, "wood", "Bedrooms are framed above the garage."], [4.0, "wood", "The living room sits halfway between."], [6.6, "wood", "Shingles above, boards and brick below."], [9.0, "metal", "The garage door is hung."]]},
"sovi": {"m": ["wwuu", "ws_hat"], "f": ["cellar", "conc"], "w": ["panel", "conc", 2.2, 7.2, 7.4, 9.6, "pieces"], "r": ["deck", "conc", 6.8, 7.8, 8.0, 9.0, "sheets"], "t": [7.4, 9.8], "g": 8.6, "c": ["tower", "panel", 2.2, 9.8], "p": ["panels", "panels", "steel", "tubs"], "s": [[0, "dig", "The cellar is dug."], [1.4, "pour", "Foundations are poured in long strips."], [2.3, "metal", "Whole walls arrive from the factory."], [4.4, "metal", "The crane stacks them, floor on floor."], [7.2, "soft", "The joints are sealed. The dark lines stay."], [9.0, "glass", "Balconies are closed in with glass."]]},
"tent": {"m": ["pppppp", ""], "f": ["", ""], "w": ["", "", 0, 0, 3.9, 4.4, "x"], "r": ["", "", 0, 0, 3.9, 4.7, "x"], "t": [.4, 4.6], "up": [5.0, 7.6], "d": false, "p": ["lumber", "poles", "tubs"], "s": [[0, "wood", "A simple deck is laid. Nothing is dug."], [2.4, "wood", "Poles stand up and ropes are tied."], [5.0, "soft", "Everybody pull: the canvas goes up!"], [7.8, "soft", "Flaps, lanterns and rugs."]]},
"bunkr": {"m": ["wwwc", "ws_hat"], "T": 17.6, "f": ["shaft", "conc"], "sh": [[-5.7, -8.5, 3.55], [1.25, -8.5, 2.75], [8.0, -8.5, 3.45]], "hp": [[-7.6, -14.9], [9.6, -14.9]], "cp": [1.25, -13.4, 20.0], "w": ["mesh", "rust", 9.2, 10.6, 10.8, 12.8, "x"], "r": ["deck", "conc", 10.6, 11.6, 11.8, 12.8, "x"], "t": [12.0, 13.8], "g": 13.4, "c": ["tower", "ring", 2.6, 7.0], "p": ["steel", "mixer", "sand", "glass"], "s": [[0, "dig", "Three round shafts are dug side by side, many floors deep."], [2.8, "pour", "Rings of concrete are lowered into each one."], [5.8, "metal", "Stairs and an elevator go into the middle one."], [8.3, "dig", "Thick earth covers it all."], [10.4, "pour", "Only a small entry stands above ground."], [12.6, "glass", "Light and welcome; the strong door is below."]]},
}
class Mk extends RefCounted:   # simple solid things put together from bars, blocks and rings; their colors come from PAL
	var P = PackedVector3Array(); var N = PackedVector3Array(); var C = PackedColorArray(); var I = PackedInt32Array(); var sun = Vector3.UP
	func quad(a, b, c, d, n: Vector3, k: int, dim = 1.0):
		var o = P.size(); var up = n.y * 0.5 + 0.5; var l = Color(sqrt(maxf(n.dot(sun), 0.0)) * dim, (0.55 + 0.40 * up) * dim, (0.75 - 0.45 * up) * dim, k / 255.0)
		for p in [a, b, c, d]: P.append(p); N.append(n); C.append(l)
		I.append_array([o, o + 1, o + 2, o, o + 2, o + 3])
	func box(o: Vector3, x: Vector3, y: Vector3, z: Vector3, k: int):   # middle, and half of each side
		for q in [[x, y, z], [y, z, x], [z, x, y]]:
			for s in [1.0, -1.0]: var c = o + q[0] * s; quad(c - q[1] - q[2], c + q[1] - q[2], c + q[1] + q[2], c - q[1] + q[2], (q[0] * s).normalized(), k)
	func at(o: Vector3, w, h, d, k, ry = 0.0): box(o + Vector3(0, h * 0.5, 0), Vector3(w * 0.5, 0, 0).rotated(Vector3.UP, ry), Vector3(0, h * 0.5, 0), Vector3(0, 0, d * 0.5).rotated(Vector3.UP, ry), k)
	func bar(p: Vector3, q: Vector3, w: float, k: int):
		var v = q - p; if v.length() < 0.001: return
		var x = v.cross(Vector3.UP if absf(v.normalized().y) < 0.9 else Vector3.RIGHT).normalized() * w * 0.5; box((p + q) * 0.5, x, v.cross(x).normalized() * w * 0.5, v * 0.5, k)
	func rod(p: Vector3, q: Vector3, r: float, k: int, n = 8, r1 = -1.0):   # round, with its ends closed
		var v = (q - p).normalized(); var x = v.cross(Vector3.UP if absf(v.y) < 0.9 else Vector3.RIGHT).normalized(); var y = v.cross(x); if r1 < 0.0: r1 = r
		for i in n:
			var a = TAU * i / n; var b = TAU * (i + 1) / n; var u = x * cos(a) + y * sin(a); var w = x * cos(b) + y * sin(b)
			quad(p + u * r, p + w * r, q + w * r1, q + u * r1, (u + w).normalized(), k); quad(p, p + u * r, p + w * r, p, -v, k); quad(q, q + u * r1, q + w * r1, q, v, k)
	func ring(o: Vector3, x: Vector3, y: Vector3, r0, r1, h: Vector3, k: int, n = 20):   # a hoop round o in the plane of x and y, from r0 to r1, h: half its thickness
		for i in n:
			var a = TAU * i / n; var b = TAU * (i + 1) / n; var u = x * cos(a) + y * sin(a); var w = x * cos(b) + y * sin(b); var m = (u + w).normalized(); var t = h.normalized()
			quad(o + u * r1 - h, o + w * r1 - h, o + w * r1 + h, o + u * r1 + h, m, k); quad(o + u * r0 - h, o + w * r0 - h, o + w * r0 + h, o + u * r0 + h, -m, k, 0.6)
			quad(o + u * r0 + h, o + w * r0 + h, o + w * r1 + h, o + u * r1 + h, t, k); quad(o + u * r0 - h, o + w * r0 - h, o + w * r1 - h, o + u * r1 - h, -t, k)
	func mesh() -> ArrayMesh:
		var m = ArrayMesh.new(); if P.is_empty(): return m
		var a = []; a.resize(Mesh.ARRAY_MAX); a[Mesh.ARRAY_VERTEX] = P; a[Mesh.ARRAY_NORMAL] = N; a[Mesh.ARRAY_COLOR] = C; a[Mesh.ARRAY_INDEX] = I; m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); return m
var S; var G; var hs; var q = {}; var geo = {}; var T = 14.0; var parts = []; var odd = []; var whole = []; var panes = []; var mat; var end = 14.0; var said = -1; var kind = ""; var pit; var cover; var pitd = 0.0; var ring; var deck; var stock = []; var levels = []; var crane; var hook; var cable; var load_; var lifts = []; var strut; var heaps = []; var shafts = []; var holed = []; var rail = []; var tip = 0.0; var arm = 9.0; var goal = Vector3(); var turn = 0.0; var nload = -1; var from = Vector3(); var hz = 0.0; var piles = []; var ropes; var H = 8.0
const USED = ["hg", "hf", "bx", "yr", "rm", "rp", "so", "rh", "rc", "ra", "sf", "fh", "fi", "sq", "pr_"]
static func of(id: String) -> Dictionary: return R.get(id.get_slice("~", 0), {})
func w3(p: Vector3) -> Vector3: return S._wd(hs, p)   # from the house's own frame; y counts from its ground floor
func pal(n: String) -> int: return HUE.get(n, 1)
func hue(n: String) -> Vector3: return MORE[n] if MORE.has(n) else PAL[HUE.get(n, 1)]
func give(mk, m = null) -> MeshInstance3D:
	var n = MeshInstance3D.new(); n.mesh = mk.mesh(); n.material_override = m if m else mat; add_child(n); return n
func mk() -> Mk: var m = Mk.new(); m.sun = S.sun; return m
func ground(p: Vector3) -> float: return maxf(hs.g, S.hill(p))
func setup(s, g, h, data, nodes, glass):   # nodes: every solid part of the house
	S = s; G = g; hs = h; kind = str(h.get("kind", h.id)).get_slice("~", 0) if not R.has(h.id.get_slice("~", 0)) else h.id.get_slice("~", 0); q = R.get(kind, {}); geo = data if data is Dictionary else {}; panes = glass; T = q.get("T", 14.0); end = T
	var bb = h.lot.bb; var c = Vector4((bb[0] + bb[1]) * 0.5, (bb[2] + bb[3]) * 0.5, (bb[1] - bb[0]) * 0.5, (bb[3] - bb[2]) * 0.5); H = float(bb[4]); var t = geo.get("t", [H, H * 0.7, H]); if t.size() < 3: t = [t[0] if kind != "mill" else H, t[0] - 0.4, H]
	if not geo.has("o") or geo.o.is_empty(): geo["o"] = [[[[bb[0], bb[2]], [bb[1], bb[2]], [bb[1], bb[3]], [bb[0], bb[3]]]]]
	for b in q.get("k", []): lifts.append({"b": b, "n": [], "at": Vector3(), "t0": float(b[6]), "t1": float(b[7]), "on": false})
	for n in nodes:
		var m = n.material_override; var e = n.get_meta("g"); m.set_shader_parameter("hg", 1); m.set_shader_parameter("hf", Vector4(h.x, h.z, cos(h.a), sin(h.a))); m.set_shader_parameter("bx", c);
		if mat == null and e.t == "corner": mat = m.duplicate()
		var L = q.get("w", ["platform", "pine", 0.6, 3.0, 2.8, 6.4, "up"]); var y0 = G.y0; var y1 = float(h.y) + t[0]; var k = "w"
		if (e.t == "plane" and str(e.get("c", "")) == "ext.2") or (e.t != "plane" and e.m == q.get("roof", "-")): L = q.get("r", ["raft", "pine", 2.0, 3.6, 3.4, 6.4, "rows"]); y0 = float(h.y) + t[1] - 0.05; y1 = float(h.y) + maxf(t[2], 0.0 if e.t == "plane" else H - 0.6); k = "r"
		elif e.t != "plane" and e.m != "skin" and not (kind in ["mill", "lhouse"] and e.m == "ext"): var x = q.get("x", {}).get(e.m, null); L = ["", "", 0.0, 0.0, x[0], x[1], x[2]] if x else ["", "", 0.0, 0.0] + q.get("t", [3.4, 6.4]) + ["up"]; y1 = float(h.y) + H
		else:   # floors outside and the driveway are laid or poured, never framed like a wall
			var ky = str(e.get("c", "")); var a = float(q.get("t", [3.4, 6.4])[0]); if q.has("up"): a = 1.0
			if ky == "ext.3" and q.has("w3"): L = q.w3
			if ky == "ext.6": L = (["mesh", "rust", a - 1.4, a - 0.7, a - 0.6, a + 0.7, "sheets"] if q.get("d", true) else ["", "", 0.0, 0.0, a - 0.2, a + 0.9, "sheets"]); y0 = n.mesh.get_aabb().position.y; k = "r"
			elif ky.ends_with(".5"): L = ["", "", 0.0, 0.0, a - 0.8, a + 0.8, "x"]; k = "f"
			elif ky.ends_with(".4"): L = ["", "", 0.0, 0.0, lerpf(L[4], L[5], 0.7), L[5], "sheets"]; k = "f"
		if q.has("up"): y0 = float(h.y) - 0.06
		var b = n.mesh.get_aabb(); if k != "r": y1 = maxf(y1, b.end.y)
		if k == "f": y0 = b.position.y - 0.1; y1 = y0 + 0.5
		m.set_shader_parameter("yr", Vector2(y0, maxf(y1, y0 + 0.5))); var f = FIN[L[6]]; m.set_shader_parameter("sf", f[0]); m.set_shader_parameter("fh", f[1])
		if L[0] != "": var w = WAY[L[0]]; m.set_shader_parameter("rm", w[0]); m.set_shader_parameter("rp", Vector2(w[1], w[2])); m.set_shader_parameter("so", w[3]); m.set_shader_parameter("rh", w[4]); m.set_shader_parameter("rc", hue(L[1]))
		else: m.set_shader_parameter("rm", -1)
		if m.shader != S.shcut(): odd.append([n, float(L[4])])
		parts.append([m, L]); if q.has("k"): _split(n)
	if mat == null: return
	for i in [["hg", 0], ["rm", -1], ["tex", false], ["kind", 1], ["pn_", PAL.size()], ["shine", 0.0], ["em", 0.0], ["room", 0.0], ["pond", 0.0]]: mat.set_shader_parameter(i[0], i[1])
	var L4 = PackedVector4Array(); L4.resize(32); for i in PAL.size(): L4[i] = Vector4(PAL[i].x, PAL[i].y, PAL[i].z, 0.0)
	mat.set_shader_parameter("pal_", L4); hz = float(h.y) - G.base
	if q.has("f"): _ground()
	if q.has("a"): _scaffold()
	if q.has("c"): _crane()
	if q.has("strut"): _struts(nodes)
	if q.has("up"): _ropes()
	_stock(); pose(-1.0, 0.0)
func _split(n):   # what is lifted in whole becomes pieces of its own; each triangle goes with the first box it lies in
	var a = n.mesh.surface_get_arrays(0); var V = a[Mesh.ARRAY_VERTEX]; var I = a[Mesh.ARRAY_INDEX]; var L = []; for l in lifts: L.append(PackedInt32Array())
	var ca = cos(hs.a); var sa = sin(hs.a)
	for i in range(0, I.size(), 3):
		var p = V[I[i]]; var u = V[I[i + 1]] - p; var v = V[I[i + 2]] - p; var c = p + (u + v) / 3.0 + u.cross(v).normalized() * 0.07; var x = c.x - hs.x; var z = c.z - hs.z; c = Vector3(x * ca - z * sa, c.y - hs.y, x * sa + z * ca)
		for j in lifts.size():
			var b = lifts[j].b; if c.x > b[0] and c.x < b[1] and c.y > b[2] and c.y < b[3] and c.z > b[4] and c.z < b[5]: L[j].append_array([I[i], I[i + 1], I[i + 2]]); break
	for j in lifts.size():
		if L[j].is_empty(): continue
		a[Mesh.ARRAY_INDEX] = L[j]; var m = ArrayMesh.new(); m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); var c = MeshInstance3D.new(); c.mesh = m; c.material_override = n.material_override; add_child(c); lifts[j].n.append(c)
	whole.append(n)
func _poly(L, y, k, m, up = 1.0):   # a flat piece, with that outline
	var a = PackedVector2Array(); for p in L: a.append(Vector2(p[0], p[1]))
	var t = Geometry2D.triangulate_polygon(a); var o = m.P.size(); var l = Color(sqrt(maxf(S.sun.y, 0.0)), 0.95, 0.4, k / 255.0)
	for p in a: m.P.append(w3(Vector3(p.x, y, p.y))); m.N.append(Vector3.UP); m.C.append(l)
	for i in t: m.I.append(o + i)
func _edge(L, y0, y1, k, m, inside = false):   # upright all along an outline
	var s = 0.0; for i in L.size(): var a = L[i]; var b = L[(i + 1) % L.size()]; s += a[0] * b[1] - b[0] * a[1]
	for i in L.size():
		var a = L[i]; var b = L[(i + 1) % L.size()]; var n = Vector3(b[1] - a[1], 0, a[0] - b[0]).normalized() * (1.0 if s > 0.0 else -1.0) * (-1.0 if inside else 1.0)
		m.quad(w3(Vector3(a[0], y0, a[1])), w3(Vector3(b[0], y0, b[1])), w3(Vector3(b[0], y1, b[1])), w3(Vector3(a[0], y1, a[1])), n.rotated(Vector3.UP, hs.a), k, 0.75 if inside else 1.0)
func _walk(L, step) -> Array:   # points along an outline, step apart: [x, z, outward x, outward z, length of this stretch]
	var out = []; var s = 0.0; for i in L.size(): var a = L[i]; var b = L[(i + 1) % L.size()]; s += a[0] * b[1] - b[0] * a[1]
	for i in L.size():
		var a = Vector2(L[i][0], L[i][1]); var b = Vector2(L[(i + 1) % L.size()][0], L[(i + 1) % L.size()][1]); var l = a.distance_to(b); if l < 0.6: continue
		var n = maxi(1, roundi(l / step)); var v = (b - a) / l; var o = Vector2(v.y, -v.x) * (1.0 if s > 0.0 else -1.0)
		for j in n: var p = a + v * l * (j + 0.5) / n; out.append([p.x, p.y, o.x, o.y, l / n])
	return out
func _ground():
	var f = q.f; var g = geo.get("g", []); var hill = g.is_empty(); var L = g if not hill else geo.o[0]
	if not hill: var m1 = mk(); for p in geo.get("e", []) + (g if f[0] == "" else []): _poly(p, -hz + 0.03, 3, m1); cover = give(m1)   # where steps, walks and porches will come: bare earth
	if f[0] == "" and q.has("up"):
		var m0 = mk(); for p in geo.o[0]: _poly(p, 0.0, pal("pine"), m0); _edge(p, -hz, 0.0, pal("dark"), m0)
		_plank(give(m0, mat.duplicate()), 0.14)
	if f[0] == "": return
	pitd = {"cellar": 2.3, "stone": 0.7, "slab": 0.4, "piers": 0.3, "piles": 1.5, "shaft": 3.4, "poles": 0.0}[f[0]]
	if q.has("sh"): _shafts()
	if not hill and f[0] != "poles":
		var m = mk(); for p in L: _poly(p, -1.0, 3, m); _edge(p, -1.0, 0.0, 3, m, true)
		pit = give(m)
		if shafts.size(): pit.material_override = mat.duplicate(); holed.append(pit.material_override)
	var c = pal(f[1]) if HUE.has(f[1]) else pal({"tufa": "lime", "gold": "stone", "coral": "lime", "clay": "earth"}.get(f[1], "conc")); var o = geo.o[0]; var m2 = mk()
	if f[0] in ["cellar", "stone", "slab"]:
		for p in o: _edge(p, -1.0, 0.0, c, m2); _edge(p.map(func(e): return [e[0] * 0.97, e[1] * 0.97]), -1.0, 0.0, c, m2, true)
		ring = give(m2)
	elif f[0] in ["piers", "piles", "poles"]:
		for p in o:
			for e in _walk(p, 2.4 if f[0] != "piles" else 1.5):
				var a = w3(Vector3(e[0] - e[2] * 0.25, 0, e[1] - e[3] * 0.25)); if f[0] == "piers": m2.box(a + Vector3(0, -0.5, 0), Vector3(0.22, 0, 0), Vector3(0, 0.5, 0), Vector3(0, 0, 0.22), c)
				else: m2.rod(a + Vector3(0, -1, 0), a, 0.14, c, 6)
		ring = give(m2)
	if f[0] in ["cellar", "stone", "slab", "piles"] and not hill:
		var m3 = mk(); for p in L: _poly(p, 0.0, pal("conc") if f[0] == "slab" else pal("pine"), m3)
		_plank(give(m3, mat.duplicate()), 0.3)
	if pitd > 0.6:   # the earth that was dug out waits in a heap
		var m4 = mk(); var rn = RandomNumberGenerator.new(); rn.seed = 4; var R0 = 1.6 + pitd * 0.35; var n = 14
		for i in n:
			for j in 4:
				var pt = func(a, b): var r = R0 * (1.0 - b / 4.0) * (1.0 + 0.16 * sin(a % n * 2.3 + b)); return Vector3(cos(TAU * a / n) * r, (1.0 - pow(r / R0 / 1.2, 1.4)) * R0 * 0.62 if b > 0 else 0.0, sin(TAU * a / n) * r)
				var a = pt.call(i, j); var b = pt.call(i + 1, j); var e = pt.call(i + 1, j + 1); var d2 = pt.call(i, j + 1); var no = (d2 - a).cross(b - a); if no.y < 0.0: no = -no
				m4.quad(a, b, e, d2, no.normalized() if no.length() > 0.0001 else Vector3.UP, 3, 0.9 + 0.1 * rn.randf())
		var x = hs.lot.bb
		for e in q.get("hp", [[x[1] + R0 + 0.4 if kind != "farmh" else x[0] - R0 - 0.4, lerpf(x[2], x[3], 0.35)]]): var h = give(m4); var p = w3(Vector3(e[0], 0, e[1])); h.position = Vector3(p.x, ground(p) - 0.05, p.z); heaps.append(h)
const DEEP = 9.0
func _shafts():   # round shafts side by side: earth at first, then lined with rings of concrete; the ground above is open there
	for s in q.sh:
		var c = Vector3(s[0], 0, s[1]); var n = 32; var N = []; var at = func(i, r, y): return w3(c + Vector3(cos(TAU * i / n) * r, y, sin(TAU * i / n) * r))
		for l in [[s[2], 3], [s[2] - 0.34, 4]]:
			var m = mk(); var b = [0.0, -0.05, -0.14, -0.30, -0.55, -1.0]
			for i in n:
				var no = Vector3(cos(TAU * (i + 0.5) / n), 0, sin(TAU * (i + 0.5) / n)).rotated(Vector3.UP, hs.a)
				for j in 5: m.quad(at.call(i, l[0], b[j + 1]), at.call(i + 1, l[0], b[j + 1]), at.call(i + 1, l[0], b[j]), at.call(i, l[0], b[j]), -no, l[1], [1.0, 0.86, 0.66, 0.44, 0.28][j])
				if l[1] == 3: m.quad(w3(c - Vector3(0, 1, 0)), at.call(i, l[0], -1.0), at.call(i + 1, l[0], -1.0), at.call(i + 1, l[0], -1.0), Vector3.UP, 3, 0.34)
				else: m.quad(at.call(i, l[0], 0.0), at.call(i + 1, l[0], 0.0), at.call(i + 1, s[2] + 0.02, 0.0), at.call(i, s[2] + 0.02, 0.0), Vector3.UP, l[1]); m.quad(at.call(i, s[2] + 0.02, -0.08), at.call(i + 1, s[2] + 0.02, -0.08), at.call(i + 1, s[2] + 0.02, 0.0), at.call(i, s[2] + 0.02, 0.0), no, l[1])
			N.append(give(m))
		var g = w3(c); shafts.append([N[0], N[1], Vector4(g.x, g.z, s[2], 0.0)])
	for n in G.land: if n.get_meta("g").t == "ground": holed.append(n.material_override)
	if cover: cover.material_override = mat.duplicate(); holed.append(cover.material_override)
func _bore(t):
	var L = PackedVector4Array(); L.resize(3)
	for i in shafts.size():
		var s = shafts[i]; var fill = 1.0 - smoothstep(8.2, 9.8, t); var d = DEEP * smoothstep(0.1 + 0.5 * i, 2.5 + 0.5 * i, t) * fill; var a = smoothstep(3.7 + 1.5 * i, 5.1 + 1.5 * i, t); var y = lerpf(-d, 0.24, a) if fill > 0.999 else lerpf(-0.3, 0.24, smoothstep(0.9, 1.0, fill)); var lo = -d + 0.05
		s[0].visible = d > 0.03; s[0].scale.y = maxf(d, 0.02); s[0].position.y = hs.y * (1.0 - s[0].scale.y) - hz + 0.03
		s[1].visible = a > 0.0 and y > lo + 0.1; s[1].scale.y = maxf(y - lo, 0.02); s[1].position.y = hs.y * (1.0 - s[1].scale.y) - hz + 0.03 + y
		L[i] = s[2] if d > 0.03 else Vector4()
	for m in holed: m.set_shader_parameter("pr_", L)
func _plank(n, w):   # a floor that is laid piece by piece
	deck = n; var d = deck.material_override; for i in [["hg", 1], ["rm", -1], ["sf", 2], ["fh", w], ["hf", Vector4(hs.x, hs.z, cos(hs.a), sin(hs.a))], ["bx", parts[0][0].get_shader_parameter("bx")], ["yr", Vector2(0, 100)]]: d.set_shader_parameter(i[0], i[1])
func _scaffold():
	var pole = q.a[0] == "pole"; var k = pal("pine" if pole else "steel"); var bk = pal("dark" if pole else "steel"); var wd = 0.09 if pole else 0.055; var n = 0
	for O in geo.o:
		var y = n * 2.0 - (hz if n == 0 else 0.0); var y1 = n * 2.0 + 2.0; if y1 > float(geo.get("t", [H])[0]) + 1.2 and n > 0: break
		var m = mk(); var per = 0.0; for p in O: for e in _walk(p, 99.0): per += e[4]
		var big = per > 130.0; var i = 0
		for p in O:
			for e in _walk(p, 3.2 if big else 2.3):
				var o = Vector3(e[2], 0, e[3]); var v = Vector3(-e[3], 0, e[2]) * e[4] * 0.5; var c = Vector3(e[0], 0, e[1]) + o * 0.35; var a = c - v; var b = c + v; var w = o * 0.85; i += 1
				for s in [a + w, a] if not big else [a + w]: m.bar(w3(s + Vector3(0, y, 0)), w3(s + Vector3(0, y1 + 0.1, 0)), wd, bk)
				m.bar(w3(a + w + Vector3(0, y1 - 0.12, 0)), w3(b + w + Vector3(0, y1 - 0.12, 0)), wd * 0.8, k); m.bar(w3(a + w + Vector3(0, y1 + 0.9 - 2.0 * float(n == 0 and false), 0)), w3(b + w + Vector3(0, y1 + 0.9, 0)), wd * 0.7, k)
				if i % 3 == 0: m.bar(w3(a + w + Vector3(0, y, 0)), w3(b + w + Vector3(0, y1, 0)), wd * 0.7, k)
				var mid = c + w * 0.5 + Vector3(0, y1 - 0.05, 0); m.box(w3(mid), v.rotated(Vector3.UP, hs.a), Vector3(0, 0.025, 0), (w * 0.5).rotated(Vector3.UP, hs.a), 1)
		levels.append(give(m)); n += 1
func _crane():
	var x = hs.lot.bb; var c = q.c[0]; var m = mk(); var h = maxf(H, 7.0); var p = Vector3(lerpf(x[0], x[1], 0.30), 0, x[2] - 3.4); var j = maxf(x[3] - x[2], (x[1] - x[0]) * 0.75) * 0.62 + 4.0; var yl = pal("yellow"); var dk = pal("dark"); var lat = func(a, b, u, v, n, w, k):
		for s in [u + v, u - v, -u - v, -u + v]: m.bar(a + s, b + s, w, k)
		for i in n: var e = a.lerp(b, float(i) / n); var f = a.lerp(b, float(i + 1) / n); m.bar(e + u + v, f + u - v, w * 0.6, k); m.bar(e - u - v, f - u + v, w * 0.6, k); m.bar(e + u - v, f - u - v, w * 0.6, k); m.bar(e - u + v, f + u + v, w * 0.6, k)
	if q.has("cp"): p = Vector3(q.cp[0], 0, q.cp[1]); j = q.cp[2]
	if c == "tower":   # its foot stands still, the rest turns
		tip = h + 4.5; arm = clampf(j, 10.0, 24.0); lat.call(Vector3(0, 0.4, 0), Vector3(0, tip, 0), Vector3(0.42, 0, 0), Vector3(0, 0, 0.42), int(tip / 1.3), 0.11, yl); m.at(Vector3.ZERO, 2.8, 0.5, 2.8, 4); rail.append(give(m)); m = mk()
		lat.call(Vector3(0, tip + 0.4, 0.4), Vector3(0, tip + 0.4, arm + 0.6), Vector3(0.32, 0, 0), Vector3(0, 0.28, 0), int(arm / 1.4), 0.085, yl); lat.call(Vector3(0, tip + 0.4, -0.4), Vector3(0, tip + 0.4, -4.4), Vector3(0.32, 0, 0), Vector3(0, 0.22, 0), 4, 0.085, yl)
		m.at(Vector3(0, tip - 1.0, -3.8), 1.0, 1.4, 1.2, 4); m.at(Vector3(0.95, tip - 1.4, 0.2), 0.9, 1.3, 1.0, yl); lat.call(Vector3(0, tip + 0.6, 0), Vector3(0, tip + 3.2, 0), Vector3(0.28, 0, 0), Vector3(0, 0, 0.28), 3, 0.085, yl); for z in [arm * 0.5, arm * 0.9, -4.2]: m.bar(Vector3(0, tip + 3.2, 0), Vector3(0, tip + 0.7, z), 0.06, 0)
	elif c in ["wood", "tread"]:   # a timber mast with a long arm; in the old ones people walk in the wheel
		tip = h * 0.92 + 2.6; arm = clampf(j * 0.8, 7.0, 13.0); for a in 4: var d = Vector3(cos(a * PI / 2 + PI / 4), 0, sin(a * PI / 2 + PI / 4)); m.bar(d * 2.3, Vector3(0, tip * 0.45, 0) + d * 0.1, 0.20, dk); m.bar(d * 2.3 + Vector3(0, 0.12, 0), d.rotated(Vector3.UP, PI / 2) * 2.3 + Vector3(0, 0.12, 0), 0.20, dk)
		m.bar(Vector3.ZERO, Vector3(0, tip, 0), 0.34, dk); rail.append(give(m)); m = mk(); var a1 = Vector3(0, tip, arm); m.bar(Vector3(0, tip * 0.62, 0.1), a1, 0.24, dk); m.bar(Vector3(0, tip + 0.2, -1.6), Vector3(0, tip, 0.1), 0.20, dk); m.bar(Vector3(0, tip, 0), a1, 0.16, dk); m.bar(Vector3(0, tip * 0.62, 0.1), Vector3(0, tip + 0.2, -1.6), 0.14, dk)
		var W = mk(); var r = 1.7 if c == "tread" else 0.55; W.ring(Vector3(0.45, 0, 0), Vector3(0, 1, 0), Vector3(0, 0, 1), r - 0.14, r, Vector3(0.06, 0, 0), dk, 24); W.ring(Vector3(-0.45, 0, 0), Vector3(0, 1, 0), Vector3(0, 0, 1), r - 0.14, r, Vector3(0.06, 0, 0), dk, 24)
		for i in 12: var d = Vector3(0, cos(TAU * i / 12), sin(TAU * i / 12)); W.bar(d * (r - 0.1) - Vector3(0.45, 0, 0), d * (r - 0.1) + Vector3(0.45, 0, 0), 0.09, 1); if i % 3 == 0: W.bar(d * r - Vector3(0.45, 0, 0), -d * r - Vector3(0.45, 0, 0), 0.08, dk); W.bar(d * r + Vector3(0.45, 0, 0), -d * r + Vector3(0.45, 0, 0), 0.08, dk)
		var wn = give(W); wn.position = Vector3(1.4, r + 0.35, 0); rail.append(wn)
	elif c == "hoist":   # three poles, a pulley, and hands on the rope
		tip = h + 1.6; arm = clampf(j * 0.5, 4.0, 8.0); p.z = x[2] - 1.6; m.bar(Vector3.ZERO, Vector3(0, tip, arm * 0.55), 0.20, dk); m.bar(Vector3(-2.0, 0, 0.4), Vector3(0, tip, arm * 0.55), 0.17, dk); m.bar(Vector3(2.0, 0, 0.4), Vector3(0, tip, arm * 0.55), 0.17, dk); m.ring(Vector3(0, tip - 0.3, arm * 0.55), Vector3(0, 1, 0), Vector3(0, 0, 1), 0.10, 0.22, Vector3(0.05, 0, 0), 1, 12)
	elif c == "gable": tip = H - 1.6; arm = 1.4; p = Vector3((x[0] + x[1]) * 0.5, 0, x[3] - 1.2)
	crane = give(m); var w = w3(p); var gy = ground(w) if c != "gable" else hs.y
	for n in rail + [crane]: n.position += Vector3(w.x, gy, w.z)
	tip += gy; turn = hs.a; crane.rotation.y = turn; for n in rail: n.rotation.y = hs.a if n == rail[0] else hs.a + 0.5
	if rail.size() > 1: rail[1].position = Vector3(w.x, gy, w.z) + Vector3(1.5, 0.0, 0.0).rotated(Vector3.UP, hs.a) + Vector3(0, rail[1].position.y - gy, 0)
	var k = mk(); k.box(Vector3(0, -0.5, 0), Vector3(0.035, 0, 0), Vector3(0, 0.5, 0), Vector3(0, 0, 0.035), 8); cable = give(k); load_ = give(_thing(q.c[1])); goal = w + Vector3(0, 3, 0); hook = goal
func _thing(n) -> Mk:   # what hangs on the hook, its top at 0
	var m = mk()
	match n:
		"glass": m.box(Vector3(0, -1.6, 0), Vector3(1.3, 0, 0), Vector3(0, 1.2, 0), Vector3(0, 0, 0.03), 12); for s in [-1.3, 1.3]: m.bar(Vector3(s, -2.8, 0), Vector3(s, -0.4, 0), 0.07, 8)
		"panel": for b in [[-1.15, 0.35], [1.15, 0.35]]: m.box(Vector3(b[0], -1.9, 0), Vector3(b[1], 0, 0), Vector3(0, 1.35, 0), Vector3(0, 0, 0.10), 4)
		"beam": m.bar(Vector3(-2.4, -0.9, 0), Vector3(2.4, -0.9, 0), 0.24, 0)
		"timber": for i in 4: m.bar(Vector3(-1.9, -0.9 - 0.2 * (i / 2), 0.2 * (i % 2)), Vector3(1.9, -0.9 - 0.2 * (i / 2), 0.2 * (i % 2)), 0.18, 2)
		"log": m.rod(Vector3(-2.4, -0.9, 0), Vector3(2.4, -0.9, 0), 0.17, 1, 9)
		"stone": m.box(Vector3(0, -1.0, 0), Vector3(0.6, 0, 0), Vector3(0, 0.32, 0), Vector3(0, 0, 0.36), 6 if kind != "castle" else 15)
		"column": m.rod(Vector3(0, -4.6, 0), Vector3(0, -0.5, 0), 0.26, 13, 14, 0.21)
		"bricks": m.box(Vector3(0, -1.2, 0), Vector3(0.5, 0, 0), Vector3(0, 0.36, 0), Vector3(0, 0, 0.42), 5); m.box(Vector3(0, -1.6, 0), Vector3(0.58, 0, 0), Vector3(0, 0.05, 0), Vector3(0, 0, 0.5), 1)
		"bucket": m.rod(Vector3(0, -1.7, 0), Vector3(0, -0.7, 0), 0.30, 0, 12, 0.62)
		"crate": m.box(Vector3(0, -1.0, 0), Vector3(0.55, 0, 0), Vector3(0, 0.45, 0), Vector3(0, 0, 0.45), 1); for s in [-0.4, 0.4]: m.box(Vector3(s, -1.0, 0), Vector3(0.05, 0, 0), Vector3(0, 0.47, 0), Vector3(0, 0, 0.47), 2)
		"ring": m.ring(Vector3(0, -1.6, 0), Vector3(1, 0, 0), Vector3(0, 0, 1), 1.75, 2.05, Vector3(0, 0.6, 0), 4, 28)
		"truss": for l in [[-2.8, -2.0, 2.8, -2.0], [-2.8, -2.0, 0, -0.5], [2.8, -2.0, 0, -0.5], [0, -0.5, 0, -2.0], [-1.4, -1.25, 0, -2.0], [1.4, -1.25, 0, -2.0]]: m.bar(Vector3(l[0], l[1], 0), Vector3(l[2], l[3], 0), 0.11, 1)
	if not m.P.is_empty() and n != "bucket": for s in [-0.5, 0.5]: m.bar(Vector3(s, -0.55 if n != "ring" else -1.0, 0), Vector3.ZERO, 0.03, 8)
	return m
func _stock():   # what the house is made of lies ready in front of it, and dwindles
	var L = q.get("p", []); var x = hs.lot.bb; var w = x[1] - x[0]; var rn = RandomNumberGenerator.new(); rn.seed = 7; var f = 0.0
	for p in geo.o[0]: for e in p: f = maxf(f, e[1])
	for i in L.size():
		var m = mk(); var u = Vector3(1, 0, 0); var z = Vector3(0, 0, 1); var y = Vector3(0, 1, 0)
		match L[i]:
			"lumber", "boards": for j in 5: for k in 6: m.box(Vector3(rn.randf_range(-0.06, 0.06), 0.14 + j * 0.075, -0.40 + k * 0.155), u * 1.7, y * 0.032, z * 0.07, 1)
			"timber": for j in 3: for k in 4 - j: m.box(Vector3(rn.randf_range(-0.1, 0.1), 0.15 + j * 0.27, -0.42 + k * 0.29 + j * 0.14), u * 2.0, y * 0.125, z * 0.125, 2)
			"logs": for j in 3: for k in 4 - j: m.rod(Vector3(-2.1, 0.17 + j * 0.29, -0.52 + k * 0.35 + j * 0.17), Vector3(2.1, 0.17 + j * 0.29, -0.52 + k * 0.35 + j * 0.17), 0.17, 1, 9)
			"poles": for j in 3: for k in 7 - j: m.rod(Vector3(-1.8, 0.07 + j * 0.12, -0.45 + k * 0.145 + j * 0.07), Vector3(1.8, 0.07 + j * 0.12, -0.45 + k * 0.145 + j * 0.07), 0.065, 2, 6)
			"bamboo": for j in 3: for k in 9 - j: m.rod(Vector3(-2.0, 0.06 + j * 0.10, -0.5 + k * 0.125 + j * 0.06), Vector3(2.0, 0.06 + j * 0.10, -0.5 + k * 0.125 + j * 0.06), 0.055, 7, 6)
			"bricks", "adobe", "blocks": for s in [-0.7, 0.7]: for j in 6: m.box(Vector3(s, 0.16 + j * 0.15, 0) + Vector3(rn.randf_range(-0.03, 0.03), 0, 0), u * (0.52 - 0.02 * (j % 2)), y * 0.068, z * (0.44 - 0.02 * ((j + 1) % 2)), {"bricks": 5, "adobe": 9, "blocks": 4}[L[i]])
			"stones": for j in 9: m.box(Vector3(-1.2 + (j % 4) * 0.80 + (j / 4) * 0.36, 0.22 + (j / 4) * 0.42, rn.randf_range(-0.12, 0.12)), (u * 0.36).rotated(y, rn.randf_range(-0.1, 0.1)), y * 0.20, (z * 0.30).rotated(y, rn.randf_range(-0.1, 0.1)), {"calco": 4, "chalet": 15, "lodge": 15, "bohem": 15, "castle": 15, "glas": 15, "chato": 13, "swah": 13}.get(kind, 6))
			"tiles", "slates", "shingles": for s in 3: for j in 5: m.box(Vector3(-0.9 + s * 0.9, 0.10 + j * 0.10, rn.randf_range(-0.03, 0.03)), u * 0.38, y * 0.042, z * 0.34, {"tiles": 9, "slates": 10, "shingles": 1}[L[i]])
			"thatch": for j in 2: for k in 5 - j: m.rod(Vector3(-0.85, 0.24 + j * 0.42, -0.95 + k * 0.48 + j * 0.24), Vector3(0.85, 0.24 + j * 0.42, -0.95 + k * 0.48 + j * 0.24), 0.23, 7, 9, 0.27)
			"steel": for k in 4: for j in 2: var c = Vector3(0, 0.16 + j * 0.30, -0.5 + k * 0.34); m.box(c + y * 0.12, u * 2.2, y * 0.012, z * 0.09, 0); m.box(c - y * 0.12, u * 2.2, y * 0.012, z * 0.09, 0); m.box(c, u * 2.2, y * 0.12, z * 0.010, 0)
			"sheets": for j in 6: m.box(Vector3(rn.randf_range(-0.05, 0.05), 0.12 + j * 0.03, 0), u * 1.2, y * 0.012, z * 0.6, 0)
			"glass": for j in 4: m.box(Vector3(0, 1.0, -0.2 + j * 0.13), u * 1.1, y * 0.85, z * 0.02 + y * 0.0, 12); for s in [-0.9, 0.9]: m.bar(Vector3(s, 0, -0.6), Vector3(s, 1.7, 0.0), 0.08, 1); m.bar(Vector3(s, 0.1, -0.6), Vector3(s, 0.1, 0.5), 0.08, 1)
			"panels": for j in 4: m.box(Vector3(0, 1.30, -0.55 + j * 0.34), u * 1.5, y * 1.2, z * 0.09, 4); m.bar(Vector3(-1.7, 0.1, 0), Vector3(1.7, 0.1, 0), 0.14, 0)
			"sand": for j in 3: m.rod(Vector3(-0.6 + j * 0.6, 0, 0.1 * j), Vector3(-0.6 + j * 0.6, 0.62 - 0.1 * j, 0.1 * j), 0.95 - 0.12 * j, 6, 14, 0.05)
			"turf": for j in 2: for k in 4 - j: m.rod(Vector3(-0.6, 0.18 + j * 0.32, -0.5 + k * 0.36 + j * 0.18), Vector3(0.6, 0.18 + j * 0.32, -0.5 + k * 0.36 + j * 0.18), 0.17, 14, 10)
			"tubs": for s in 3: m.rod(Vector3(-0.8 + s * 0.8, 0, (s % 2) * 0.3), Vector3(-0.8 + s * 0.8, 0.55, (s % 2) * 0.3), 0.27, 2 if q.get("d", true) == false else 0, 12, 0.33); m.rod(Vector3(-0.8 + s * 0.8, 0.50, (s % 2) * 0.3), Vector3(-0.8 + s * 0.8, 0.52, (s % 2) * 0.3), 0.29, 13, 12)
			"columns": for k in 3: m.rod(Vector3(-2.1, 0.3, -0.7 + k * 0.62), Vector3(2.1, 0.3, -0.7 + k * 0.62), 0.27, 13, 14, 0.22)
			"ladder": for s in [-0.24, 0.24]: m.bar(Vector3(s, 0, 0), Vector3(s, 3.4, -1.0), 0.07, 1); for j in 10: m.bar(Vector3(-0.24, 0.3 + j * 0.32, -0.09 - j * 0.094), Vector3(0.24, 0.3 + j * 0.32, -0.09 - j * 0.094), 0.05, 1)
			_: pass
		var n = Node3D.new(); add_child(n)
		if L[i] in ["saw", "mixer"] and S.M.assets.has({"saw": "ws_saw2", "mixer": "rd_mix"}[L[i]]): S._piece(n, {"saw": "ws_saw2", "mixer": "rd_mix"}[L[i]], null if L[i] == "saw" else "#e9a820", {}, false)
		elif m.P.size(): var a = MeshInstance3D.new(); a.mesh = m.mesh(); a.material_override = mat; n.add_child(a)
		var c = Vector3(lerpf(x[0] + minf(1.8, w * 0.2), x[1] - minf(1.8, w * 0.2), (i + 0.5) / L.size()), 0, minf(maxf(x[3], f) + 2.3, x[3] + 2.3)); var g = w3(c); n.position = Vector3(g.x, ground(g) + 0.02, g.z); n.rotation.y = hs.a + rn.randf_range(-0.25, 0.25); stock.append([n, L[i]])
func _struts(nodes):   # the dome's skeleton: every edge of its triangles
	var got = {}; var m = mk()
	for n in nodes:
		var e = n.get_meta("g"); if e.t != "plane": continue
		var a = n.mesh.surface_get_arrays(0); var V = a[Mesh.ARRAY_VERTEX]; var I = a[Mesh.ARRAY_INDEX]
		for i in range(0, I.size(), 3):
			var p = [V[I[i]], V[I[i + 1]], V[I[i + 2]]]; var no = (p[1] - p[0]).cross(p[2] - p[0]); if no.length() < 0.4 or absf(no.normalized().y) > 0.985: continue
			for j in 3:
				var u = p[j]; var v = p[(j + 1) % 3]; if u.distance_to(v) < 0.7 or minf(u.y, v.y) < hs.y - 0.6: continue
				var k = (((u + v) * 5.0).round()); if got.has(k): continue
				got[k] = true; if got.size() < 900: m.bar(u, v, 0.10, 1)
	strut = give(m, mat.duplicate()); var d = strut.material_override; for i in [["hg", 1], ["rm", -1], ["sf", 5], ["fh", 1.0], ["hf", Vector4(hs.x, hs.z, cos(hs.a), sin(hs.a))], ["yr", Vector2(hs.y - 0.3, hs.y + geo.get("t", [0, 0, H])[2])]]: d.set_shader_parameter(i[0], i[1])
func _ropes():   # the canvas hangs on poles, held by ropes
	var m = mk(); var t = float(geo.get("t", [0, 0, 5.0])[2])
	for p in geo.o[0]:
		for e in _walk(p, 2.6): var a = w3(Vector3(e[0], 1.9, e[1])); var b = w3(Vector3(e[0] + e[2] * 1.9, 0, e[1] + e[3] * 1.9)); b.y = ground(b); m.bar(a, b, 0.035, 7); m.rod(b, b + Vector3(0, 0.3, 0), 0.03, 2, 5); m.rod(w3(Vector3(e[0], 0, e[1])), a, 0.05, 1, 7)
	ropes = give(m)
func near(t) -> Array:   # where work goes on just now: the outline and how high
	var L = q.get("w", ["", "", 0.6, 3.0, 2.8, 6.4]); var a = float(L[2]); var b = float(L[3]); var h = H * 0.8; var y = clampf(inverse_lerp(a, b, t), 0.0, 1.0) if L[0] != "" and t < float(L[4]) else clampf(inverse_lerp(float(L[4]), float(L[5]), t), 0.0, 1.0)
	return [geo.o[clampi(int(y * geo.o.size()), 0, geo.o.size() - 1)], y * float(geo.get("t", [h])[0])]
func pose(t, dt):
	for p in parts: var L = p[1]; p[0].set_shader_parameter("ra", clampf(inverse_lerp(L[2], L[3], t), 0.0, 1.0) * 1.02 - 0.005 if L[0] != "" and L[3] > L[2] else -1.0); p[0].set_shader_parameter("fi", clampf(inverse_lerp(L[4], L[5], t), 0.0, 1.0) * 1.03 - 0.005 if t < L[5] else 9.0)
	for n in odd: n[0].visible = t > n[1]
	for n in whole: n.visible = false
	if lifts.size():
		for l in lifts:   # it swings in high up from the front, then sinks to its place
			var b = l.b; var u = clampf(inverse_lerp(l.t0, l.t1, t), 0.0, 1.0); var far = 1.0 - smoothstep(0.10, 0.62, u); var h = 5.0 * (1.0 - smoothstep(0.60, 1.0, u)) + 1.5 * sin(PI * minf(u * 1.6, 1.0)); l.on = t >= l.t0 and u < 1.0 and b.size() < 9
			if b.size() > 8: h = 0.0; far = 0.0
			var v = Vector3(0, h, (hs.lot.bb[3] - b[4] + 5.5) * far); l.at = w3(Vector3((b[0] + b[1]) * 0.5, b[3], (b[4] + b[5]) * 0.5) + v) + Vector3(0, 1.4, 0); v = v.rotated(Vector3.UP, hs.a)
			for n in l.n: n.position = v; n.visible = t >= l.t0 and t > 0.3
	for n in panes: n.visible = t > float(q.get("g", minf(q.get("t", [0, 6.3])[1], T - 3.2)))
	if q.has("up"): var u = smoothstep(q.up[0], q.up[1], t); for p in parts: p[0].set_shader_parameter("sq", lerpf(0.10, 1.0, u + 0.04 * sin(u * PI * 3.0)) if t < q.up[1] else 1.0)
	var f = q.get("f", [""])[0]; var sh = f == "shaft"; var t1 = (1.3 if pitd < 1.0 else 1.9) if not sh else 3.2; var d = pitd * smoothstep(0.0, t1, t)
	if pit: pit.visible = t > 0.0; pit.scale.y = maxf(d, 0.02); if sh: pit.scale.y = maxf(d * (1.0 - smoothstep(8.2, 9.8, t)), 0.02)
	if pit: pit.position.y = hs.y * (1.0 - pit.scale.y) - hz + 0.03
	if cover: cover.visible = t > 0.0
	if ring:
		var a = smoothstep(t1 * 0.55, t1 + 0.7, t); var lo = -hz - pitd * 0.98 if f != "poles" else -hz - 0.3; var hi = lerpf(lo, 0.0, a); ring.visible = a > 0.0 and t < T - 2.0; ring.scale.y = maxf(hi - lo, 0.02); ring.position.y = hs.y * (1.0 - ring.scale.y) + hi
		if f == "piles": var k = lerpf(3.4, 0.0, a); ring.scale.y = 3.0; ring.position.y = hs.y * (1.0 - 3.0) - 0.15 + k + 0.25 * absf(sin(t * 9.0)) * signf(1.0 - a)
	if deck: deck.visible = (t > t1 + 0.2 or (q.has("up") and t > 0.4)) and t < T - 1.0; deck.material_override.set_shader_parameter("fi", clampf((t - t1 - 0.3) / 0.9, 0.0, 1.03) if not q.has("up") else clampf((t - 0.4) / 1.8, 0.0, 1.03)); deck.position.y = -0.06 if hz > 0.1 else 0.03
	for h in heaps: var k = smoothstep(0.1, t1, t) * (1.0 - smoothstep(T - 4.6, T - 3.2, t) if shafts.is_empty() else 1.0 - 0.94 * smoothstep(8.2, 9.9, t)) * (1.0 if shafts.is_empty() or t < 10.4 else 0.0); h.visible = k > 0.02; h.scale = Vector3.ONE * maxf(pow(k, 0.4), 0.02)
	if shafts.size(): _bore(t)
	if strut: strut.visible = t > q.strut[0] and t < q.w[5]; strut.material_override.set_shader_parameter("fi", clampf(inverse_lerp(q.strut[0], q.strut[1], t), 0.0, 1.03))
	if ropes: var u = smoothstep(2.4, 4.4, t); ropes.visible = u > 0.0 and t < T - 2.6; ropes.scale.y = maxf(u, 0.02); ropes.position.y = hs.y * (1.0 - ropes.scale.y)
	if q.has("a"): var a = q.a; var n = levels.size(); for i in n: levels[i].visible = t > lerpf(a[1], a[2], float(i) / maxf(n - 1, 1)) and t < lerpf(a[4], a[3], float(i) / maxf(n - 1, 1))
	var use = smoothstep(2.0, T - 4.5, t); for i in stock.size(): var n = stock[i]; var a = smoothstep(0.2 + 0.2 * i, 0.6 + 0.2 * i, t); n[0].visible = a > 0.0 and t < T - 3.6 - 0.15 * i; n[0].scale = Vector3(1, maxf(a * (1.0 - 0.75 * use) if not n[1] in ["saw", "mixer", "ladder", "tubs", "glass", "panels"] else a, 0.05), 1)
	if crane: _swing(t, dt)
func _swing(t, dt):
	var a = smoothstep(q.c[2] - 1.6, q.c[2] - 0.8, t) * (1.0 - smoothstep(q.c[3] + 0.3, q.c[3] + 1.1, t)); var c = q.c[0]; var o = crane.position; for n in rail + [crane]: n.visible = a > 0.01; n.scale = Vector3(1, maxf(a, 0.02), 1)
	if rail.size() > 1: rail[1].rotation = Vector3(t * (1.6 if c == "tread" else 5.0), hs.a, 0); rail[1].scale = Vector3.ONE
	cable.visible = a > 0.99 and t > q.c[2]; load_.visible = cable.visible and t < q.c[3]; if not cable.visible: return
	var per = 1.5 if c in ["tower", "wood"] else 2.1; var x = (t - q.c[2]) / per; var i = int(x); var u = x - i; var lift = null
	for l in lifts: if l.on: lift = l
	if i != nload:   # the next load: from the stock to where it is needed
		nload = i; var s = stock[i % stock.size()][0].position if stock.size() else o; from = s + Vector3(0, 1.4, 0); var N = near(t); var L = []; for p in N[0]: L.append_array(_walk(p, 2.4))
		var e = L[(i * 7 + 3) % L.size()] if L.size() else [0, 0, 0, 0, 1]; goal = w3(Vector3(e[0], maxf(N[1], 0.0) + 1.6, e[1])); if q.c[1] == "ring": var sx = q.sh[i % q.sh.size()]; goal = w3(Vector3(sx[0], -3.6, sx[1])); from.y += 1.0; load_.scale = Vector3((sx[2] - 0.35) / 2.05, 1.5, (sx[2] - 0.35) / 2.05)
	var h = from.lerp(goal, smoothstep(0.25, 0.75, u)); var hi = maxf(from.y, goal.y) + 2.4; h.y = lerpf(lerpf(from.y, hi, smoothstep(0.0, 0.3, u)), goal.y, smoothstep(0.7, 1.0, u)) if u > 0.5 else lerpf(from.y, hi, smoothstep(0.0, 0.3, u))
	if lift: h = lift.at; load_.visible = false
	if c == "gable": h = crane.position + Vector3(0, 0, 1.6).rotated(Vector3.UP, hs.a); h.y = lerpf(hs.y + 1.4, tip - 0.8, smoothstep(0.05, 0.85, u))
	h.y = minf(h.y, tip - 0.5); var v = Vector2(h.x - o.x, h.z - o.z); var r = clampf(v.length(), 1.5, arm) if c != "gable" else v.length(); var an = atan2(v.x, v.y); turn = lerp_angle(turn, an, 1.0 - exp(-dt * 7.0)) if dt > 0.0 else an
	if c != "hoist" and c != "gable": crane.rotation.y = turn; r = r if c == "tower" else arm; hook = o + Vector3(sin(turn) * r, 0, cos(turn) * r); hook.y = h.y
	elif c == "hoist": hook = o + Vector3(0, 0, arm * 0.55).rotated(Vector3.UP, hs.a); hook.y = h.y
	else: hook = h
	cable.position = Vector3(hook.x, tip - (0.0 if c != "gable" else -0.2), hook.z); cable.scale.y = maxf(cable.position.y - hook.y, 0.05); load_.position = hook; load_.rotation.y = turn + PI * 0.5 + 0.2 * sin(t * 1.7)
static func line(w, t) -> Array:   # the words that belong to this moment
	var L = w.get("s", []); var i = -1; for j in L.size(): if t >= L[j][0]: i = j
	return [i, L[i]] if i >= 0 else [-1, null]
