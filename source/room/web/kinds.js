/* how the things menu is laid out: departments, their categories, and the sub-headings inside a category.
   A thing stands under one sub-heading only: the first whose words are in its name, otherwise the first whose words are in its search words. */
'use strict';
const KINDS=(()=>{
const D=[
 ['Furniture',['Seating','Tables','Storage','Beds']],
 ['Lights',['Lamps']],
 ['Rugs and linens',['Rugs','Soft things']],
 ['Kitchen and food',['Kitchen','Dishes','Food']],
 ['Bath and personal care',['Bathroom','Personal care']],
 ['Clothes',['Clothes']],
 ['Decorations',['Wall art','Art','Little things','Plants']],
 ['Everyday things',['Stuff','Organizers','Electronics','Music']],
 ['Hobbies and play',['Kids','Workshop','Art studio','Gym']],
 ['Doors and heating',['Doors','Heating and cooling']],
 ['Outdoors',['Garden','Water','Fences','Outdoor lights','Outdoors','Driveway','Roof','Outdoor sports','Play','Tools']],
 ['Cars and bikes',['Cars','Trucks and buses','Motorcycles']],
 ['Holidays and traditions',['Holidays','Traditions']]];
const T={
Holidays:{},Traditions:{},   // their sub-headings are the holidays themselves (feast.js)
Seating:{
 'Outdoor seats':['patio|porch|outdoor|lawn|garden|adirondack|pool lounger|camp chair|hammock|tire swing|veranda',''],
 'Built for hanging':['swing|hanging',''],
 'Settles and settees':['settle|settee|banquette|banquettes|bentwood settee',''],
 'Loveseats':['loveseat|two-seat|two seats|small buttoned sofa|small low divan',''],
 'Daybeds and fainting couches':['daybed|divan|fainting|chaise|grecian couch|opens into a bed',''],
 'Sofas':['sofa|couch|sectional','sofa|couch'],
 'Office and school chairs':['office|desk chair|gaming|school chair|teacher’s chair|pupil’s desk','office|gaming'],
 'Bar and counter stools':['bar stool|counter stool|tall drum stool|bar with|tall .*stool','bar|counter'],
 'Stools and footstools':['stool|footstool|ottoman|pouf|hassock','stool|pouf|ottoman|footstool'],
 'Benches and window seats':['bench|pew|window seat|corner bench','bench|pew'],
 'Rocking chairs':['rocker|rocking',''],
 'Dining chairs':['dining|ladder-back|windsor|café chair|cafe chair|side chair|rope seat|cane|kitchen chair|balloon|sabre|cord-seat|bent-back|folding chair|painted chair|chair with a heart|board chair','dining|kitchen'],
 'Armchairs':['armchair|recliner|reclining|lounge|wingback|club|throne|egg|swivel|sling|bucket|tub chair|roll cushion|legless|chair of','armchair|accent|reading|lounge'],
 'Floor cushions and bean bags':['cushion|bean bag|floor pillow|pillow','floor'],
 'Parlor and easy chairs':['chair|seat','chair']},
Tables:{
 'Desks':['desk|secretary|writing','desk|writing'],
 'Dressing tables':['vanity|dressing table|dressing',''],
 'Coffee tables':['coffee','coffee'],
 'Night tables':['nightstand|night table|night stand|bedside|night','nightstand|bedside'],
 'Hall and console tables':['console|entry|hall|pier table|bracket','console|entry'],
 'Outdoor tables':['picnic|outdoor|patio|bistro|garden','patio|outdoor'],
 'Dining tables':['dining|banquet|refectory|farmhouse table|breakfast|trestle|long table|kitchen table|drop-leaf|claw-foot|eating|round table|great round|chrome table|machine legs','dining|kitchen'],
 'Plant stands and pedestals':['plant stand|pedestal|plinth|stand','plant'],
 'Side tables':['side|end table|nesting|tray|taboret|candle stand|parlor|lamp table|little|small|round|eight-sided','side|end|accent'],
 'Work and game tables':['work|sewing|card|game|barrel|drum|library|lyre','work|craft|game|library']},
Storage:{
 'Made to measure':['made-to-measure',''],
 'Media stands':['tv|media|credenza','tv|media'],
 'Bookcases':['bookcase|library|bookshelf','bookcase|books|bookshelf'],
 'Wall shelves':['floating|wall shelf|ledge|shelf on|plate rack|peg rail|hook rail|wall shelves|skateboard shelf|wall pockets',''],
 'Shelves':['shelf|shelves|shelving|cube|divider|whatnot|wall unit|tower','shelf|shelves|shelving'],
 'Dressers':['dresser|drawers|six-over|chest of drawers|tall chest|dressing chest','dresser|drawers|bureau'],
 'Wardrobes and closets':['wardrobe|armoire|closet|clothes rail|garment rack|lockers|locker','wardrobe|closet|armoire'],
 'Nightstands':['nightstand|night table|night',''],
 'Sideboards and buffets':['sideboard|buffet|court cupboard','sideboard|buffet'],
 'China and display cabinets':['china|curio|hutch|display|glass-door','china|curio|display'],
 'Cabinets and cupboards':['cabinet|cupboard|secretary|pie safe|icebox','cabinet|cupboard'],
 'Coats, shoes and umbrellas':['coat|hall tree|hall stand|umbrella|shoe|hat pegs|hooks|cubbies|settle|cloakroom','coat|shoe|umbrella|entry'],
 'Chests and trunks':['trunk|chest|coffer|suitcase|footlocker','trunk|chest'],
 'Folding screens':['screen',''],
 'Baskets, bins and crates':['basket|bin|crate|box|can|hoop|net|ladder|magazine|rack|tray|cart','basket|bin|crate|box|rack|ladder|cart'],
 'Fireplaces':['fireplace','']},
Beds:{
 'Bunk and loft beds':['bunk|loft|pod','bunk|loft'],
 'For babies and children':['crib|cradle|child|nursery','crib|baby|nursery|kids'],
 'Daybeds':['daybed|day bed|divan|sofa bed','daybed'],
 'Four-poster and canopy beds':['canopy|four-poster|poster|crown','canopy|poster'],
 'Floor beds and mats':['mat|folded bedding|platform|low bed|floor','futon|platform'],
 'Narrow beds':['single|twin|narrow|for one','twin|single'],
 'Wide beds':['bed','bed']},
Lamps:{
 'Colored and fun lights':['led|neon|lava|blob|moon|mirror ball|fountain of light|floating wax|glowing mushroom|robot',''],
 'String lights':['string|strand',''],
 'Ceiling fans':['fan',''],
 'Chandeliers':['chandelier|candle ring|gasolier|ring of|wheel of|ring lamp|art-glass lantern|crystal|candle wheel','chandelier'],
 'Wall lights':['sconce|wall|bracket|picture light|on an arm|arm with','sconce|wall'],
 'Close to the ceiling':['flush|ceiling light|close to the ceiling|bulkhead|looks like the sky|recessed|track|linear|spotlights','flush'],
 'Floor lamps':['floor|standing|tripod|pole lamp|torch|arc lamp|uplight|candelabra','floor'],
 'Outdoor lights':['fire pit|patio|barn|porch|lights on poles',''],
 'Candles and lanterns':['candle|candles|lantern|candlestick|candlesticks|tea lights|oil lamp','candle|lantern'],
 'Hanging lights':['pendant|hanging|swag|globes|globe|drum|cluster|bell|jars|colander|pulley|tulips|kettle|ball on','pendant|hanging'],
 'Table and desk lamps':['table|desk|reading|lamp|bottle|banker|glass lamp','table|desk|bedside|lamp']},
Rugs:{
 'Door mats and bath mats':['mat|doormat',''],
 'Runners':['runner|run',''],
 'Round and oval':['round|oval|circle|medallion round|sun rug|tree rings','round|circle|oval'],
 'Persian and star patterns':['persian|star|garden|paisley|compass|palmettes','persian|turkish'],
 'Flowers and leaves':['flower|flowers|flowered|rose|roses|leaf|leaves|bouquet|garland|wreath|magnolia|sunflowers|poppies|vine|grass|basket','floral|flowers'],
 'Stripes and checks':['stripe|striped|stripes|check|checks|checkered|checkerboard|rag','striped|check'],
 'Shapes and patterns':['geometric|square|squares|diamond|diamonds|zigzag|zigzags|fan|arcs|circles|rainbow|confetti|collage|rings|waves|shapes|dragon|lines|colored','geometric|trellis|diamond|deco'],
 'Plain and soft':['shag|wool|jute|bordered|plain|braided|woven|jeans|edge','shag|plain|natural']},
'Soft things':{
 'Curtains and blinds':['curtain|curtains|blind|blinds|shade|shutters|drapes|valance',''],
 'Pillows':['pillow|pillows|cushion',''],
 'Bed linen':['sheet|sheets|duvet|comforter|quilt|quilts|bedspread|coverlet|pillowcase|bed skirt',''],
 'Blankets and throws':['blanket|throw|afghan',''],
 'Table linen':['tablecloth|napkin|napkins|placemat|table runner|dish towel|apron',''],
 'Towels and bath linen':['towel|towels|robe|washcloth|bath mat|shower curtain','']},
Kitchen:{
 'Refrigerators and freezers':['refrigerator|fridge|icebox|freezer','fridge|refrigerator'],
 'Range hoods':['hood',''],
 'Stoves and ovens':['range|stove|cookstove|oven|cooktop|hearth|pizza oven|burner|burners','stove|oven|range'],
 'Dishwashers':['dishwasher',''],
 'Sinks':['sink','sink'],
 'Islands and work tables':['island|work table|butcher','island'],
 'Wall cabinets':['wall cabinet|wall cupboard|kitchen shelf|cup rail|cup-rail|wide wall|glass-door wall|upper','upper'],
 'Pantry and dish cupboards':['pantry|hoosier|dresser|cupboard|vitrine','pantry'],
 'Drawer cabinets':['drawer|drawers',''],
 'Base cabinets':['base cabinet|cabinet|counter|doors','base'],
 'Coffee, tea and juice':['coffee|espresso|kettle|teakettle|percolator|tea|juicer|grinder|pulper|roaster','coffee|tea'],
 'Small machines':['toaster|mixer|blender|fryer|cooker|processor|waffle|bread machine|ice cream|dehydrator|popcorn|pasta machine|rice|sous|bath cooker|maker','appliance'],
 'Pots, pans and tools':['pot|pots|pans|pan|skillet|knives|spoons|crock|cookbook','cooking|pans'],
 'Racks, jars and bins':['rack|jars|bread box|canisters|trash|compost|paper|tray|towel|spice|jar|press|scale','storage|rack|jars']},
Dishes:{
 'Tea and coffee':['tea|teapot|teacup|coffee|kettle|mug|mugs|moka','tea|coffee'],
 'Baking':['baking|cake stand|cookie|cookies|rolling|muffin|muffins|bread|loaf|dough|cutters','baking'],
 'Pots and pans':['pot|pan|stockpot|wok|griddle|stove','pan|pot|cooking'],
 'Glasses and goblets':['glass|goblet|goblets|glasses','glass'],
 'Plates and bowls':['plate|plates|bowl|bowls|place setting|saucer','plate|bowl'],
 'Kitchen tools':['board|knife|knives|scale|measuring|mortar|spoon|spoons|utensil|colander|spinner|slicer|crock|tools|silverware|whisk|grater','tool|utensil'],
 'Jugs, canisters and trays':['jug|pitcher|canister|tray|jar|box|bag|oils|chest','']},
Food:{
 'Fruit':['apple|lemon|lime|kiwi|bananas|lychee|pear|pomegranate|strawberries|blueberries|grapes|watermelon|orange|peach|pineapple|avocado','fruit'],
 'Vegetables':['potato|potatoes|onion|pepper|carrots|broccoli|lettuce|cucumbers|corn|tomatoes|ginger|squash|squashes|beans in','vegetable|vegetables'],
 'Bread and bagels':['bread|bagel|bagels|roll|croissant|pretzels','bread|bakery'],
 'Cakes and sweets':['cake|donuts|donut|cupcakes|cookies|cookie|candy|ice cream|strudel|fritters|cheesecake|pie|crescents|chocolate|dates','dessert|sweet|sweets'],
 'Drinks':['water|juice|milk|cola|soda|lemonade|cocoa|coffee|egg cream|smoothie|tea','drink'],
 'Dairy and eggs':['butter|cheese|yogurt|eggs','dairy'],
 'Cooked dishes':['pizza|salad|gumbo|tacos|toast|fondue|couscous|leftovers|crawfish|mac','meal|dinner'],
 'Jars, sauces and spices':['jar|jars|ketchup|mustard|mayonnaise|sauce|syrup|oil|honey|jam|peanut|pickles|spices|olives','condiment|sauce'],
 'Pantry boxes and cans':['box|can|cans|canned|bag|bags|bars|mix|chips|granola|crackers|sacks|frozen|carton','pantry|snack|frozen']},
Bathroom:{
 'Toilet paper and holders':['toilet paper|paper stand|roll|rolls|cardboard tube|canister','tp'],
 'Toilets':['toilet',''],
 'Showers':['shower|shower dispenser',''],
 'Bathtubs':['bathtub|tub|bath with|round-end bath|paneled bath|bath','bathtub'],
 'Mirrors and medicine cabinets':['mirror|medicine cabinet',''],
 'Sinks and washstands':['sink|sinks|washstand|vanity|basin|wash stand|bowl wash','sink|vanity'],
 'Laundry':['washing|dryer|laundry|ironing|iron|hamper|drying','laundry'],
 'Towels, racks and dispensers':['towel|dispenser|horse|ladder|paper|cup|bar|soap|tissue|rack','towel|soap'],
 'Beauty and care':['','beauty|hair|makeup|nail']},
'Personal care':{
 'Hair':['hair|shampoo|conditioner|comb|combs|brush set|curling|curlers|curl|wig|braiding|pomade|bonnet|barrettes|clips',''],
 'Beard and shaving':['beard|shaving|razor|razors|shave|mustache|aftershave|clippers',''],
 'Face and skin':['face|facial|mask|serum|moisturizer|cream|sunscreen|cleanser|lotion|skin|roller|cotton|jade|lip balm',''],
 'Makeup':['makeup|lipstick|lipsticks|eyeshadow|mascara|blush|foundation|brushes|powder|eyeliner|palette',''],
 'Nails':['nail|nails|manicure|pedicure|polish',''],
 'Teeth':['toothbrushes|tooth|toothbrush|toothpaste|floss|mouthwash',''],
 'Soap and bath':['soap|bubble|bath|sponge|loofah|salts|bombs|shower|body wash',''],
 'Scent and deodorant':['perfume|cologne|deodorant|scent|eau',''],
 'Everyday basics':['travel kit|hand mirror|period|pads|tampons|tissue|tissues|cotton|swabs|tweezers|kit|contact|glasses|first aid|bandages|scale|jewelry|ring','']},
Clothes:{
 'Closet furniture':['closet|rack|rod|valet stand|shoe wall|shoe tower|shoe boxes|hat shelf|hat stand|shoe rack|closet island|jewelry cabinet|three-way mirror|dress form|suit form|garment bag|clothes steamer|lint roller and clothes brush|shoe care box|mannequin',''],
 'Hangers':['hanger|hangers',''],
 'Shoes and boots':['shoe|shoes|sneaker|sneakers|boot|boots|heels|sandals|loafers|oxfords|slippers|flip-flops|clogs|pumps|flats|espadrilles|high-tops|brogues|mules|slides|platforms|cleats',''],
 'Ties, belts, scarves and gloves':['ties|bow ties|belt, rolled up|scarf|scarves|gloves|pocket squares|suspenders|cufflinks|shawl|mittens|cummerbund',''],
 'Suits and tuxedos':['suit|suits|tuxedo|three-piece|waistcoat|vest|tailcoat|dinner jacket|pantsuit',''],
 'Gowns':['gown|gowns|ball gown|evening',''],
 'Dresses and jumpsuits':['dress|sundress|jumpsuit|romper|caftan',''],
 'Costumes':['tiara|costume|cape|crown|royal|robe of|wizard|astronaut|pirate|superhero|knight|dragon|fairy',''],
 'Jackets and coats':['coat|overcoat|jacket|blazer|parka|raincoat|trench|bomber|puffer|poncho|windbreaker|peacoat|anorak|shacket',''],
 'Hats and caps':['hat|cap|beanie|fedora|homburg|bowler|panama|beret|bucket hat|visor|headband|trilby|boater|cloche|fascinator|durag|bandana|turban|headwrap|snapback|flat cap|newsboy|stetson',''],
 'Shirts and tops':['shirt|t-shirts|tunic|t-shirt|tee|blouse|polo|tank|top|henley|flannel|jersey|button-down|tees|camisole',''],
 'Sweaters and hoodies':['sweater|sweaters|hoodie|cardigan|sweatshirt|pullover|turtleneck|fleece|knit',''],
 'Underwear, socks and sleepwear':['underwear|boxer|bathrobe|socks|pajamas|pajama|robe|bra|boxers|briefs|tights|nightgown|slip|undershirt|swim|swimsuit|trunks|bikini',''],
 'Pants, shorts and skirts':['pants|trousers|jeans|shorts|skirt|leggings|chinos|joggers|overalls|cargo|sweatpants|khakis|corduroys|tracksuit',''],
 'Bags and jewelry':['bag|purse|bracelets|handbag|clutch|tote|backpack|chain|chains|necklace|earrings|watch|sunglasses|bracelet|pearls|umbrella|wallet|jewelry','']},
'Wall art':{
 'Mirrors':['mirror','mirror'],
 'Clocks':['clock','clock'],
 'Hooks, rails and shelves':['hook|hooks|rail|pegs|shelf|rack|holders|coat','hooks|shelf'],
 'Tapestries and weavings':['tapestry|hanging|weaving|macramé|sampler|banner|flags|embroidered|carpet|woven|string-art|quilt|paper cut','tapestry|macrame|textile'],
 'Maps, charts and photos':['map|chart|photo|photos|photograph|machine drawing|silhouettes|certificate|chalkboard|diagram','map|photo'],
 'Plates, tiles and panels':['plate|plates|tile|tiles|panel|glass|enamel|niches|tiles','tile|plates|panel'],
 'Pictures and posters':['painting|print|poster|picture|pictures|frame|framed|scroll|etching|drawing|abstract|color block|gallery|landscape','picture|painting|print|poster'],
 'Carvings and objects on the wall':['','']},
Art:{'Paintings':['','painting|canvas|portrait|print'],'Sculpture and old objects':['','']},
'Little things':{
 'Small model houses':['scale model',''],
 'Clocks':['clock|hourglass','clock'],
 'Books and papers':['book|books|encyclopedias|logbook|sketchbook|album|maps','book|books'],
 'Vases and jars':['vase|vases|jar|jars|urn|urns|jug|amphora|crock|bucket','vase|jar'],
 'Flowers and feathers':['flowers|roses|magnolias|branch|feathers|fern|grapes','flowers'],
 'Bowls, boxes and trays':['bowl|box|boxes|basket|tray|casket|shaker|tea|goblet|mugs|chest','bowl|box|tray'],
 'Candles and fire tools':['candle|candlestick|candlesticks|andirons|fire|coal','candle'],
 'Picture frames':['frame|photo','frame'],
 'Radios, telephones and machines':['radio|telephone|gramophone|typewriter|console|fan|walkie-talkies|camera|telegraph|seltzer|speaker','radio|phone'],
 'Statues and figures':['statue|bust|elephant|whale|cat|gazelle|gnome|dragon|squirrel|gull|robot|dog|terrier|toy|rock with|horse|dolls|plush','statue|figurine|animal|sculpture'],
 'Science and travel':['telescope|globe|microscope|magnifying|compass|sextant|spyglass|field glasses|armillary|planets|binoculars|ship|capsule|flyer|dhow|boat|sled','science|travel|ship'],
 'Games and hobbies':['chess|ball|backgammon|board|cards|skates|blocks|metronome|cloths|wool','game'],
 'Curiosities':['','']},
Plants:{
 'Trees for indoors':['tree|palm|fig|topiary','tree'],
 'Hanging and climbing':['hanging|ivy|climbing|trellis|pothos|bougainvillea|wall planter|vine','hanging'],
 'Cactus and succulents':['cactus|cacti|succulent|aloe|agave|saguaro|prickly|desert','cactus|succulent'],
 'Flowers':['flower|flowers|tulips|roses|sunflowers|lilies|orchid|daisies|lavender|hydrangeas|geraniums|periwinkle|plum|dogwood','flower|flowers'],
 'Window and flower boxes':['box|bed|planter',''],
 'Herbs and food':['herb|herbs|orange|lemon|olive|pomegranate','herb'],
 'Leafy plants':['','']},
Stuff:{
 'Clothes and shoes':['shirt|shirts|jeans|sweater|coat|hat|boots|gloves|sneakers|dress|cap','clothes'],
 'Bags':['bag|tote|backpack|handbag|cooler','bag'],
 'Towels':['towel|towels',''],
 'Desk and school':['notebooks|notebook|pads|pencils|clipboard|stapler|desk|tape|postcards|glasses|cards|leather notebook','desk|office|school'],
 'Cleaning':['cleaning|cleaner|broom|dustpan|bucket|lotion|watering','cleaning'],
 'Sports':['ball|baseball|football|bat|skateboard|surfboard|basketball|cornhole|binoculars','sport|sports'],
 'Bottles and gadgets':['bottle|flask|watch|headphones|cassette','electronics|drink'],
 'For the yard':['umbrella|grill|pergola|hot tub|bird bath','patio']},
Organizers:{
 'Boards for the wall':['pegboard|board|whiteboard|calendar|cork',''],
 'Drawer organizers':['drawer|divider|dividers|tray|insert',''],
 'Bins and baskets':['bin|bins|basket|box|boxes|crate|tub|toolbox|under-bed',''],
 'Closet and shoes':['shoe|closet|hanging|hook|hooks|garment|hanger|vacuum',''],
 'Kitchen and jars':['jar|jars|can|lazy|spice|pan|lid|pantry|turntable|riser|wrap',''],
 'Desk and papers':['file|files|paper|magazine|desk|letter|cable|pencil',''],
 'Racks and carts':['rack|cart|shelf|shelves|stand|tower|caddy','']},
Electronics:{
 'TVs and screens':['tv|television|projector|screen','tv'],
 'Computers':['computer|laptop|monitor|keyboard|tablet|mouse|printer|router|desktop','computer'],
 'Games':['game|arcade|controller|console|pinball|joystick','game|games'],
 'Phones':['phone|telephone','phone'],
 'Sound':['speaker|radio|soundbar|headphones|stereo|music|cassette|amplifier','speaker|sound|music'],
 'Around the house':['','']},
Music:{
 'Pianos and organs':['baby grand|piano|keyboard|organ|harpsichord|spinet|celesta',''],
 'Violins, cellos and harps':['violin|viola|cello|harp|lute|fiddle|standing bass|zither',''],
 'Guitars and amplifiers':['guitar|ukulele|banjo|amplifier|pedals',''],
 'Woodwinds':['flute|piccolo|oboe|english horn|clarinet|bassoon|recorders|sax|saxophone',''],
 'Horns and brass':['trumpet|trombone|tuba|horn|flugelhorn|euphonium|accordion',''],
 'Drums, bells and bars':['drum|drums|kettledrums|washboard|tambourine|cymbals|cymbal|gong|marimba|xylophone|vibraphone|glockenspiel|bells|bell|chimes|percussion',''],
 'Synths and studio':['synthesizer|theremin|pads|microphone|mixer|console|studio|deck|decks',''],
 'Records and radios':['record|records|vinyl|radio|stereo|jukebox|turntable|boombox|phonograph|speaker|loudspeaker|tape|hi-fi|gramophone',''],
 'Stands and benches':['stand|bench|stool|podium|step','']},
Kids:{
 'Furniture':['table|chair|chest|chalkboard|bed',''],
 'Dolls and stuffed animals':['doll|doll’s|dollhouse|bear|bunny|plush|dragon|duck',''],
 'Blocks and trains':['blocks|train|block',''],
 'Big toys':['tent|rocking horse|sandbox|dome|swing|boat|jack|car','']},
Workshop:{
 'Wall storage':['pegboard|slat|cleat|wall|strip|shadow|panel|hooks',''],
 'Benches, chests and cabinets':['bench|workbench|chest|cabinet|cart|sawhorses|stool|shelf|shelves|boxes|bins|organizer',''],
 'Big machines':['table saw|band saw|lathe|planer|jointer|drill press|miter|compressor|dust|scroll|welder|grinder on|bench grinder|vacuum',''],
 'Power tools':['cordless|drill|sander|router|jigsaw|grinder|nail gun|circular|battery|impact|reciprocating|oscillating|rotary|chainsaw|heat gun',''],
 'Electronics bench':['solder|soldering|multimeter|oscilloscope|circuit|electronics|wire|breadboard|resistors|power supply',''],
 'Safety gear':['safety|goggles|gloves|hat|ear|first aid|extinguisher|respirator|mask|apron',''],
 'Glue, paint and supplies':['glue|paint|sandpaper|caulk|screws|bits|nails|tape|lumber|stain|bolts|oil|rope|wood|filler|cord|bucket',''],
 'Hand tools':['','']},
'Art studio':{
 'Clay and pottery':['clay|pottery|potter|kiln|glaze|wedging|banding|pots',''],
 'Painting':['paint|painter|paints|canvas|canvases|easel|brushes|palette|watercolor',''],
 'Drawing and lettering':['drawing|pencils|markers|ink|pen|light box|drafting',''],
 'Printing and paper':['press|printing|prints|paper|cutter|screen|block',''],
 'Sewing, knitting and weaving':['sewing|loom|yarn|spinning|serger|quilting|embroidery|dressmaker|thread|bobbins',''],
 'Jewelry, glass and photos':['jeweler|glass|mosaic|glue|photo|stained|beads','']},
Gym:{
 'Big machines':['treadmill|elliptical|rowing|bike|cable|stair|machine|rack|power',''],
 'Weights':['weight|weights|barbell|kettlebell|kettlebells|dumbbells|dumbbell|plates|medicine|bench|sandbag',''],
 'Stretching and balance':['yoga|balance|foam|stability|bands|mat|mats|roller|blocks|wobble|stretch|exercise ball|ab wheel|push-up|spring exercise',''],
 'Boxing':['boxing|punching|speed bag|bag',''],
 'Dance, climbing and jumping':['mirrors|ropes|ballet|barre|rings|vault|vaulting|climbing|jump|step|plyometric|box|rope|trampoline|beam|ladder|pull-up|wall bars',''],
 'Rest and recovery':['sauna|massage|towels|water|fan|mirror|clock|cold|scale','']},
Doors:{
 'Sliding doors':['sliding|barn|pocket|paper',''],
 'Glass doors':['glass|french|pane|panes|lite',''],
 'Front doors':['front|entrance|entry',''],
 'Arched and carved':['arch|arched|round|carved|studded|plank|boarded|dutch|pointed|horseshoe',''],
 'Paneled doors':['paneled|flat wood|board door|oak board|panel|panels|inset|insets|classic|craftsman|flush|plain|painted|modern|louver','panel|classic'],
 'Garage doors':['garage',''],
 'Curtains and openings':['curtain|bead|beads|gate','']},
'Heating and cooling':{
 'Boats and motorhomes':['marine|boat|bilge|motorhome|propane bottles|under the floor|house batteries|seawater|waste water|water maker|fuel tank with|fresh water tank|twelve-volt|starts by itself|water pump with',''],
 'Furnace room':['furnace|boiler|water heater|electrical|meter|softener|pressure tank|utility sink|batteries|boat engine|tanks|panel, open|air cleaning',''],
 'Radiators and heaters':['radiator|heater|baseboard|towel rail|warm-air',''],
 'Fireplaces':['fireplace|mantel|mantelpiece|hearth with|cooking hearth|floor hearth',''],
 'Wood stoves':['stove|range|brazier',''],
 'Fire tools and firewood':['fender|tools|logs|bellows|firewood|andirons|cradle|hearth ring',''],
 'Air conditioners and fans':['conditioner|fan|split|cooler|humidifier|dehumidifier|purifier',''],
 'Kitchen hoods':['hood|extractor',''],
 'Vents and ducts':['vent|grate|grille|duct',''],
 'Alarms and safety':['detector|extinguisher|alarm|sprinkler|fire blanket','']},
Garden:{
 'Trees':['tree|maple|spruce|cypress|willow|birch|ash|topiary|palm|pinyon|juniper|orchard|espaliered',''],
 'Bushes and grasses':['shrub|hedge|azalea|forsythia|hydrangea|rose bush|grass|boxwood|bush',''],
 'Cactus and rocks':['cactus|agave|ocotillo|desert|rocks|boulder|saguaro|pinnacle',''],
 'Flower beds':['flower|flowers|bed of|bed|sunflowers|tulip|lavender|mulched|marigolds|border',''],
 'Vegetables and compost':['vegetables|mushroom|peppers|cucumbers|sprouts|nasturtium|carrots|lettuce|tomatoes|corn|pumpkin|herb|strawberries|compost|cold frame|beans|pallet garden|strawberry|bean tent|harvest cart|farm stand|hives|beehive|rain barrel|potatoes|berries|vegetable|tea',''],
 'Sheds and garden houses':['shed|greenhouse|gazebo|playhouse|carport|coop|doghouse|arbor|pergola|trellis|screen|shade|awning|pavilion|chimney',''],
 'Seats and tables':['bench|seat|chair|swing|hammock|table|hot tub|lounge|fire bowl|fire basket',''],
 'Paths and patios':['path|stones|patio|paver|platform|deck|steps|bridge|hopscotch',''],
 'Pots and planters':['planter|pot|urn|trough|box|barrel|window',''],
 'Fountains and wells':['fountain|well|pool|basin|bird bath|pump',''],
 'Camping and pastimes':['tent|campfire|croquet|rowboat|agility|kettle|ducks|bike|bicycle|balance log|climbing net|map board|boat',''],
 'Statues and ornaments':['arch|pyramid|flamingos|daisies|chimes|scraper|lamp|insect|bins|statue|sundial|feeder|birdhouse|flagpole|snail|gnome|weathervane|post|scarecrow|bell|stone|swan|dog','']},
Fences:{'Gates':['gate',''],'Hedges':['hedge',''],'Walls':['wall',''],'Fences':['','']},
'Outdoor sports':{'Ball games':['basketball|soccer|volleyball|tennis|badminton|baseball|hockey|football|tetherball|bowling|ball',''],'Lawn games':['bocce|croquet|horseshoe|toss|archery|disc|golf|putting|chess|cornhole|quoits',''],'On the water':['kayak|canoe|paddle|paddleboard|boat|water|surf',''],'Wheels, bars and trampolines':['','']}};
const rx={},re=s=>s?rx[s]||(rx[s]=new RegExp('(^|[^a-z])(?:'+s+')($|[^a-z])')):null,M='More';
// under which sub-heading a thing stands
const of=x=>{if(x._k!==undefined)return x._k;if(x.fe)return x._k=FEAST.name(x.fe);const t=T[x.g];if(!t)return x._k='';if(FIX[x.n]&&t[FIX[x.n]])return x._k=FIX[x.n];const n=x.n.toLowerCase(),w=(x.w||'').toLowerCase();for(const k in t){const r=re(t[k][0]);if(r&&r.test(n))return x._k=k}for(const k in t){const r=re(t[k][1]);if(r&&r.test(w))return x._k=k}for(const k in t)if(!t[k][0]&&!t[k][1])return x._k=k;return x._k=M};
// a few things whose names would mislead
const FIX={'Travel kit with bottles and a toothbrush':'Everyday basics','Body wash and lotion':'Soap and bath','Fan-of-glass sconce':'Wall lights','Half-moon wall light':'Wall lights','Leaded ceiling lamp':'Close to the ceiling','Woven nest ceiling lamp':'Close to the ceiling','Long light for over a table':'Hanging lights','Pipe light with five bulbs':'Hanging lights','Small globe lamp on four posts':'Table and desk lamps','Little clay lamp':'Table and desk lamps','Orange juice':'Drinks','Almond milk':'Drinks','Apple strudel':'Cakes and sweets','Avocado toast':'Cooked dishes','Apple pie with a woven top':'Cakes and sweets','Fondue pot with forks and bread':'Cooked dishes','Scones with jam and cream':'Cakes and sweets','Smoothie bowl':'Cooked dishes','Lemonade in jars':'Drinks','Jar of coffee beans':'Pantry boxes and cans','Peanut butter':'Jars, sauces and spices','Mac and cheese':'Cooked dishes','Pot of fish soup with crackers':'Cooked dishes','Basket of crawfish and corn':'Cooked dishes','Roast chicken with potatoes':'Cooked dishes','Tiny kitchen with two burners':'Stoves and ovens','Steel cabinet with two sinks':'Sinks','Mosaic urn with a palm':'Pots and planters','Iron anchor on the rocks':'Statues and ornaments','Sun deck lounger':'Seats and tables','Child\'s bicycle with a long seat':'Camping and pastimes','Climbing net and swing bar':'Camping and pastimes','Washing on a line':'Sheds and garden houses','Sun pad for two':'Seats and tables','Striped café umbrella':'Seats and tables','Big satellite dish':'Statues and ornaments','Bamboo screen fence panel':'Sheds and garden houses','Herbs growing under a lamp':'Racks, jars and bins','Three herbs on a hanging plank':'Racks, jars and bins','Folding stool for grating coconut':'Pots, pans and tools','Coffee cart':'Islands and work tables','Bathroom scale':'Towels, racks and dispensers','Card decks':'Desk and school','Red carpet with a medallion':'Persian and star patterns','Kettle on a ceiling hook':'Fire tools and firewood','Wide hearth of thin bricks':'Fireplaces','Two driver’s seats that turn':'Armchairs','Vanity with a full-moon mirror':'Dressers','Dressing table with three mirrors':'Dressers','Tool wall':'Wall shelves','Stack of oval boxes':'Baskets, bins and crates','Two baskets with pointed lids':'Baskets, bins and crates','Oak cask on a cradle':'Baskets, bins and crates','Five stacked casks':'Baskets, bins and crates','Heated table with a quilt':'Coffee tables','Booth that turns into a bed':'Dining tables','Marble cafe table':'Dining tables','Café table, marble on iron':'Dining tables','Oval table with folding gates':'Dining tables','Marble center table':'Side tables','Washstand with pitcher and bowl':'Dressing tables'};
return{D,T,M,of,heads:g=>g==='Holidays'||g==='Traditions'?FEAST.heads(g):T[g]?[...Object.keys(T[g]),M]:[],dept:g=>(D.find(d=>d[1].includes(g))||['',[]])[0]}})();
if(typeof module!=='undefined')module.exports=KINDS;

