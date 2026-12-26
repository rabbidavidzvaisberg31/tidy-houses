"""What the About button says: who made it, when, of what, and the story. python3 stories.py -> site/stories.json"""
import json,sys
from kit15 import ART
MET='The Metropolitan Museum of Art, New York';SI='Smithsonian Institution, Washington'
ACC={'Paul Cezanne':'Paul Cézanne','Edouard Manet':'Édouard Manet','Ogata Korin':'Ogata Kōrin','Luis Melendez':'Luis Meléndez','Jean Simeon Chardin':'Jean Siméon Chardin','Adelaide Labille-Guiard':'Adélaïde Labille-Guiard'}
P=dict(
wheat='Van Gogh painted this in the summer of 1889 while he was a patient at an asylum in the south of France. He thought cypresses were as beautiful as an Egyptian obelisk, and he counted this among his best summer landscapes.',
irises='Painted in May 1890, just before Van Gogh left the asylum at Saint-Rémy. The background used to be pink. The red in his paint faded over the years, so today it looks almost white.',
vgself='Van Gogh painted more than twenty self-portraits in Paris, partly because he could not afford to pay models. Look on the back of the real one and there is a second painting: a woman peeling potatoes.',
wave='One of the most famous pictures in the world, and it is a print. Thousands were made from carved wooden blocks. Look closely: the small snowy peak in the middle is Mount Fuji. Hokusai was about seventy when he designed it.',
lilies='This is Monet’s own backyard. He had the pond dug and the Japanese-style bridge built at his home in Giverny, France, then painted them again and again for the rest of his life.',
dance='The man with the stick is Jules Perrot, one of the most famous ballet teachers in Europe. Degas went to rehearsals over and over, but the scene itself is made up.',
circus='The free show outside a traveling circus in Paris, meant to get people to buy tickets. Seurat built the whole picture from tiny dots of color, and it was his first night scene.',
jatte='A practice run for one of the most famous paintings ever, which hangs in Chicago. Seurat made dozens of studies of this park on an island in the river Seine before starting the huge final one.',
cards2='The players were farm workers from Cézanne’s family estate in the south of France. He painted five versions of this scene.',
apples='Cézanne once said he wanted to astonish Paris with an apple. This painting later belonged to another great painter, Claude Monet.',
pitcher='Only about thirty-five paintings by Vermeer are known. This was the first one to come to a museum in America.',
remb='Rembrandt was 54 here. He painted himself about forty times over his life. This one hides nothing: the wrinkles and tired eyes are all there.',
harvest='Painted in 1565 as part of a set showing the seasons of the year. Before this, landscapes were usually only the background for a religious story. Here the workday is the story: some cut wheat, some eat lunch, and one is fast asleep.',
horses='Rosa Bonheur went to the Paris horse market twice a week for a year and a half to draw. She dressed in men’s clothes so nobody would bother her. The real painting is about sixteen feet wide.',
delaw='George Washington crossing an icy river on the night of December 25, 1776. The artist painted it in Germany 75 years later and got some things wrong: the flag shown did not exist yet. The real one is over 21 feet wide.',
andes='In 1859 people in New York lined up and paid 25 cents to see this one painting. It was shown in a dark room in a frame like a window, and visitors brought opera glasses to look at every leaf.',
rocky='Bierstadt joined an 1859 expedition to the American West and painted this back in New York. He named the peak for the expedition’s leader, Frederick Lander, who died in the Civil War.',
gulf='A man alone in a broken boat, with sharks around him and a ship far away. When people begged to know whether he survived, Winslow Homer refused to explain it.',
madx='She was Virginie Gautreau, a celebrity in Paris. When it was first shown in 1884, one strap had slipped off her shoulder, and it caused such a scandal that Sargent repainted the strap. He kept the picture for thirty years and called it the best thing he had done.',
venice='Turner cheated a little: he put together views from two different spots along the Grand Canal so that the picture would look better.',
moon='The two men are thought to be Friedrich himself, on the right, and his student and friend August Heinrich. He painted this moonrise three times.',
toledo='El Greco moved the buildings around to suit himself, including the cathedral. It is one of the first great landscapes painted in Spain, and one of the most famous stormy skies in art.',
gpiano='The French government asked Renoir for a painting for a new museum. He was so anxious to get it right that he painted the same scene several times. This is one of them.',
mada='Mäda Primavesi was nine. Klimt had her stand for him many times, and her sessions with him were remembered for his patience. She later moved to Canada and lived a long life.',
boating='Manet painted this in the summer of 1874, when he was spending time near Monet and Renoir along the river Seine. The flat blue water and close-up view were inspired by Japanese prints.',
lion='Henri Rousseau worked as a toll collector and taught himself to paint. He never saw a jungle. He invented his from the plants at the botanical garden in Paris.',
iris8='Folding screens covered in real gold leaf. They illustrate an old Japanese story about a traveler who sees irises by a bridge and grows homesick. The artist leaves the traveler out, so you become the traveler.',
fbat='Painted in Calcutta, India, for a family that kept a private zoo and hired local artists to draw the animals life size. Each hair is a separate brushstroke.',
pupils='In 1785 the French Royal Academy allowed only four women members at a time. Labille-Guiard was one of them. She painted herself here with two of her students, which many people took as an argument for letting more women in.',
emmav='Joshua Johnson was born into slavery, gained his freedom, and became the first African American known to earn a living as a painter. He worked in Baltimore and painted many of its families.',
bubble='A boy blowing a soap bubble through a straw. In the 1700s everyone knew what it meant: life is beautiful, and it does not last long.',
merien='Meléndez badly wanted to be a painter for the king of Spain and was turned down. He painted about a hundred still lifes of ordinary food instead, and those are why he is remembered.',
marco='Venice’s main square. Canaletto sold views like this to English tourists, a bit like postcards. The bell tower fell down in 1902 and was rebuilt to look exactly the same.',
sculls='The rower is Max Schmitt, a champion and a school friend of the artist. Eakins put himself in the picture too: he is the one rowing away in the middle distance.')
S=dict(
s_danc=('Believed to be from the Sèvres factory, France, about 1900 · Porcelain','','This dancer belonged to a set of figures made to go down the middle of a dinner table. They were inspired by a craze for dancing with long, swirling scarves.','Cooper Hewitt, Smithsonian Design Museum'),
s_garf=('Attributed to John Quincy Adams Ward, about 1883 to 1887 · Bronze','','James Garfield was the 20th president of the United States. He was shot after only four months in office and died that September, in 1881. This small bronze goes with the full-size statue by the Capitol in Washington.',SI),
s_mask=('Clark Mills, 1865; this cast about 1917 · Plaster','','This is Abraham Lincoln’s real face. The sculptor covered it in wet plaster on February 11, 1865, two months before Lincoln was killed. You can see how much the war had aged him.',SI),
s_teddy=('Sally James Farnham, 1906 · Bronze','','Theodore Roosevelt, the 26th president. The artist had no art training. She started modeling clay to pass the time in a hospital bed, and became one of the best-known sculptors in America.',SI),
s_budd=('China, about 1,450 years old · Limestone','','Look at his robe: it is covered in tiny carved scenes of the Buddhist universe, from the heavens at the top to the hells at the bottom. The carving is so shallow that scholars used this 3D scan to read it.','Freer Gallery of Art, Smithsonian'),
s_guan=('China, about 3,000 years old · Bronze','','A pitcher for pouring wine at ceremonies. The whole thing is made of animals: see how many you can find.','Freer Gallery of Art, Smithsonian'),
s_kylx=('Greece, about 800 BCE · Painted clay','','A drinking cup about 2,800 years old. The neat rings and zigzags are the style Greek potters used before they began to paint people and gods on their pots.',SI),
s_jug=('Thomas Commeraw, New York, about 1797 to 1819 · Stoneware','','For two hundred years people assumed Commeraw was white. Then a researcher found he was a free Black businessman with his own pottery in Manhattan. He stamped his name on his jars, and they are prized today.',SI),
s_colo=('Maker unknown, Cooper River, South Carolina, 1700s · Clay','','Pots like this were shaped by hand and fired in open fires, many by enslaved African people who cooked and ate from them. The makers’ names were not written down. The pots are one of the ways we know about their lives.',SI),
s_mamm=('A model of the real skeleton','','Mammoths lived at the same time as people, who hunted them and painted them on cave walls. The last few survived on an Arctic island until about 4,000 years ago, after the great pyramids were built.',SI),
s_mamb=('The real skeleton, full size','','Mammoths lived at the same time as people, who hunted them and painted them on cave walls. The last few survived on an Arctic island until about 4,000 years ago, after the great pyramids were built.',SI),
s_tric=('A model of the real skeleton','','Triceratops lived about 66 million years ago, at the very end of the age of dinosaurs. The Smithsonian was the first museum in the world to put a whole one on display, in 1905.',SI),
s_mors=('1840s design · Brass and wood','','Tapping a key like this sent long and short pulses down a wire: Morse code. The first official message went from Washington to Baltimore in 1844. It asked, “What hath God wrought?”',SI),
s_apol=('A model from a scan of the real spacecraft, 1969','','Three astronauts flew to the Moon and back in this. It is the only part of the ship that came home. The scorched bottom is from falling back through the air at about 25,000 miles an hour.','National Air and Space Museum, Smithsonian'),
s_wrig=('Orville and Wilbur Wright, 1903 · A model from a scan of the real one','','The first airplane. On December 17, 1903, it stayed up for 12 seconds and went 120 feet. The best of four flights that day lasted 59 seconds. Then the wind flipped it over, and it never flew again.','National Air and Space Museum, Smithsonian'),
s_chr1=('Style of Michel Angelo Pergolesi, about 1785 · Painted and gilded wood','','The arms are griffins, which are part lion and part eagle. In the 1780s fashionable houses copied anything dug up from ancient Rome.','Cooper Hewitt, Smithsonian Design Museum'),
s_chr2=('Probably Birmingham, England, 1750 to 1760 · Red walnut','','Look at the feet: they are carved as hairy animal paws. That was the height of fashion.','Cooper Hewitt, Smithsonian Design Museum'),
s_chr3=('John Hewitt, New York, about 1820 · Mahogany and oak','','Made in New York by one of the city’s leading cabinetmakers, when the United States was not yet fifty years old.','Cooper Hewitt, Smithsonian Design Museum'))
CLK='It got its name from a song. In 1876 “My Grandfather’s Clock” was a huge hit, and people have called tall clocks grandfather clocks ever since.'
PIA='The piano was invented in Italy around 1700 by Bartolomeo Cristofori. Older keyboards could play at only one loudness. His could go soft and loud, “piano e forte” in Italian, and that is the name.'
CHE='Chess began in India about 1,500 years ago as a game with foot soldiers, horses, elephants and chariots. Those pieces became our pawns, knights, bishops and rooks.'
RAD='The hot-water radiator was invented in the 1850s in St. Petersburg, Russia, by Franz San Galli, who called it a “hot box.”'
AC='Modern air conditioning was invented in 1902 for a printing company in Brooklyn, not for people. The damp summer air was making the paper swell and the colors smear.'
O={'grcl':CLK,'vcloc':CLK,'mclok':CLK,'piano':PIA,'grandp':PIA,'babyg':PIA,'parlor':PIA,'chess':CHE,'radc':RAD,'radcs':RAD,'radcl':RAD,'winac':AC,'minis':AC,'acout':AC,
'morrs':'This is one of the first recliners. The design was sold in England from the 1860s by William Morris’s company. You move a rod to change how far the back leans.',
'settl':'Craftsman furniture was a protest. Around 1900 many people were tired of fussy, machine-made decoration and wanted plain, solid oak where you can see how it is put together.',
'tiff':'Around 1900 in New York, many of the finest glass lamps were designed and cut by a workshop of women led by Clara Driscoll. Hardly anyone knew until her letters turned up about a hundred years later.',
'adir':'Thomas Lee designed this chair in 1903 for his summer house in the Adirondack mountains of New York. He tried out versions on his family until everyone was comfortable.',
'bear':'Teddy bears are named for President Theodore “Teddy” Roosevelt. On a hunting trip in 1902 he refused to shoot a bear that had been tied up. A cartoon about it made the news, and toy makers did the rest.',
'savon':'A folding chair from Renaissance Italy. It is named after Savonarola, a fiery monk in Florence who is said to have sat in one. The idea is older still: Roman officials used folding X-shaped seats.',
'faint':'Sofas with one raised end were all the rage in the 1800s. The story that they were for women who fainted from tight corsets came later. They were mostly for lounging.',
'whatn':'It is really called that. Victorian families used these open shelves to show off souvenirs, shells and china: this, that and whatnot.',
'v5':'Blue and white pottery is a story of trade. The blue mineral came from Persia to China, the finished pots went all over the world, and everyone from Holland to England started copying them.',
'globew':'The oldest globe that still exists was made in Germany in 1492. There are no Americas on it, because Columbus had not come back yet.',
'hourg':'Sailors used sandglasses to tell time at sea, where a swinging clock would not work. One was turned over every half hour, day and night, and a bell was rung.',
'spinw':'For most of history, all thread was spun by hand. It took many hours of spinning to make the cloth for one shirt. The wheel, which came from Asia, made it much faster.',
'turnt':'Thomas Edison recorded sound for the first time in 1877, on tinfoil. He recited “Mary Had a Little Lamb.” Flat records came ten years later.',
'recds':'The music really is in the groove. One side of a record has a single spiral groove about a quarter of a mile long.',
'oldtv':'Philo Farnsworth got the idea for electronic television at 14, while plowing a field in straight rows. He made it work when he was 21, in 1927.',
'micro':'The microwave oven came from a melted snack. In 1945 an engineer named Percy Spencer was standing near radar equipment and noticed the candy in his pocket had gone soft. The next thing he tried was popcorn.',
'cam':'The oldest photograph that still exists was taken in France in the 1820s, out of a window. The camera had to sit there for hours, maybe days.',
'thermo':'The electric room thermostat was invented in 1883 by a college teacher named Warren Johnson. Before that, someone had to come into his classroom and check whether it was too cold.',
'tankl':'','boilr':'','wstov':'Open fireplaces send most of their heat up the chimney. In the 1740s Benjamin Franklin designed an iron stove to keep more of it in the room, and he refused to patent it so that anyone could make one.',
'pbell':'It is named for its shape. These stood in the middle of train stations, general stores and one-room schools, and everybody pulled up a chair.',
'kachl':'Tile stoves have warmed homes in the cold parts of Europe for over 500 years. A short, hot fire heats the heavy tile, and it stays warm all day.',
'smokd':'Many smoke alarms contain a speck of a radioactive metal called americium. It makes a tiny electric current in the air inside, and smoke interrupts it.',
'bagel':'New York bagels are boiled in water with malt and then baked, which makes them shiny and chewy. Bagels came with Jewish families from Poland, where they are mentioned in town records from 1610.',
'bagas':'New York bagels are boiled in water with malt and then baked, which makes them shiny and chewy. Bagels came with Jewish families from Poland, where they are mentioned in town records from 1610.',
'bagmt':'Montreal bagels are thinner and sweeter than New York ones, with a bigger hole. They are boiled in water with honey and baked in a wood-burning oven. People in both cities will tell you theirs are the real thing.',
'sundl':'Sundials are the oldest clocks. One found in Egypt is about 3,500 years old. On a sunny day this kind really works, as long as it is pointed north.',
'gnome':'Garden gnomes come from Germany. An Englishman brought a set home in 1847 to live in his rock garden. One of them survived. It is called Lampy, and it is insured for a fortune.',
'beehv':'A pastor named Lorenzo Langstroth invented this hive in the 1850s. He noticed that bees leave a gap of exactly the right size alone, so he could make frames that lift out without breaking the comb.',
'polive':'Olive trees can live for thousands of years. Some that are still growing olives today were probably planted in ancient times.',
'tchry':'In 1912 the city of Tokyo gave Washington, D.C. about 3,000 cherry trees as a sign of friendship. They still bloom every spring.',
'flsun':'A sunflower is really hundreds of tiny flowers packed together. Young ones turn to follow the sun across the sky. Old ones stop, and face east.',
'fltul':'In Holland in the 1630s, people went mad for tulips. For a short time a single rare bulb could cost as much as a house. Then the price crashed.',
'pbons':'A bonsai is an ordinary tree kept small by careful trimming. Some are hundreds of years old and have been looked after by one gardener after another.',
'porch':'There are more than 25,000 kinds of orchid. One of them gives us vanilla.',
'dartb':'The numbers are arranged to punish bad aim: the high ones sit between low ones, so if you just miss the 20 you get a 1 or a 5.',
'binoc':'','uke':'The ukulele came from Hawaii, where people from Portugal brought small guitars in 1879. The name is often translated as “jumping flea,” for the way the fingers move.',
'pata':'','cage':'','chan3':'The first chandeliers were wooden crosses with candles, hung in churches. Cut crystal came later. It bounces the light around, so fewer candles were needed.',
'kettl':'','quilt':'','ency':'Before the internet, this was how you looked things up. Salespeople sold sets like this door to door, and families paid for them a little every month.',
'telcl':'The first words spoken over a telephone, in 1876, were Alexander Graham Bell calling his assistant from the next room: “Mr. Watson, come here. I want to see you.”',
'duck':'In 1992 a ship lost thousands of floating bath toys in the Pacific Ocean, ducks included. They washed up on beaches around the world for years, and scientists used them to learn about ocean currents.',
'gothb':'','ferns':'Victorians were so crazy about ferns that there is a word for it: pteridomania, or fern fever. People went on fern hunts, and put ferns on everything from teacups to gravestones.',
'vsett':'Rosewood does not come from rose bushes. It is a dark tropical wood that smells like roses when it is cut.',
'gasol':'Before electric light, pipes in the walls carried gas to lamps like this one. Someone went round every evening with a flame to light them.',
'frcha':'Chairs like this, with a leather seat and brass nails, were made for Spanish monasteries, and the style came to the Americas with the missions.',
'oljar':'In ancient times jars like this carried olive oil and wine all around the Mediterranean. In Rome there is a hill about 115 feet high made entirely of broken ones.',
'surfb':'Surfing comes from Polynesia and was a favorite sport of Hawaiian chiefs. Their boards were carved from one piece of wood, and some were over 15 feet long.',
'hammk':'Hammocks were invented in the Americas, and Columbus’s crew saw them in 1492. Sailors loved the idea and slept in them for the next 400 years.',
'grbow':'','flags':'The 13 stripes stand for the first 13 states, and the 50 stars for the states today. This version has been used since Hawaii joined in 1959; its first official day was July 4, 1960.'}
JV={   # a living artist, with permission
'a_rattray':('Jules Vaisberg · Oil on board','A wooden boardwalk winds through the marsh in fall, beside a quiet blue stream. Rattray Marsh is a real place, on the shore of Lake Ontario near Toronto. The artist is self-taught, and is also an engineer and a musician.'),
'a_grlil':('Jules Vaisberg, 2011 · Oil on board','A warm smile, bright eyes, and a very good hat. The artist signed it in the bottom corner with the year.')}
O.update(
vicebx='Before electric refrigerators, a block of ice went in one side of this box and food in the other. The iceman came by wagon every few days to bring a new block.',
vstove='A stove like this burned wood or coal. There was no temperature dial: cooks put a hand in the oven and counted how long they could keep it there.',
treadl='Rocking the iron plate with your feet turns the wheel, and the wheel moves the needle. That leaves both hands free to guide the cloth.',
vroll='The curved top is made of thin wooden slats glued to cloth, so it bends as it slides. Pulling it down hides the mess and locks every drawer.',
vgram='Emile Berliner invented the flat record and the gramophone in 1887. There is no electricity in it. You wind a spring, and the horn makes the sound loud enough to hear.',
hitlt='The tank is high on the wall because falling water flushes better. You pull the chain, and gravity does the rest.',
wstand='Before bathrooms had running water, people washed in the bedroom with a pitcher and a bowl. Someone carried the water up the stairs.',
domec='The glass keeps dust and smoke off the clock. Rooms with coal fires and gas lamps were sooty places.',
ovalp='Silhouettes were a quick, cheap portrait before photography. They are named after Étienne de Silhouette, a French finance minister of 1759 who was famous for being stingy.',
hoosr='This was a whole kitchen in one piece of furniture: flour bin, spice jars, bread drawer and counter. The best-known makers were in Indiana, the Hoosier State, which is how it got its name.',
cradi='Radios with a pointed or rounded top are called cathedral radios, after the shape of a church window. Around 1930, families sat together in front of one the way people later sat in front of a television.',
ctilf='Tile makers of the early 1900s cut one landscape into several tiles and kept the colors flat and matte, a little like a Japanese woodblock print.',
cpilg='The ginkgo is one of the oldest kinds of tree still living. Leaves almost like these are found in fossils from the time of the dinosaurs.',
cbowl='The dents are left on purpose. Craftsman makers wanted you to see that a person with a hammer had made it, not a machine.',
mdeskv='A desk like this is called a vargueño. In Spain of the 1500s and 1600s, travelers and officials carried the chest from place to place and set it on a stand.',
marmi='An armillary sphere is a model of the sky. The rings show the equator, the path of the sun and the circles the stars seem to follow. The ancient Greeks and the Chinese both made them.',
mamph='Amphoras were the shipping boxes of the ancient world. The pointed end let them be packed together in the sand or in the hold of a ship, full of wine, oil or grain.',
mjug='Pottery painted this way is called majolica. The white background is a glaze with tin in it. The painter works on the raw powdery glaze, so a wrong brushstroke cannot be erased.',
mcuru='Folding stools with crossed legs go back to ancient Egypt. In Rome, a seat like this was reserved for high officials.',
moven='A wood fire heats the bricks, then the oven bakes with the heat they have stored. It can get hotter than 700 degrees Fahrenheit and cook a pizza in about 90 seconds.',
mmoka='Water boils in the bottom, and the steam pushes it up through the coffee into the top. This kind of pot was invented in Italy in 1933.',
mpael='Paella comes from the rice country around Valencia, Spain. The word is simply the local name for the pan.',
moliv='Olive trees can live for more than a thousand years, and some that old still give olives.',
mtaps='Thick wall hangings did more than decorate. In stone houses and castles they kept out the cold and the drafts.',
sc_crd='Before computers, libraries kept a paper card for every book, filed in drawers like these. The last company that printed the cards stopped in 2015.',
sc_orr='A model of the planets that turns is called an orrery, after the Earl of Orrery, who had one made about three hundred years ago.',
sc_aba='People have counted with beads and pebbles for thousands of years. The word calculate comes from the Latin word for pebble.',
sc_brd='Big blackboards on classroom walls came into use around 1800. Before that, each pupil wrote on a small slate, and the teacher went from one to the next.',
sc_clk='Clocks of this shape hung in so many classrooms that they are still called schoolhouse clocks.',
sc_dsk='The small cap in the corner covers an inkwell. Pupils dipped a pen into it every few words.',
sc_wmp='No flat map of a round world can be exactly right. This kind keeps the shapes looking natural, but the lands near the poles come out too big.',
sc_sol='If the sun were as tall as a front door, the Earth would be about the size of a nickel.',
sc_lev='Fossil ginkgo leaves from the time of the dinosaurs look almost the same as the ones on the trees today.',
)
def build(met):
    M={x['Object ID']:x for x in json.load(open(met))};R={}
    for a in ART:
        if a[1][:2]=='jv':continue
        d=M.get(a[1],{});w=', '.join(x for x in(ACC.get(a[3],a[3]),(d.get('Object Date') or '')) if x);m=(d.get('Medium') or '').split(';')[0]
        R['a_'+a[0]]=[w+(' · '+m if m else ''),P[a[0]],MET,a[1]]
    for k,(b,t) in JV.items():R[k]=[b,t,'Used with the artist’s permission']
    for k,(b,_,t,src) in S.items():R[k]=[b,t,src]
    for k,t in O.items():
        if t:R[k]=['',t,'']
    return R
if __name__=='__main__':
    R=build(sys.argv[1]);ids={x['id'] for x in json.load(open('site/catalog.json'))};print(len(R),'stories; not in the catalogue:',[k for k in R if k not in ids]);json.dump(R,open('site/stories.json','w'),ensure_ascii=False,separators=(',',':'))