/* ---- searching: same things under other names, slips of the finger, and everyday words in other languages ---- */
const FIND=(()=>{
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').normalize('NFC').replace(/[’']/g,''),
 one=w=>w.length>4&&/(sses|shes|ches|xes)$/.test(w)?w.slice(0,-2):w.length>4&&/ies$/.test(w)?w.slice(0,-3)+'y':w.length>3&&/[^s]s$/.test(w)?w.slice(0,-1):w,
 toks=s=>norm(s).split(/[^\p{L}\p{N}]+/u).filter(Boolean).map(one);
/* these mean the same: any of them finds all of them */
const SAME=['sofa,couch,settee,chesterfield','trash can,garbage bin,dustbin,rubbish bin,waste basket,wastebasket,garbage can','vacuum,hoover,vacuum cleaner','stove,cooker,range,oven','cooktop,hob','refrigerator,fridge,icebox','wardrobe,closet,armoire','dresser,chest of drawers,bureau','lamp,light','faucet,tap','rug,carpet','television,tv,telly','curtain,drape','crib,cot,baby bed','stroller,pram,buggy,pushchair','comforter,duvet,quilt,doona','cushion,pillow','sneaker,trainer','sweater,jumper,pullover','bathtub,tub,bath','toilet,loo,commode','nightstand,bedside table,night table','bookcase,bookshelf,book shelf','building block,lego,brick toy','game console,xbox,playstation,ps4,ps5,nintendo','tablet,ipad','laptop,macbook','phone,iphone,cell phone,mobile phone','desk,writing table','coffee table,cocktail table','ottoman,pouf,footstool,hassock','bean bag,beanbag','fireplace,hearth,chimney','grill,barbecue,bbq,braai','swimming pool,pool','hot tub,jacuzzi,whirlpool','bicycle,bike','motorcycle,motorbike','truck,lorry','recreational vehicle,camper,caravan,motorhome,rv','pickup,ute','soccer,football','teddy bear,stuffed animal,stuffie,plushie,cuddly toy,soft toy','flashlight,torch','picture,painting,poster,art print','washing machine,washer,laundry machine','dryer,tumble dryer','air conditioner,ac,aircon,a/c','fan,ventilator','plant,houseplant','fish tank,aquarium','mailbox,letter box,postbox','table tennis,ping pong','foosball,table football','backpack,rucksack,school bag','suitcase,luggage','trousers,pants','iron,ironing','broom,sweeper','basket,hamper','shelf,shelves,shelving','clock,watch','ladder,stepladder','candle,candlestick','hammock,swing bed','sun lounger,lounger,deck chair,chaise','umbrella,parasol','wheelchair,power chair,mobility chair','grab bar,handrail,safety rail','walker,rollator,walking frame,zimmer frame','cane,walking stick','crutches,crutch','dog bed,pet bed','cat tree,scratching post,cat climber','litter box,cat litter,litter tray','hamster cage,guinea pig,gerbil,hamster','jigsaw puzzle,jigsaw,puzzle','crayon,colored pencil,coloured pencil'].map(l=>l.split(',').map(toks));
/* everyday words, always in this order; _ where a word is left out */
const EN='chair,table,sofa,bed,lamp,rug,door,book,clock,mirror,painting,desk,shelf,wardrobe,refrigerator,stove,sink,bathtub,toilet,shower,cup,plate,car,bicycle,ball,piano,guitar,television,toy,box,curtain,cushion,blanket,fireplace,boat,dog,cat,plant,tree,flower,kitchen,bathroom,garden,bread,fruit,basket,candle,fan'.split(',');
const LANG=['silla,mesa,sofa,cama,lampara,alfombra,puerta,libro,reloj,espejo,cuadro,escritorio,estante,armario,refrigerador|nevera,estufa|cocina,fregadero|lavabo,banera,inodoro,ducha,taza,plato,coche|carro,bicicleta,pelota|balon,piano,guitarra,televisor|tele,juguete,caja,cortina,cojin|almohada,manta|cobija,chimenea,barco,perro,gato,planta,arbol,flor,_,bano,jardin,pan,fruta,cesta|canasta,vela,ventilador',
'chaise,table,canape,lit,lampe,tapis,porte,livre,horloge,miroir,tableau,bureau,etagere,armoire,frigo|refrigerateur,cuisiniere,evier|lavabo,baignoire,toilettes,douche,tasse,assiette,voiture,velo,ballon|balle,piano,guitare,television|tele,jouet,boite,rideau,coussin|oreiller,couverture,cheminee,bateau,chien,chat,plante,arbre,fleur,cuisine,_,jardin,_,_,panier,bougie,ventilateur',
'stuhl,tisch,sofa,bett,lampe,teppich,tur|tuer,buch,uhr,spiegel,gemalde|bild,schreibtisch,regal,schrank,kuhlschrank,herd,spule|waschbecken,badewanne,toilette,dusche,tasse,teller,auto,fahrrad,_,klavier,gitarre,fernseher,spielzeug,kiste,vorhang,kissen,decke,kamin,boot,hund,katze,pflanze,baum,blume,kuche,_,garten,brot,obst,korb,kerze,ventilator',
'sedia,tavolo,divano,letto,lampada,tappeto,porta,libro,orologio,specchio,quadro,scrivania,scaffale,armadio,frigorifero,fornelli,lavandino,vasca,water,doccia,tazza,piatto,macchina,bicicletta,palla,pianoforte,chitarra,televisore,giocattolo,scatola,tenda,cuscino,coperta,camino,barca,cane|canes,gatto,pianta,albero,fiore,cucina,bagno,giardino,pane,frutta,cesto,candela,ventilatore',
'cadeira,mesa,sofa,cama,lampada|luminaria,tapete,porta,livro,relogio,espelho,quadro,escrivaninha,prateleira,guarda-roupa|armario,geladeira,fogao,pia,banheira,vaso sanitario|privada,chuveiro,xicara,prato,carro,bicicleta,bola,piano,violao,televisao,brinquedo,caixa,cortina,almofada,cobertor,lareira,barco,cachorro,gato,planta,arvore,flor,cozinha,banheiro,jardim,pao,fruta,cesta,vela,ventilador',
'stoel,tafel,bank,bed,lamp,tapijt|vloerkleed,deur,boek,klok,spiegel,schilderij,bureau,plank,kledingkast|kast,koelkast,fornuis,gootsteen|wastafel,bad,wc,douche,kop,bord,auto,fiets,bal,piano,gitaar,televisie,speelgoed,doos,gordijn,kussen,deken,open haard,boot,hond,kat,plant,boom,bloem,keuken,badkamer,tuin,brood,fruit,mand,kaars,ventilator',
'krzeslo,stol,kanapa,lozko,lampa,dywan,drzwi,ksiazka,zegar,lustro,obraz,biurko,polka,szafa,lodowka,kuchenka,zlew|umywalka,wanna,toaleta,prysznic,filizanka|kubek,talerz,samochod,rower,pilka,pianino|fortepian,gitara,telewizor,zabawka,pudelko,zaslona,poduszka,koc,kominek,lodka,pies,kot,roslina,drzewo,kwiat,kuchnia,lazienka,ogrod,chleb,owoc,koszyk,swieca,wentylator',
'sandalye,masa,kanepe|koltuk,yatak,lamba,hali,kapi,kitap,saat,ayna,tablo,_,raf,gardirop|dolap,buzdolabi,ocak,lavabo,kuvet,tuvalet,dus,fincan,tabak,araba,bisiklet,top,piyano,gitar,televizyon,oyuncak,kutu,perde,yastik,battaniye,somine,tekne,kopek,kedi,bitki,agac,cicek,mutfak,banyo,bahce,ekmek,meyve,sepet,mum,vantilator',
'стул,стол,диван,кровать,лампа,ковер|ковёр,дверь,книга,часы,зеркало,картина,_,полка,шкаф,холодильник,плита,раковина,ванна,туалет|унитаз,душ,чашка,тарелка,машина,велосипед,мяч,пианино|рояль,гитара,телевизор,игрушка,коробка,штора|занавеска,подушка,одеяло,камин,лодка,собака,кошка,растение,дерево,цветок,кухня,_,сад,хлеб,фрукты,корзина,свеча,вентилятор',
'стілець,стіл,диван,ліжко,лампа,килим,двері,книга,годинник,дзеркало,картина,_,полиця,шафа,холодильник,плита,раковина,ванна,туалет|унітаз,душ,чашка,тарілка,машина|авто,велосипед,мʼяч|мяч,піаніно,гітара,телевізор,іграшка,коробка,штора,подушка,ковдра,камін,човен,собака,кіт|кішка,рослина,дерево,квітка,кухня,_,сад,хліб,фрукти,кошик,свічка,вентилятор',
'כיסא|כסא,שולחן,ספה,מיטה,מנורה,שטיח,דלת,ספר,שעון,מראה,תמונה|ציור,שולחן כתיבה,מדף,ארון,מקרר,תנור|כיריים,כיור,אמבטיה,אסלה|שירותים,מקלחת,ספל|כוס,צלחת,מכונית|אוטו,אופניים,כדור,פסנתר,גיטרה,טלוויזיה,צעצוע,קופסה,וילון,כרית,שמיכה,אח,סירה,כלב,חתול,צמח,עץ,פרח,מטבח,_,גינה,לחם,פירות|פרי,סל,נר,מאוורר',
'كرسي,طاولة,أريكة|كنبة,سرير,مصباح,سجادة,باب,كتاب,ساعة,مرآة,لوحة|صورة,مكتب,رف,خزانة,ثلاجة,موقد|فرن,مغسلة|حوض,حوض استحمام,مرحاض,دش,كوب|فنجان,صحن|طبق,سيارة,دراجة,كرة,بيانو,جيتار|غيتار,تلفاز|تلفزيون,لعبة,صندوق,ستارة,وسادة|مخدة,بطانية,مدفأة,قارب,كلب,قطة,نبتة|نبات,شجرة,زهرة|وردة,مطبخ,حمام,حديقة,خبز,فاكهة,سلة,شمعة,مروحة',
'صندلی,میز,مبل,تخت,چراغ|لامپ,قالی|فرش,در,کتاب,ساعت,آینه,تابلو,میز تحریر,قفسه,کمد,یخچال,اجاق,سینک,وان,توالت,دوش,فنجان,بشقاب,ماشین,دوچرخه,توپ,پیانو,گیتار,تلویزیون,اسباب بازی,جعبه,پرده,بالش|کوسن,پتو,شومینه,قایق,سگ,گربه,گیاه,درخت,گل,آشپزخانه,_,باغ,نان,میوه,سبد,شمع,پنکه',
'कुर्सी,मेज़|मेज,सोफ़ा|सोफा,बिस्तर|पलंग,दीपक|लैंप,कालीन,दरवाज़ा|दरवाजा,किताब,घड़ी,आईना,चित्र|तस्वीर,_,शेल्फ,अलमारी,फ्रिज,चूल्हा,सिंक,बाथटब,शौचालय,शावर,कप,थाली|प्लेट,गाड़ी|कार,साइकिल,गेंद,पियानो,गिटार,टीवी,खिलौना,डिब्बा,परदा,तकिया,कंबल,_,नाव,कुत्ता,बिल्ली,पौधा,पेड़,फूल,रसोई,_,बगीचा,रोटी,फल,टोकरी,मोमबत्ती,पंखा',
'椅子,桌子,沙发|沙發,床,灯|燈,地毯,门|門,书|書,钟|鐘|时钟,镜子|鏡子,画|畫,书桌|書桌,架子|书架,衣柜|衣櫃,冰箱,炉子|爐子,水槽,浴缸,马桶|馬桶,淋浴,杯子,盘子|盤子,汽车|汽車,自行车|自行車,球,钢琴|鋼琴,吉他,电视|電視,玩具,箱子|盒子,窗帘|窗簾,枕头|枕頭|靠垫,毯子,壁炉|壁爐,船,狗,猫|貓,植物,树|樹,花,厨房|廚房,浴室,花园|花園,面包|麵包,水果,篮子|籃子,蜡烛|蠟燭,风扇|風扇',
'いす|イス,テーブル,ソファ,ベッド,ランプ|照明,ラグ|カーペット,ドア,本,時計,鏡,絵,机|デスク,棚,たんす|クローゼット,冷蔵庫,コンロ,流し|シンク,お風呂|浴槽,トイレ,シャワー,カップ,皿,車,自転車,ボール,ピアノ,ギター,テレビ,おもちゃ,箱,カーテン,クッション|枕,毛布,暖炉,ボート,犬,猫,植物,木,花,台所|キッチン,_,庭,パン,果物,かご,ろうそく|キャンドル,扇風機',
'의자,테이블|탁자,소파,침대,램프|조명,러그|카펫,문,책,시계,거울,그림,책상,선반,옷장,냉장고,가스레인지|난로,싱크대|세면대,욕조,변기,샤워,컵,접시,자동차,자전거,공,피아노,기타,텔레비전|티비,장난감,상자,커튼,쿠션|베개,담요,벽난로,배|보트,개|강아지,고양이,식물,나무,꽃,부엌|주방,_,정원,빵,과일,바구니,양초,선풍기',
'ghe,ban,_,giuong,den,tham,cua,sach,dong ho,guong,tranh,ban lam viec,ke,tu quan ao,tu lanh,bep,bon rua,bon tam,bon cau,voi sen,coc|tach,dia,xe hoi|o to,xe dap,bong,dan piano,dan ghi ta,ti vi,do choi,hop,rem,goi,chan,lo suoi,thuyen,cho,meo,cay,_,hoa,nha bep,phong tam,vuon,banh mi,trai cay,gio,nen,quat',
'kursi,meja,sofa,tempat tidur|ranjang,lampu,karpet,pintu,buku,jam,cermin,lukisan,meja tulis,rak,lemari,kulkas,kompor,wastafel,bak mandi,kloset,_,cangkir,piring,mobil,sepeda,bola,piano,gitar,televisi,mainan,kotak,tirai|gorden,bantal,selimut,perapian,perahu,anjing,kucing,tanaman,pohon,bunga,dapur,kamar mandi,taman,roti,buah,keranjang,lilin,kipas',
'kiti,meza,kochi,kitanda,taa,zulia,mlango,kitabu,saa,kioo,picha,_,rafu,kabati,friji,jiko,sinki,_,choo,_,kikombe,sahani,gari,baiskeli,mpira,piano|kinanda,gitaa,runinga,_,sanduku,pazia,mto,blanketi,_,mashua,mbwa,paka,mmea,mti,ua,jikoni,bafu,bustani,mkate,tunda,kikapu,mshumaa,feni'];
/* words of other tongues that already mean something else in English stay English */
const KEEP=new Set('bank bad bed bord bal plank pan pies dus top mum raf den ban hop ke tu bong cho gio nen chan ua mto cay hoa dia tranh box lamp sofa table plant fruit piano'.split(' '));
let W=null;const words=()=>{if(W)return W;W=new Map();for(const L of LANG)L.split(',').forEach((v,i)=>{if(v!=='_')for(const x of v.split('|')){const k=toks(x).join(' ');if(k&&!KEEP.has(k)){const s=W.get(k)||W.set(k,new Set()).get(k);s.add(EN[i])}}});return W};
const prep=x=>x._f||(x._f=(()=>{const n=toks(x.n),p=norm(x.n).split(/ (?:with|on|in|for|under|at|and|to|from|over) /)[0],o=p.split(/ of (?:a |an |the )?/),H=new Set(o.map(s=>toks(s).pop()));return{n,H,w:toks(x.w||''),g:toks(x.g+' '+(x.r||[]).join(' ')),l:n.length}})());
/* how well one word fits one thing */
const fit=(f,k)=>{let r=0;for(const y of f.n){const v=y===k?f.H.has(y)?8:5:k.length>1&&y.startsWith(k)?2.6:k.length>3&&y.includes(k)?1.2:0;if(v>r)r=v}
 if(r<4)f.w.forEach((y,i)=>{const v=y===k?i<2?4:3:k.length>2&&y.startsWith(k)?1.6:0;if(v>r)r=v});if(r<2&&f.g.some(y=>y===k))r=2;return r};
const all=(f,ks)=>{let s=0;for(const k of ks){const r=fit(f,k);if(!r)return 0;s+=r}return s/ks.length};
/* every way to say one part of what was typed */
const ways=ks=>{const k=ks.join(' '),A=[ks],add=a=>{if(!A.some(b=>b.join(' ')===a.join(' ')))A.push(a)};for(const g of SAME)if(g.some(a=>a.join(' ')===k)){A.top=g[0].join(' ');g.forEach(add)}const t=words().get(k);if(t)for(const e of t){add(toks(e));for(const g of SAME)if(g.some(a=>a.join(' ')===e))g.forEach(add)}return A};
const run=(L,ks)=>{const P=[];for(let i=0;i<ks.length;){let n=Math.min(3,ks.length-i);for(;n>1;n--)if(ways(ks.slice(i,i+n)).length>1)break;P.push(ways(ks.slice(i,i+n)));i+=n}
 const R=[];for(const x of L){const f=prep(x);let s=0;for(const A of P){let b=0;A.forEach((a,i)=>{const v=all(f,a)*(a.join(' ')===A.top?1.05:i?.97:1);if(v>b)b=v});if(!b){s=0;break}s+=b}if(s)R.push([s/P.length-Math.min(f.l,8)*.04,x])}return R.sort((a,b)=>b[0]-a[0])};
/* letters swapped, missing or too many */
const dist=(a,b,m)=>{if(Math.abs(a.length-b.length)>m)return 9;let p=null,q=Array.from({length:b.length+1},(_,i)=>i);for(let i=1;i<=a.length;i++){const r=[i];for(let j=1;j<=b.length;j++){r[j]=Math.min(q[j]+1,r[j-1]+1,q[j-1]+(a[i-1]!==b[j-1]));if(p&&i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])r[j]=Math.min(r[j],p[j-2]+1)}p=q;q=r}return q[b.length]};
const VS=new WeakMap();const vocab=C=>{if(VS.has(C))return VS.get(C);const V=new Map();VS.set(C,V);for(const x of Object.values(C)){const f=prep(x);for(const k of new Set([...f.n,...f.w]))if(k.length>2&&!/\d/.test(k))V.set(k,(V.get(k)||0)+(f.H.has(k)?3:1))}for(const g of SAME)for(const a of g)for(const k of a)if(k.length>3)V.set(k,(V.get(k)||0)+8);for(const k of words().keys())if(!/ /.test(k)&&k.length>3&&!V.has(k))V.set(k,1);return V};
const mend=(C,k)=>{const v=vocab(C);if(k.length<4||v.has(k))return k;const m=k.length<6?1:2;let b=k,s=99;for(const[y,n]of v){const d=dist(k,y,m);if(d>m)continue;const t=d+(y[0]!==k[0]?.8:0)-Math.min(.6,Math.log(n+1)*.12);if(t<s){s=t;b=y}}return b};
/* what was typed -> [things, best first; what was meant, when that is not what was typed] */
return{go(L,C,q){const ks=toks(q).filter((k,i,a)=>a.length<2||!/^(a|an|the|of|for|my|some|with|and)$/.test(k));if(!ks.length)return[L,''];let R=run(L,ks);if(R.length&&R[0][0]>1.5)return[R.map(r=>r[1]),''];
  const m=ks.map(k=>mend(C,k));if(m.join()!==ks.join()){const Q=run(L,m);if(Q.length)return[Q.map(r=>r[1]),m.join(' ')]}
  if(R.length)return[R.map(r=>r[1]),''];if(ks.length>1){const Q=new Map();for(const k of m)for(const[s,x]of run(L,[k]))Q.set(x,(Q.get(x)||0)+s);return[[...Q].sort((a,b)=>b[1]-a[1]).map(r=>r[0]),'']}return[[],'']}}
})();
if(typeof module!=='undefined')module.exports={FIND};
