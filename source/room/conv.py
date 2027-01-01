"""Turns every catalogue piece into items/<id>.bin (+ textures) and writes catalog.json"""
RCW=dict(a=('#7c1f27','#c99a45'),b=('#e9e0cd','#8fa088'),c=('#1f4d3c','#cfa048'),d=('#1d2b44','#b87446'),e=('#d9b1a6','#6d6a72'),f=('#c98a2e','#8e3f26'))
import sys,json,struct,zlib,os,numpy as np,meshoptimizer as mo,make as K; from make import pi
from gl import load,Image; from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh; from multiprocessing import Pool
PF=lambda n,**k:lambda:('ph',n,k)
FAB=['#d9d2c5','#8f9a8b','#6d7f92','#3c4757','#b98b7a','#a9a39b','#57524e','#c9a66b','#7d4a45','#efece6']
WOODW=['#ffffff','#2b2c2e','#8d9a8c','#46566b','#d8cfc0']
MK=[dict(id=i,n=n,w=w+' custom built-in made to measure wall to wall floor to ceiling shelf shelves',k=k,g='Storage',s=s,mm=m,t=t) for i,n,w,k,s,m,t in(
('mk_bk','Made-to-measure bookcase','bookshelf library','f',[1.8,2.4,.318],'white',WOODW),
('mk_sh','Made-to-measure open shelves','shelving pantry garage','f',[1.8,2.2,.36],'oak',WOODW),
('mk_pp','Made-to-measure pipe shelves','shelving industrial','f',[1.8,2.2,.34],'walnut',WOODW),
('mk_cb','Made-to-measure cube wall','cubbies','f',[1.9,1.9,.36],'white',WOODW),
('mk_cl','Made-to-measure closet','wardrobe clothes rod hanging drawers','f',[2.4,2.4,.55],'white',WOODW),
('mk_cp','Made-to-measure cupboards','cabinet doors pantry linen','f',[1.8,2.4,.472],'white',WOODW),
('mk_fl','Made-to-measure wall shelf','floating ledge','w',[1.2,.04,.24],'oak',WOODW))]
import re as _re   # the window dressings that web/drape.js builds
_W=[m.groups() for m in _re.finditer(r"(mk_w\w+):\['([^']+)','(\w+)',\[(\d+),(\d+),(\d+),\d+\]\]",open(__file__.replace('conv.py','web/drape.js')).read())];assert len(_W)==15
_VT=['#7a2436','#2f5d56','#2f3f6b','#a77a35','#5d3a63','#c79a96','#3b3a3a','#efe6d2'];_CT=['#f6f1e6','#e6d9bd','#a9b99b','#8fa9bd','#c9584a','#e2b23e','#5a6b7c','#d9a9a0'];_BT=['#ffffff','#d9c39a','#8a5a34','#4a2f20','#e9e6df','#6f7a68']
MK+=[dict(id=i,n='Made-to-measure '+n[0].lower()+n[1:],w='drapes window curtain curtains blinds shade made to measure custom rod open close',k='w',g='Soft things',s=[int(w)/100,int(h)/100,int(d)/100],mm=m,t=dict(velvet=_VT,cotton=_CT,linen=FAB,bamboo=['#ffffff','#d8d2c6','#a89a88','#6f6258','#4a3f38']).get(m,_BT)) for i,n,m,w,h,d in _W]
C=[ # id, name, words, kind(f floor/surface, w wall, c ceiling), group, maker, tints, scale, turn
('sofa','Linen sofa','couch loveseat seat sofa','f','Seating',lambda:K.sofa(),FAB),
('sofa2','Loveseat','couch sofa small seat','f','Seating',lambda:K.sofa(1.6,2),FAB),
('sofac','Corner sofa','couch sectional chaise sofa l-shaped','f','Seating',lambda:K.sofa(2.6,3,chaise=True),FAB),
('sofav','Velvet sofa','couch sofa seat','f','Seating',lambda:K.sofa(2.1,2,'velvet'),['#2f5d56','#7d3f4a','#2f4468','#b38a45','#777b80','#c79a96']),
('teddy','Teddy armchair','chair boucle fluffy cozy seat','f','Seating',K.armchair,['#eee6d8','#b9a68c','#8a8f86','#c9a7a0','#6c625a']),
('pouf','Fluffy pouf','ottoman footstool seat beanbag','f','Seating',K.pouf,['#eee6d8','#b9a68c','#8a8f86','#c9a7a0','#6c625a']),
('lounge','Lounge chair','chair armchair modern seat wood','f','Seating',PF('modern_arm_chair_01')),
('egg','Swivel chair','chair office leather mid century seat','f','Seating',PF('mid_century_lounge_chair')),
('armch','Antique armchair','chair seat vintage','f','Seating',PF('ArmChair_01')),
('sofa_a','Antique sofa','couch vintage seat','f','Seating',PF('Sofa_01')),
('greench','Green chair','chair vintage seat dining','f','Seating',PF('GreenChair_01')),
('ottoman','Leather ottoman','footstool seat pouf','f','Seating',PF('Ottoman_01')),
('rocker','Rocking chair','chair seat wood','f','Seating',PF('Rockingchair_01')),
('dinch','Dining chair','chair seat leather','f','Seating',PF('dining_chair_02')),
('barst','Bar stool','chair seat stool','f','Seating',PF('bar_chair_round_01')),
('stool','Metal stool','chair seat stool industrial','f','Seating',PF('metal_stool_01')),
('coffee','Round coffee table','table oak wood','f','Tables',K.coffee,None),
('sidet','Side table','table end small marble','f','Tables',K.sidetable,None),
('desk','Desk','table office work study','f','Tables',K.desk,None),
('cofm','Marble coffee table','table round','f','Tables',PF('coffee_table_round_01')),
('cofw','Bench coffee table','table wood','f','Tables',PF('modern_coffee_table_01')),
('sidew','Wood side table','table end nightstand shelf','f','Tables',PF('side_table_01')),
('rtable','Round dining table','table wood','f','Tables',PF('round_wooden_table_01')),
('plinth','Tall plant stand','table side','f','Tables',PF('side_table_tall_01')),
('indt','Industrial table','table side metal wood','f','Tables',PF('industrial_coffee_table')),
('metald','Metal office desk','table desk work study','f','Tables',PF('metal_office_desk')),
('ntable','Night table','nightstand bedside drawers table','f','Tables',lambda:K.drawers(.48,.42,.4,1,2),WOODW),
('booktall','Tall bookcase','bookshelf shelf shelves storage books organize','f','Storage',lambda:K.shelfunit(.9,2.0,.32,1,5),WOODW),
('bookw','Cube shelf','bookshelf shelf shelves storage organize','f','Storage',lambda:K.shelfunit(1.5,1.5,.36,4,4),WOODW),
('booklow','Low oak shelf','bookshelf shelf shelves storage organize tv stand','f','Storage',lambda:K.shelfunit(1.4,.62,.36,3,2,'oak',legs=.14),None),
('dresser','Dresser','drawers chest storage clothes bedroom','f','Storage',lambda:K.drawers(1.2,.74,.46,2,3),WOODW),
('chest6','Tall drawers','drawers chest dresser storage clothes','f','Storage',lambda:K.drawers(.62,1.12,.44,1,5,'oak'),None),
('steelsh','Metal frame shelf','bookshelf shelf shelves storage organize','f','Storage',PF('steel_frame_shelves_01',k=.1)),
('steels3','Wall unit','bookshelf shelf shelves storage desk organize','f','Storage',PF('steel_frame_shelves_03')),
('dispsh','Oak cube shelf','bookshelf shelf shelves storage organize','f','Storage',PF('wooden_display_shelves_01',ry=-pi/2)),
('drawc','Drawers with shelves','dresser cabinet storage organize','f','Storage',PF('drawer_cabinet')),
('credenza','Slatted sideboard','cabinet tv stand credenza storage','f','Storage',PF('modern_wooden_cabinet')),
('filing','Wood file drawers','cabinet dresser storage','f','Storage',PF('vintage_wooden_drawer_01',k=.75)),
('rail','Clothes rail','closet wardrobe clothes rack hangers','f','Storage',K.rail,None),
('shelfo','Floating shelf','wall shelf oak wood organize','w','Storage',K.wallshelf,None),
('shelfw','White floating shelf','wall shelf organize','w','Storage',lambda:K.wallshelf(.8,'white'),WOODW),
('bin','Fabric bin','box basket storage organize','f','Storage',K.bin_,FAB),
('basket','Woven basket','storage laundry box organize','f','Storage',K.basket,None),
('wbasket','Wicker tray basket','storage box organize','f','Storage',PF('wicker_basket_01')),
('crate','Wooden chest','box trunk crate storage','f','Storage',PF('wooden_crate_01')),
('suitcase','Vintage suitcase','luggage bag storage travel','f','Storage',PF('vintage_suitcase',sel=lambda n,c:c[0]<0)),
('bed','Queen bed','bedroom sleep duvet','f','Beds',K.bed,FAB),
('daybed','Day bed','bedroom sleep vintage couch','f','Beds',PF('vintage_day_bed')),
('pillin','Linen pillow','cushion throw couch','f','Soft things',lambda:K.pillow('linen'),FAB),
('pilvel','Velvet pillow','cushion throw couch','f','Soft things',lambda:K.pillow('velvet',seed=3),['#2f5d56','#7d3f4a','#2f4468','#b38a45','#777b80','#c79a96']),
('piltwo','Fluffy pillow','cushion throw couch teddy','f','Soft things',lambda:K.pillow('teddy',seed=5),['#eee6d8','#b9a68c','#8a8f86','#c9a7a0','#6c625a']),
('pillum','Long pillow','cushion lumbar throw couch corduroy','f','Soft things',lambda:K.pillow('cord',.62,.34,7),FAB),
('throw','Folded blanket','throw knit cozy','f','Soft things',K.throw,FAB),
('rugw','Wool rug','carpet floor large','f','Soft things',lambda:K.rug(3.0,2.0,'teddy'),['#eee6d8','#b9a68c','#8a8f86','#c9a7a0','#6c625a','#55657a']),
('rugj','Jute rug','carpet floor natural','f','Soft things',lambda:K.rug(2.4,1.6,'jute'),None),
('rugr','Round rug','carpet floor circle','f','Soft things',lambda:K.rug(2,2,'teddy',True),['#eee6d8','#b9a68c','#8a8f86','#c9a7a0','#6c625a','#55657a']),
('curt','Linen curtains','drapes window','w','Soft things',K.curtains,FAB),
('curtv','Velvet curtains','drapes window','w','Soft things',lambda:K.curtains(.7,2.45,'velvet'),['#2f5d56','#7d3f4a','#2f4468','#b38a45','#777b80','#c79a96']),
('flamp','Floor lamp','light standing','f','Lamps',K.floorlamp,None),
('arc','Arc lamp','light floor brass gold standing','f','Lamps',K.arclamp,None),
('tlamp','Table lamp','light bedside desk','f','Lamps',K.tablelamp,FAB),
('pend','Rattan pendant','light ceiling hanging lamp woven','c','Lamps',K.pendant,None),
('globe','Globe ceiling light','light ceiling hanging lamp','c','Lamps',PF('modern_ceiling_lamp_01')),
('chand','Chandelier','light ceiling hanging lamp','c','Lamps',PF('Chandelier_01')),
('fan','Ceiling fan','fan hanging','c','Lamps',PF('ceiling_fan')),
('dlamp','Desk lamp','light orange study','f','Lamps',PF('desk_lamp_arm_01')),
('candle','Candle jar','light candle cozy','f','Lamps',K.candle,FAB),
('candst','Candlestick','light candle wood','f','Lamps',PF('wooden_candlestick')),
('pleaf','Leafy plant','plant pot green ivy','f','Plants',PF('potted_plant_02')),
('pclimb','Climbing plant','plant pot green tall','f','Plants',PF('potted_plant_01')),
('psucc','Small succulent','plant pot green aloe cactus','f','Plants',PF('potted_plant_04')),
('ptree','Tall money tree','plant pot tree big green','f','Plants',PF('pachira_aquatica_01',sel=lambda n,c:n in('Cylinder.027','mesh.001'),pot=(.19,.34,1.0))),
('pcal','Round leaf plant','plant pot calathea green','f','Plants',PF('calathea_orbifolia_01',sel=lambda n,c:n=='Plane.014',pot=(.12,.2,1.0))),
('pfern','Fern','plant pot green','f','Plants',PF('fern_02',sel=lambda n,c:n=='Plane.024',pot=(.13,.2,.7))),
('panth','Big leaf plant','plant pot anthurium green','f','Plants',PF('anthurium_botany_01',sel=lambda n,c:n=='Plane.026',pot=(.13,.22,1.0))),
('frame_sea','Ocean photo','picture art frame poster wall sea beach','w','Wall art',lambda:K.frame(1.0,.7,'pic_sea'),None),
('frame_tree','Tree photo','picture art frame poster wall nature','w','Wall art',lambda:K.frame(.5,.7,'pic_tree','black'),None),
('frame_hills','Fields photo','picture art frame poster wall nature','w','Wall art',lambda:K.frame(.5,.7,'pic_hills','black'),None),
('frame_wood','Forest photo','picture art frame poster wall nature','w','Wall art',lambda:K.frame(.7,.5,'pic_forest'),None),
('paint1','Jalais Hill, Pontoise','painting picture art gold frame wall real museum landscape hill village camille pissarro','w','Art',PF('fancy_picture_frame_01')),
('paint2','Rue de l’Épicerie, Rouen','painting picture art ornate gold frame wall real museum city street market camille pissarro','w','Art',PF('fancy_picture_frame_02')),
('mirr','Round mirror','mirror wall','w','Wall art',K.roundmirror,None),
('mirf','Full length mirror','mirror standing floor bedroom','f','Wall art',K.fullmirror,None),
('mirg','Gold arch mirror','mirror wall','w','Wall art',PF('ornate_mirror_01',k=1.3)),
('clock','Wall clock','clock time wall','w','Wall art',PF('wall_clock')),
('bookr','Row of books','books reading shelf','f','Little things',K.booksrow,None),
('bookr2','More books','books reading shelf row','f','Little things',lambda:K.booksrow(6,4),None),
('books','Stack of books','books reading coffee table','f','Little things',K.bookstack,None),
('books2','Two books','books reading stack','f','Little things',lambda:K.bookstack(2,5),None),
('ency','Old encyclopedias','books reading shelf leather','f','Little things',PF('book_encyclopedia_set_01',sel=lambda n,c:c[0]>.2)),
('mug','Mug','cup coffee tea kitchen','f','Little things',K.mug,FAB),
('v1','Bottle vase','vase ceramic pot','f','Little things',PF('ceramic_vase_01'),['#ffffff','#a9b3a4','#c9a08c','#7d8ea3','#4a4a4c']),
('v2','Round vase','vase ceramic pot','f','Little things',PF('ceramic_vase_02'),['#ffffff','#a9b3a4','#c9a08c','#7d8ea3','#4a4a4c']),
('v3','Tall square vase','vase ceramic pot','f','Little things',PF('ceramic_vase_03'),['#ffffff','#a9b3a4','#c9a08c','#7d8ea3','#4a4a4c']),
('v5','Blue and white vase','vase ceramic pot antique','f','Little things',PF('antique_ceramic_vase_01')),
('alarm','Alarm clock','clock time bedside','f','Little things',PF('alarm_clock_01')),
('cam','Camera','photo film','f','Little things',PF('Camera_01')),
('uke','Ukulele','guitar music instrument','f','Little things',PF('Ukulele_01')),
('boom','Boombox','music radio speaker','f','Little things',PF('boombox')),
('chess','Chess set','game board','f','Little things',PF('chess_set',max=26000)),
('bowl','Wooden bowl','kitchen dish decoration','f','Little things',PF('wooden_bowl_01')),
('horse','Horse statue','figurine sculpture decoration','f','Little things',PF('horse_statue_01')),
('eleph','Carved elephant','figurine sculpture decoration','f','Little things',PF('carved_wooden_elephant',k=1.5)),
('bust','Marble bust','statue sculpture decoration','f','Little things',PF('marble_bust_01')),
('ball','Soccer ball','football sport','f','Little things',PF('football',sel=lambda n,c:'inflated' in n)),
('cake','Strawberry cake','food dessert kitchen','f','Little things',PF('strawberry_chocolate_cake')),
('crois','Croissant','food breakfast kitchen','f','Little things',PF('croissant')),
('tv','Flat screen TV','television screen','f','Electronics',K.tv,None),
('lap','Laptop','computer screen desk study','f','Electronics',K.laptop,None),
('oldtv','Vintage TV','television screen retro','f','Electronics',PF('Television_01')),
('cbin','Clear bin','organizer plastic box storage container','f','Organizers',K.cbin,None),
('cbins','Small clear bin','organizer plastic box storage container','f','Organizers',lambda:K.cbin(.24,.12,.16),None),
('cbinl','Clear box with lid','organizer plastic storage container','f','Organizers',lambda:K.cbin(.42,.24,.3,lid=True),None),
('pbin','Colored bin','organizer plastic box storage container','f','Organizers',lambda:K.cbin(.38,.2,.28,'enamel'),FAB),
('wire','Wire basket','organizer storage container metal','f','Organizers',K.wire,None),
('tray','Drawer divider','organizer tray bamboo compartments','f','Organizers',K.tray,None),
('tray2','Long divided tray','organizer tray bamboo compartments','f','Organizers',lambda:K.tray((5,2),.5,.2,.05),None),
('hooks','Hook rail','organizer wall hooks coat hanger','w','Organizers',K.hookrail,None),
('hook','Single hook','organizer wall hooks brass gold','w','Organizers',K.hook,None),
('peg','Pegboard','organizer wall hooks shelf','w','Organizers',K.pegboard,WOODW),
('shoer','Shoe rack','organizer shelf shoes bamboo','f','Organizers',K.shoerack,None),
('riser','Shelf riser','organizer shelf stack bamboo','f','Organizers',K.riser,None),
('magf','Magazine file','organizer papers folder desk','f','Organizers',K.magfile,FAB),
('jars','Small jar','organizer glass spice kitchen container','f','Organizers',lambda:K.jar(.034,.1),None),
('jar','Glass jar','organizer glass kitchen container','f','Organizers',K.jar,None),
('jarl','Tall glass jar','organizer glass kitchen container','f','Organizers',lambda:K.jar(.055,.27),None),
('cup','Pencil cup','organizer desk ceramic','f','Organizers',K.cup,FAB),
('gbox','Label box','organizer paper box storage lid','f','Organizers',K.giftbox,FAB),
('pcrate','Plastic crate','organizer box storage container','f','Organizers',PF('plastic_crate_02')),
('pcrate2','Slatted crate','organizer box storage container','f','Organizers',PF('plastic_crate_03')),
('toolb','Toolbox','organizer tools metal','f','Organizers',PF('metal_toolbox')),
('jarp','Jar of oats','food kitchen glass pantry','f','Stuff',lambda:K.jar(.05,.17,'grain','oak',(.86,.74,.55)),None),
('jarc','Jar of coffee beans','food kitchen glass pantry','f','Stuff',lambda:K.jar(.05,.17,'grain','oak',(.24,.14,.09)),None),
('jarr','Jar of lentils','food kitchen glass pantry','f','Stuff',lambda:K.jar(.05,.17,'grain','oak',(.78,.36,.18)),None),
('tee','Folded T-shirt','clothes clothing shirt','f','Stuff',K.folded,FAB),
('tees','Stack of T-shirts','clothes clothing shirts','f','Stuff',lambda:K.folded(5,[(.93,.92,.9),(.55,.62,.68),(.3,.33,.38),(.82,.72,.66),(.52,.56,.47)]),None),
('jeans','Folded jeans','clothes clothing pants denim','f','Stuff',lambda:K.folded(2,[(.9,.9,.9),(.6,.62,.68)],'denim',.27,.36,.038),['#5d7899','#2d3b52','#8fa6bd','#3a3a3d']),
('sweat','Folded sweater','clothes clothing knit','f','Stuff',lambda:K.folded(1,((1,1,1),),'knit',.3,.32,.055),FAB),
('towel','Folded towels','bathroom clothes','f','Stuff',K.towels,FAB),
('towelr','Rolled towels','bathroom clothes','f','Stuff',lambda:K.towels(True),FAB),
('tote','Tote bag','bag purse hang','h','Stuff',K.tote,FAB),
('coat','Coat','clothes clothing jacket hang','w','Stuff',K.coat,['#a98d6c','#3b4350','#8e8f8a','#6d4b45','#d8cdbb']),
('hat','Hat','clothes clothing hang','h','Stuff',PF('fishermans_hat')),
('boots','Rubber boots','shoes clothes','f','Stuff',PF('rubber_boots')),
('phones','Headphones','music desk hang','h','Stuff',K.headphones,None),
('bottle','Water bottle','drink kitchen school','f','Stuff',K.bottle,FAB),
('pump','Lotion bottle','bathroom soap','f','Stuff',K.pumpb,FAB),
('pens','Cup of pencils','school desk pens','f','Stuff',K.pencils,FAB),
('noteb','Notebooks','school desk books','f','Stuff',K.notebooks,None),
('cards','Card decks','game cards','f','Stuff',K.cards,None),
('clip','Clipboard','school desk','f','Stuff',PF('clipboard')),
('specs','Glasses','eyeglasses','f','Stuff',PF('round_spectacles')),
('pads','Note pads','school desk paper','f','Stuff',PF('office_notepads')),
('watch','Watch','clock time','f','Stuff',PF('digital_wrist_watch')),
('gloves','Gloves','clothes garden','f','Stuff',PF('garden_gloves_01')),
('apple','Apple','food fruit kitchen','f','Stuff',PF('food_apple_01',max=5000)),
('lemon','Lemon','food fruit kitchen','f','Stuff',PF('lemon',max=5000)),
('lime','Lime','food fruit kitchen','f','Stuff',PF('food_lime_01',max=5000)),
('kiwi','Kiwi','food fruit kitchen','f','Stuff',PF('food_kiwi_01',max=5000)),
('banan','Bananas','food fruit kitchen','f','Stuff',PF('bananas',sel=lambda n,c:n=='mesh.012',max=9000)),
('milk','Food carton','food kitchen pantry','f','Stuff',PF('long_life_food')),
('clean','Cleaning spray','bathroom kitchen cleaner','f','Stuff',PF('all_purpose_cleaner')),
('bball','Baseball','sport ball','f','Stuff',PF('baseball_01')),
('fball','American football','sport ball','f','Stuff',PF('american_football')),
('casp','Cassette player','music retro','f','Stuff',PF('cassette_player')),
('binoc','Binoculars','travel','f','Stuff',PF('binoculars',max=9000)),
('pota','Enamel pot','kitchen cooking','f','Stuff',PF('pot_enamel_01')),
('kettle','Kettle','kitchen tea','f','Stuff',PF('vintage_electric_kettle')),
('board','Cutting board','kitchen','f','Stuff',PF('wooden_cutting_board')),
('micro','Microwave','kitchen','f','Electronics',PF('vintage_microwave')),
('ladder','Wooden ladder','decoration shelf','f','Storage',PF('wooden_ladder')),
]
IM={'white':(1,1,1)}
def rd(im,s,mode): return None if im is None else np.asarray(im.convert(mode).resize((s,s),Image.LANCZOS)).astype(float)
def texset(mat,s,cut,out):
    bc=mat.baseColorTexture;d=rd(bc,s,'RGB');f=np.array(mat.baseColorFactor if mat.baseColorFactor is not None else [255]*4,float)/255
    if d is None:d=np.full((s,s,3),255.)
    lin=(d/255)**2.2*f[:3]; mr=rd(mat.metallicRoughnessTexture,s,'RGB');oc=rd(mat.occlusionTexture,s,'RGB')
    ro=(mr[:,:,1]/255 if mr is not None else 1)*(1 if mat.roughnessFactor is None else mat.roughnessFactor);me=(mr[:,:,2]/255 if mr is not None else 1)*(1 if mat.metallicFactor is None else mat.metallicFactor);ao=oc[:,:,0]/255 if oc is not None else 1
    al=np.ones((s,s))
    if cut:
        al=rd(cut if not isinstance(cut,bool) else bc.convert('RGBA').split()[3],s,'L')/255
    z=np.zeros((s,s));n=rd(mat.normalTexture,s,'RGB');n=np.full((s,s,3),[128,128,255.]) if n is None else n
    A=np.stack([z+(al if cut else me),z+ao,z],2);sv=lambda a,e,q,c:Image.fromarray(np.clip(a+.5,0,255).astype('u1')).save(f'site/items/{out}_{e}.jpg',quality=q,subsampling=c,optimize=True)
    sv(255*lin**(1/2.2),'d',84,2);sv(np.stack([n[:,:,0],n[:,:,1],z+255*ro],2),'n',86,0);sv(255*A,'g',80 if not cut else 90,0)
def ao(P,N,F,hang,rays=56):
    lo,hi=P.min(0),P.max(0);e=1.;Q,G=P,F
    if not hang:q=np.array([[lo[0]-e,-.002,lo[2]-e],[hi[0]+e,-.002,lo[2]-e],[hi[0]+e,-.002,hi[2]+e],[lo[0]-e,-.002,hi[2]+e]]);Q=np.concatenate([P,q]);G=np.concatenate([F,np.array([[0,2,1],[0,3,2]])+len(P)])
    s=rs.EmbreeScene();TriangleMesh(s,Q[G].astype('f4'));N=np.where(np.linalg.norm(N,axis=1,keepdims=True)<.5,[[0,1.,0]],N);a=np.where(np.abs(N[:,[1]])<.9,[[0,1,0]],[[1,0,0]]);T=np.cross(a,N);T/=np.linalg.norm(T,axis=1,keepdims=True);B=np.cross(N,T);rg=np.random.RandomState(0);acc=np.zeros(len(P))
    for k in range(rays):
        r=np.sqrt((k+.5)/rays);ph=2*pi*(rg.rand(len(P))*.1+k*.618);D=T*(r*np.cos(ph))[:,None]+B*(r*np.sin(ph))[:,None]+N*np.sqrt(1-r*r);t=s.run((P+N*.004).astype('f4'),D.astype('f4'),query='DISTANCE');acc+=np.clip(np.minimum(t,9)/.45,0,1)
    return acc/rays
def levels(P,F,soft):
    lo,hi=P.min(0),P.max(0);sz=hi-lo
    if max(sz[0],sz[2])<.2: return []
    s=rs.EmbreeScene();TriangleMesh(s,P[F].astype('f4'));st=max(.02,max(sz[0],sz[2])/90);nx,nz=max(1,int(np.ceil(sz[0]/st))),max(1,int(np.ceil(sz[2]/st)));X,Z=np.meshgrid(lo[0]+(np.arange(nx)+.5)*st,lo[2]+(np.arange(nz)+.5)*st);n=nx*nz
    O=np.stack([X.ravel(),np.full(n,hi[1]+.05),Z.ravel()],1);D=np.tile([0,-1.,0],(n,1)).astype('f4');fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-12;H=[];up=np.full(n,9.)
    act=np.ones(n,bool);prev=np.full(n,9.)
    for _ in range(40):
        h=s.run(O.astype('f4'),D,output=1);p=h['primID'];ok=act&(p>=0)
        if not ok.any():break
        y=O[:,1]-h['tfar'];g=ok&(fn[np.maximum(p,0),1]>(.8 if soft else .95))&(prev-y>.07)
        if g.any():H.append(np.stack([np.where(g)[0],y[g],(prev-y)[g]],1))
        prev=np.where(ok,y,prev);O[:,1]=np.where(ok,y-.0015,O[:,1]);act=ok
    if not H:return []
    H=np.concatenate(H);H=H[np.argsort(H[:,1])];out=[];w=.09 if soft else .012;i=0
    while i<len(H):
        j=np.searchsorted(H[:,1],H[i,1]+w);q=H[i:j];i=j
        if len(np.unique(q[:,0]))*st*st<.012:continue
        y0=q[:,1].min();q_=np.full(n,255,'u1');q_[q[:,0].astype(int)]=np.clip((q[:,1]-y0)/.0005 if not soft else (q[:,1]-y0)/.0005,0,254);out.append(dict(y=round(float(y0),4),h=round(float(np.median(q[:,2])),3),x=round(float(lo[0]),4),z=round(float(lo[2]),4),s=round(st,5),nx=nx,nz=nz,c=q_))
    return out
def simp(P,N,U,A,F,target):
    if len(F)<=target:return P,N,U,A,F
    idx=F.astype(np.uint32).ravel();V=P.astype('f4').copy(order='C');dst=np.zeros_like(idx);n=mo.simplify(dst,idx,V,target_index_count=target*3,target_error=.02);n=n[0] if isinstance(n,tuple) else n;f=dst[:n].reshape(-1,3)
    k,inv=np.unique(f,return_inverse=True);return P[k],N[k],U[k],A[k],inv.reshape(-1,3)
from lean import LEAN,lean
import kit;KID={k[0] for k in kit.KIT}|{'ts_'+i+o for i in('dr1','dr2','cu1','cu2','cu3') for o in('','_o')};C+=kit.KIT+[('bedt','Twin bed','single bed teen kid','f','Beds',lambda:K.bed(1.05),['#8f9a8b','#d9d2c5','#6d7f92','#c79a96','#b38a45','#57524e'])]
G_={'glass':'clear'}
C+=[
('chan2','Candle chandelier','light ceiling hanging cream shades','c','Lamps',PF('Chandelier_02',map={'bulb':'glow'})),('chan3','Crystal chandelier','light ceiling hanging formal','c','Lamps',PF('Chandelier_03',map={'glass':'glow'})),('chanl','Lantern chandelier','light ceiling hanging iron','c','Lamps',PF('lantern_chandelier_01',map={'glass':'clear','lamp':'glow'})),('chanc','Carved wood lantern light','light ceiling hanging chinese palace','c','Lamps',PF('chinese_chandelier')),('diya','Hanging brass lantern','light ceiling candle','c','Lamps',PF('brass_diya_lantern',map={'glass':'clear','flame':'glow'})),('indpl','Factory pendant','light ceiling hanging industrial metal','c','Lamps',PF('hanging_industrial_lamp',map={'glass':'glow'})),
('indwl','Industrial wall light','light wall lamp metal','w','Lamps',PF('industrial_wall_lamp',map={'glass':'glow'})),('indws','Industrial sconce','light wall lamp metal','w','Lamps',PF('industrial_wall_sconce',map={'bulb':'glow'})),('pipel','Pipe desk lamp','light table industrial edison','f','Lamps',PF('industrial_pipe_lamp',map={'glass':'glow'})),('oill','Oil lamp','light table antique','f','Lamps',PF('vintage_oil_lamp',map={'glass':'clear','flame':'glow'})),('brlan','Brass lantern','light candle antique','f','Lamps',PF('Lantern_01',map=G_)),('wolan','Wooden lantern','light candle rustic','f','Lamps',PF('wooden_lantern_01',map=G_)),('brcan','Brass candelabra','light candles table formal','f','Lamps',PF('brass_candleholders',sel=lambda n,c:n.startswith('Circle.022'),k=.6)),
('conso','Carved console','table entry hallway dark wood','f','Tables',PF('ClassicConsole_01')),('nightc','Carved nightstand','bedside table drawers bedroom','f','Tables',PF('ClassicNightstand_01')),('coffo','Ornate coffee table','table turquoise carved','f','Tables',PF('CoffeeTable_01')),('coffg','Gothic coffee table','table dark carved','f','Tables',PF('gothic_coffee_table')),('coffm2','Block coffee table','table wood modern','f','Tables',PF('modern_coffee_table_02')),('teatb','Low tea table','table chinese carved coffee','f','Tables',PF('chinese_tea_table')),('cconso','Long console table with upturned ends','table entry chinese carved hallway','f','Tables',PF('chinese_console_table')),('dinc','Table with tablecloth','dining kitchen','f','Tables',PF('dining_table')),('rtab2','Barrel table','dining round wood kitchen','f','Tables',PF('round_wooden_table_02')),('smtab','Small wood table','side end','f','Tables',PF('small_wooden_table_01')),('lgtab','Rustic long table','dining bench wood','f','Tables',PF('WoodenTable_01')),('wtab2','Work table','desk wood craft','f','Tables',PF('wooden_table_02')),('pntab','Painted table','side farmhouse','f','Tables',PF('painted_wooden_table')),('pnnig','Painted nightstand','bedside table bedroom','f','Tables',PF('painted_wooden_nightstand')),('schd','School desk','kids study work','f','Tables',PF('SchoolDesk_01')),('fotab','Folding cafe table','patio outdoor small','f','Tables',PF('outdoor_table_chair_set_01',sel=lambda n,c:'Table' in n)),
('sofa2v','Tufted sofa','couch leather seat','f','Seating',PF('sofa_02')),('sofa3v','Fringed velvet sofa','couch seat formal','f','Seating',PF('sofa_03')),('csofa','Carved settee','couch chinese wood seat','f','Seating',PF('chinese_sofa')),('carm','Carved armchair','chair chinese wood seat','f','Seating',PF('chinese_armchair')),('cstool','Carved stool','seat chinese wood','f','Seating',PF('chinese_stool')),('gchair','Gothic chair','seat dining dark carved','f','Seating',PF('WoodenChair_01')),('gallc','Carved hall chair','seat dining rustic','f','Seating',PF('gallinera_chair')),('schch','School chair','seat desk kids','f','Seating',PF('SchoolChair_01')),('pnch1','Painted chair','seat dining farmhouse','f','Seating',PF('painted_wooden_chair_01')),('pnch2','Painted kitchen chair','seat dining farmhouse','f','Seating',PF('painted_wooden_chair_02')),('pnben','Painted bench','seat entry farmhouse','f','Seating',PF('painted_wooden_bench')),('pnsof','Painted settle','bench seat couch farmhouse','f','Seating',PF('painted_wooden_sofa')),('pnsto','Painted stool','seat farmhouse','f','Seating',PF('painted_wooden_stool')),('msto2','Workshop stool','seat metal industrial','f','Seating',PF('metal_stool_02')),('wst1','Rustic stool','seat wood','f','Seating',PF('wooden_stool_01')),('wst2','Milking stool','seat wood rustic','f','Seating',PF('wooden_stool_02')),('fsto','Folding stool','seat wood','f','Seating',PF('folding_wooden_stool')),('plch','Plastic patio chair','seat outdoor stacking','f','Seating',PF('plastic_monobloc_chair_01')),('foch','Folding cafe chair','seat patio outdoor','f','Seating',PF('outdoor_table_chair_set_01',sel=lambda n,c:n=='Folding_Chair_Wood',ry=pi)),
('gcab','Gothic cabinet','armoire dark carved wardrobe','f','Storage',PF('GothicCabinet_01')),('gcom','Gothic dresser','drawers dark carved bedroom chest','f','Storage',PF('GothicCommode_01')),('ccab','Lacquer cabinet','chinese armoire storage','f','Storage',PF('chinese_cabinet')),('ccom','Carved chest of drawers','chinese dresser commode','f','Storage',PF('chinese_commode',k=.4)),('cscr','Painted screen','room divider chinese folding','f','Storage',PF('chinese_screen_panels')),('hutch','China hutch','cabinet dining dishes glass kitchen','f','Storage',PF('vintage_cabinet_01')),('sideb','Old sideboard','cabinet dining buffet','f','Storage',PF('WoodenTable_03')),('pncab','Painted cabinet','cupboard farmhouse storage','f','Storage',PF('painted_wooden_cabinet')),('pncab2','Painted cupboard','cabinet farmhouse storage','f','Storage',PF('painted_wooden_cabinet_02')),('pnshe','Painted shelves','bookshelf farmhouse','f','Storage',PF('painted_wooden_shelves')),('grshe','Grey shelf','bookshelf storage','f','Storage',PF('Shelf_01')),('stsh2','Steel shelves','bookshelf industrial garage pantry','f','Storage',PF('steel_frame_shelves_02')),('oldbk','Weathered bookcase','bookshelf old','f','Storage',PF('wooden_bookshelf_worn')),('trech','Treasure chest','trunk box pirate toy','f','Storage',PF('treasure_chest',max=12000)),('gallt','Rustic chest','trunk box','f','Storage',PF('gallinera_table')),('cardb','Cardboard box','moving storage garage','f','Storage',PF('cardboard_box_01')),('wbas2','Wicker basket','storage laundry','f','Storage',PF('wicker_basket_02')),('trcan','Metal trash can','garbage bin','f','Storage',PF('metal_trash_can',sel=lambda n,c:c[0]<-.2,max=9000)),
('gbed','Gothic bed','bedroom sleep dark carved','f','Beds',PF('GothicBed_01')),('obed','Old iron bed','bedroom sleep single','f','Beds',PF('old_bed_frame')),
('estove','Old electric stove','oven cooker range retro','f','Kitchen',PF('electric_stove')),('coffct','Coffee cart','cafe drinks mugs','f','Kitchen',PF('CoffeeCart_01',max=30000)),
('oldtv2','Portable TV','television screen retro','f','Electronics',PF('television_02')),('oldlap','Old laptop','computer screen desk retro','f','Electronics',PF('classic_laptop',k=.55)),('vcam','Old movie camera','video camera retro','f','Electronics',PF('vintage_video_camera')),
('gold1','Brass vase','metal antique','f','Little things',PF('brass_vase_01')),('gold2','Slim brass vase','metal antique','f','Little things',PF('brass_vase_02')),('gold3','Brass urn','metal antique vase','f','Little things',PF('brass_vase_03')),('gold4','Engraved brass vase','metal antique','f','Little things',PF('brass_vase_04')),('v4','Speckled vase','vase ceramic pot','f','Little things',PF('ceramic_vase_04')),('whale','Bronze whale','statue sculpture beach sea','f','Little things',PF('bronze_whale_statue',k=.4)),('catst','Stone cat','statue sculpture garden','f','Little things',PF('concrete_cat_statue')),('gnome','Garden gnome','statue patio','f','Little things',PF('garden_gnome')),('mantc','Mantel clock','time antique','f','Little things',PF('mantel_clock_01')),('grcl','Grandfather clock','time antique tall','f','Little things',PF('vintage_grandfather_clock_01')),('shell','Seashell','beach sea decoration','f','Little things',PF('lambis_shell')),('magni','Magnifying glass','desk detective','f','Little things',PF('magnifying_glass_01')),('micro2','Microscope','science desk','f','Little things',PF('vintage_microscope')),('spfr1','Black photo frame','picture shelf','f','Little things',PF('standing_picture_frame_01')),('spfr2','White photo frame','picture shelf','f','Little things',PF('standing_picture_frame_02')),('carvp','Carved wood plate','dish decoration','f','Little things',PF('carved_wooden_plate')),('spinw','Spinning wheel','antique yarn','f','Little things',PF('spinning_wheel_01',max=30000)),
('dartb','Dartboard','game sport wall','w','Wall art',PF('dartboard')),('blkar','White framed photo','picture frame wall','w','Wall art',PF('hanging_picture_frame_02')),('ovmir','Oval framed photo','picture mirror wall','w','Wall art',PF('hanging_picture_frame_03')),('telcl','Telephone wall clock','time retro phone','w','Wall art',PF('vintage_telephone_wall_clock')),('chalk','Chalkboard','easel kids school standing','f','Kids',PF('standing_chalkboard_01')),('duck','Rubber duck','toy bath bathroom','f','Kids',PF('rubber_duck_toy')),
('bbat','Baseball bat','sport','f','Stuff',PF('baseball_bat')),('bindr','Leather notebook','school desk office paper','f','Stuff',PF('binder_notebook',sel=lambda n,c:n=='Cube.003')),('stapl','Stapler','desk office','f','Stuff',PF('vintage_stapler')),('statn','Desk supplies','pens scissors ruler school','f','Stuff',PF('stationery_supplies')),('tapem','Tape measure','tools','f','Stuff',PF('measuring_tape_01')),('postc','Postcards','travel mail','f','Stuff',PF('postcard_set_01',rx=1)),('therm','Vacuum bottle','drink bottle','f','Stuff',PF('plastic_thermos')),('therm2','Travel flask','drink bottle','f','Stuff',PF('modified_thermos')),('wcan','Watering can','garden plants patio','f','Stuff',PF('watering_can_metal_01')),('bucke','Wooden bucket','cleaning garden','f','Stuff',PF('wooden_bucket_01')),('broom','Straw broom','cleaning laundry','f','Stuff',PF('wooden_broom')),('broom2','Broom','cleaning laundry','f','Stuff',PF('plastic_broom')),('dustp','Dustpan','cleaning laundry','f','Stuff',PF('dustpan')),('clean2','Cleaner bottle','cleaning laundry','f','Stuff',PF('multi_cleaner_bottle')),
('thrpl','Zigzag pillows','cushion couch','f','Soft things',PF('throw_pillows_01')),
('avoc','Avocado','fruit produce refrigerator','f','Food',PF('food_avocado_01',max=5000)),('ginge','Ginger','produce cooking','f','Food',PF('food_ginger_01',k=.25,max=5000)),('lych','Lychee','fruit produce','f','Food',PF('food_lychee_01',max=5000)),('pear','Pear','fruit produce refrigerator','f','Food',PF('food_pears_asian_01',sel=lambda n,c:n.endswith('01c'),max=4000)),('pomeg','Pomegranate','fruit produce refrigerator','f','Food',PF('food_pomegranate_01',max=5000)),('swpot','Sweet potato','vegetable produce pantry','f','Food',PF('sweet_potato',max=5000)),('onion','Yellow onion','vegetable produce pantry','f','Food',PF('yellow_onion',max=5000)),('buns','Bread roll','bread bakery pantry','f','Food',PF('hamburger_buns',sel=lambda n,c:n=='mesh.023')),('ccake','Carrot cake','dessert bakery sweets','f','Food',PF('carrot_cake')),
('teas1','China sugar bowl','tea set antique','f','Dishes',PF('tea_set_01',sel=lambda n,c:n in('Circle.001','Circle.005'))),('teas2','China teacup','tea set antique china','f','Dishes',PF('tea_set_01',sel=lambda n,c:n=='Circle.003')),('teas3','Dessert plate','dish antique china','f','Dishes',PF('tea_set_01',sel=lambda n,c:n=='Circle.023')),('gobl','Brass goblets','cup antique dining','f','Dishes',PF('brass_goblets')),('brpan','Brass pan','cooking kitchen antique','f','Dishes',PF('brass_pan_01')),('brpot','Brass pot','cooking kitchen antique','f','Dishes',PF('brass_pot_01')),('brpo2','Brass pot with lid','cooking kitchen antique','f','Dishes',PF('brass_pot_02')),('jug','Flowered pitcher','pitcher rustic','f','Dishes',PF('jug_01')),('bowl2','Carved wood bowl','fruit rustic','f','Dishes',PF('wooden_bowl_02')),('wspoo','Wooden spoon','cooking utensil','f','Dishes',PF('wooden_spoon')),
('psuc2','Rosette succulent','plant pot small shelf','f','Plants',PF('cheiridopsis_succulent',sel=lambda n,c:n.startswith('Icosphere.004'),pot=(.055,.08,.45))),('pperi','Periwinkle','plant pot flower','f','Plants',PF('periwinkle_plant',sel=lambda n,c:n=='tree.048',pot=(.085,.14,.8))),('plntb','Planter box','plant patio garden','f','Plants',PF('planter_box_01')),('plntb2','Long planter box','plant patio garden','f','Plants',PF('planter_box_02')),('potcl','Clay planter','pot garden patio empty','f','Plants',PF('planter_pot_clay')),
]
import kit2;NEWK={k[0] for k in kit2.KIT2};C+=kit2.KIT2
import kitcar,garage,kitveh;C+=kitcar.CAR+garage.GAR+kitveh.VEH+kitveh.HID;NEWK|={c[0] for c in kitveh.VEH+kitveh.HID}
import kit15,kit16,kit17;C+=[] if __import__("os").environ.get("HOLD") else kit15.KIT15+kit16.KIT16+kit17.KIT17
MOVE=dict(Food='apple lemon lime kiwi banan milk cereal cereal2 cracker pasta jarp jarc jarr cake crois',Dishes='plates bowls glass pan pot mug kettle pota board bowl',Rugs='rugw rugj rugr',Music='uke boom keybd turnt recds speak pbench');MV={i:g for g,l in MOVE.items() for i in l.split()}
have=set();D=[]
for c in C[::-1]:   # the newer version of a piece wins
    if c[0] not in have:have.add(c[0]);D.append(c if c[0] not in MV else (*c[:4],MV[c[0]],*c[5:]))
C=D[::-1]
# hanging lamps on a short chain, for low rooms: the plain length of chain or rod is taken out of the long one
SHC='cd_oni ironl ironc cage ch_pnd tu_ch2 tu_lan sw_lan ky_rnd ri_lan ri_ln2 lo_ant eg_lan da_lam gr_hal ko_lan ct_enam on_pnd og_lam ps_chd pr_pen no_gas sp_chd ar_lmp ky_pen bellp'.split()
def short(m,keep=.07):
    P=np.concatenate([np.asarray(q[0]) for l in m.p.values() for q in l]);hi,lo=P[:,1].max(),P[:,1].min();T=np.concatenate([np.stack([t[:,:,1].min(1),t[:,:,1].max(1),abs(t[:,:,[0,2]]).max((1,2))],1) for l in m.p.values() for q in l if len(q[1]) for t in[np.asarray(q[0])[np.asarray(q[1])[:,:3]]]])
    n=200;st=(hi-lo)/n;W=[(lambda q:q[:,2].max() if len(q) else 0)(T[(T[:,1]>hi-(k+1)*st)&(T[:,0]<hi-k*st)]) for k in range(n)];a=next(k for k in range(n) if W[k]<.034);b=a
    while b<n and W[b]<.034:b+=1
    y1,y0=hi-a*st-.004,hi-b*st+.004;d=max(0,y1-y0-keep);f=lambda y:np.where(y>=y1,y-d,np.where(y>y0,y0+(y-y0)*(y1-y0-d)/(y1-y0),y))
    for l in m.p.values():
        for j,q in enumerate(l):Q=np.array(q[0],float);Q[:,1]=f(Q[:,1]);l[j]=(Q,*q[1:])
    m.cut=d;return m
_s={c[0]:c for c in C};C+=[(i+'_c',_s[i][1]+', on a short chain',_s[i][2]+' low ceiling',*_s[i][3:5],lambda i=i:short(_s[i][5]()),*_s[i][6:7]) for i in SHC]
kit2.LAMP.update({i+'_c':(lambda L:L if L[0]>=0 else (L[0]+short(_s[i][5]()).cut,*L[1:]))(kit2.LAMP[i]) for i in SHC if i in kit2.LAMP})
import opener   # cabinets, desks, chests and ovens: their open selves are made out of the closed ones
OPN=set(json.load(open('opn.json')));_have={c[0] for c in C}
def _opn(c):
    if c[0] in opener.OWN:
        o=opener.OWN[c[0]]();P=np.concatenate([q[0] for l in c[5]().p.values() for q in l]);o.sh=(P.min(0),P.max(0));o.pull=[];o.rows=getattr(o,'rows',[]);return o
    r=c[5]();return r if not isinstance(r,K.M) else opener.opened(r,c[1],**dict(opener.INFO.get(c[0],{}),id=c[0]))
C+=[(c[0]+'_o','','',c[3],c[4],lambda c=c:_opn(c),*c[6:7]) for c in C if c[0] in OPN and c[0]+'_o' not in _have]
_o=[c[0] for c in C]
# sets that can be taken apart: how many objects (the biggest pieces lead), or which material leads; then what one is called
SETS=dict(tees=(10,'T-shirt'),jeans=(4,'Pair of jeans'),sweat=(2,'Sweater'),towel=(6,'Towel'),towelr=(3,'Rolled towel'),noteb=('paper','Notebook'),cards=(3,'Card deck'),boots=(4,'Rubber boot'),pads=(10,'Note pad'),statn=('touch','Desk supply'),postc=(20,'Postcard'),milk=(4,'Food carton'),plates=(6,'Plate'),bowls=(4,'Bowl'),mixbo=(3,'Mixing bowl'),caniset=(3,'Canister'),gobl=(3,'Goblet'),yogs=(4,'Yogurt'),soda6=(6,'Soda can'),spark=(6,'Sparkling water'),tomat=(3,'Tomato'),cucum=(2,'Cucumber'),cansn=(3,'Can of soup'),cansb=(3,'Can of beans'),cansv=(5,'Can'),cupck=(4,'Cupcake'),bagel=(4,'Everything bagel'),bagas=(4,['Everything bagel','Bagel','Bagel','Bagel']),bagmt=(4,'Montreal bagel'),donut=(6,['Plate']+['Donut']*5),cooki=(8,['Plate']+['Cookie']*7),polish=(6,'Nail polish'),shamp=(2,['Shampoo','Conditioner']),sneak=(2,'Sneaker'),dumbb=('pairs','Dumbbell'),recds=(18,'Record'),blocks=(6,'Block'),thrpl=(2,'Zigzag pillow'),bookr=(9,'Book'),bookr2=(6,'Book'),ency=(4,'Encyclopedias'),books=('paper','Book'),books2=('paper','Book'),booken=(18,'Book'),placeset=('touch','Place setting piece'),gloves=(2,'Glove'),kbm=('xhalf',['Keyboard','Mouse']),gallw=('pic','Framed photo'))
PRE={}
MM=dict(htee='cotton',hkid='cotton',hshirt='cotton',hdenj='denim',hknit='knit',hhood='cotton',hcard='knit',hblaz='wool',htrou='wool',hjean='denim',hshor='cotton',hskir='cotton',hsund='cotton',hgown='cotton',hbag='canvas',hgwood='oak',hgset='oak',hgvel='velvet',hgplas='plas',hgsat='cotton',dinc='gingm',dincp='linen',dincr='linen',osofa='linen',osofa3='linen',olounge='linen',ochair='linen',slounge='linen',umbp='linen',umbb='linen',adir='enamel',kgrill='enamel',surfb='enamel',cooler='enamel',cornh='enamel',grandp='enamel',babyg='enamel',piano='enamel',toypi='enamel',fan3='blade',airf='plas',lbask='plas',deterg='plas',sneak='canvas',dumbb='plas',umbst='enamel',printr='plas',spray2='plas',yogam='plas',bento='plas',lunchb='plas')
PHL={'chan2':(0,2.4),'chan3':(0,2.6),'chanl':(0,2.2),'chanc':(0,2.0),'diya':(0,.6),'indpl':(1,2.2),'indwl':(0,.9),'indws':(0,.9),'pipel':(0,.8),'oill':(0,.35),'brlan':(0,.12),'wolan':(0,.12),'brcan':(0,.12)}
kit2.LAMP.update({i+'_o':kit2.LAMP[i] for i in OPN if i in kit2.LAMP})
MM.update({c[0]:'gloss' for c in kitcar.CAR+kitveh.VEH+kitveh.HID[:1]})
MM.update(json.load(open('kmain.json')));MM.update({i:'leather' for i in 'morrs morrr settl setts misdc misda frcha frcar savon cfots mbars'.split()});MM.update({i:'oak' for i in 'misbk canes'.split()});MM.update(kit2.KM21);MM.update(kit2.KM79);MM.update(kit2.KM80);MM.update(kit2.KM22);MM.update(kit2.KM23);MM.update(kit2.KM24);MM.update(kit2.KM25);MM.update(kit2.KM26);MM.update(kit2.KM27);MM.update(kit2.KM28);MM.update(kit2.KM29);MM.update(kit2.KM30);MM.update(kit2.KM31);MM.update(kit2.KM32);MM.update(kit2.KM33);MM.update(kit2.KM34);MM.update(kit2.KM35);MM.update(kit2.KM36);MM.update(kit2.KM37);MM.update(kit2.KM38);MM.update(kit2.KM39);MM.update(kit2.KM40);MM.update(kit2.KM41);MM.update(kit2.KM42);MM.update(kit2.KM43);MM.update(kit2.KM44);MM.update(kit2.KM45);MM.update(kit2.KM46);MM.update(kit2.KM47);MM.update(kit2.KM48);MM.update(kit2.KM49);MM.update(kit2.KM50);MM.update(kit2.KM52);MM.update(kit2.KM53);MM.update(kit2.KM54);MM.update(kit2.KM55);MM.update(kit2.KM56);MM.update(kit2.KM57);MM.update(kit2.KM58);MM.update(kit2.KM59);MM.update(kit2.KM60);MM.update(kit2.KM61);MM.update(kit2.KM62);MM.update(kit2.KM64);MM.update(kit2.KM65);MM.update(kit2.KM66);MM.update(kit2.KM67);MM.update(kit2.KM68);MM.update(kit2.KM69)   # STYLE12: what takes the color;MM.update(kit2.KM71);MM.update(kit2.KM74)
MM.update({i+'_o':MM[i] for i in OPN if i in MM});MM.update({i+'_c':MM[i] for i in SHC if i in MM})
def build(c):
    id,nm,wd,kind,grp,fn=c[:6];tn=c[6] if len(c)>6 else None;r=fn();parts=[];tex=0
    if isinstance(r,list):src=r;ph=False
    elif isinstance(r,K.M):
        src=r.parts();ph=False
        if id in NEWK:
            for p in src:
                if p['mat'] in('plas','gloss','card','petal','matte','leafm','neon','led'):p['C']=np.clip(p['C'],0,None)**(1.12 if p['mat']=='leafm' else 1.35)
    else:
        _,n,k=r;ph=True;src=[];seen={};mx=k.get('max',18000)
        for p in load(n):
            mp=[v for q,v in k.get('map',{}).items() if q in (p['mat'].name or '').lower().replace(n.lower(),'')]
            if not mp and ('glass' in (p['mat'].name or '').lower().replace(n.lower(),'') and n!='modern_ceiling_lamp_01' or 'flame' in (p['mat'].name or '')):continue
            p['mp']=mp
            c0=p['P'].mean(0)
            if 'sel' in k and not k['sel'](p['name'],c0):continue
            src.append(p)
        tot=sum(len(p['F']) for p in src);Q=np.concatenate([p['P'] for p in src]);lo,hi=Q.min(0),Q.max(0);s=k.get('k',1);cn,sn=np.cos(k.get('ry',0)),np.sin(k.get('ry',0));R=np.array([[cn,0,sn],[0,1,0],[-sn,0,cn]]);R=R@np.array([[1,0,0],[0,0,1],[0,-1,0]]) if 'rx' in k else R;piv=np.array([(lo[0]+hi[0])/2,lo[1],(lo[2]+hi[2])/2])
        if 'pot' in k: q=Q[Q[:,1]<lo[1]+.06];piv=np.array([q[:,0].mean(),lo[1],q[:,2].mean()])
        big=max(hi-lo)*s;nm_=len({q['mat'].name for q in src})
        for p in list(src):
            P,N,U,A,F=simp(p['P'],p['N'],p['U'],np.ones((len(p['P']),3)),p['F'],max(60,int(mx*len(p['F'])/tot)));P=(P-piv)*s@R.T;N=N@R.T
            if 'pot' in k:P=P*k['pot'][2]+[0,k['pot'][1]*.9-.012,0]
            if p['mp']:p.update(P=P,N=N,U=U,C=A,F=F,mat=p['mp'][0]);continue
            m=p['mat']
            if 'base' in k:m.baseColorFactor=[*k['base'],255];m.roughnessFactor=k.get('rough',.6);m.metallicFactor=k.get('metal',0.)
            if 'paint' in k:A=k['paint'](P)
            ap=f'dl/{n}/alpha.png';cut=Image.open(ap) if os.path.exists(ap) and 'bark' not in m.name and '_pot' not in m.name.replace(n,'') else False;key=m.name
            if key not in seen:
                seen[key]=f'{id}{tex}';tex+=1;simple=m.baseColorTexture is None;texset(m,8 if simple and m.normalTexture is None else 1024 if big>1.1 and nm_<4 else 512,cut,seen[key])
            p.update(P=P,N=N,U=U,C=A,F=F,mat='@'+seen[key]+('!' if cut else ''))
            if 'cloth' in k:   # reupholster a scanned seat: its cushion becomes a real cloth part
                y0,y1,hx,z0,cm,cc=k['cloth'];Q=P[F].mean(1);u=(Q[:,1]>y0)&(Q[:,1]<y1)&(np.abs(Q[:,0])<hx)&(Q[:,2]>z0);iu,inv=np.unique(F[u],return_inverse=True)
                src.append(dict(P=P[iu],N=N[iu],U=P[iu][:,[0,2]]*1.0,C=np.tile(np.array(cc,float),(len(iu),1)),F=inv.reshape(-1,3),mat=cm,mp=(cm,)));p['F']=F[~u]
        if 'pot' in k:src+=K.pot(k['pot'][0],k['pot'][1]).parts()
        g={}
        for p in src:g.setdefault(p['mat'],[]).append(p)
        src=[]
        for mt,l in g.items():
            o=0;fs=[]
            for p in l:fs.append(p['F']+o);o+=len(p['P'])
            src.append(dict(mat=mt,F=np.concatenate(fs),**{a:np.concatenate([p[a] for p in l]) for a in 'PNUC'}))
        if id=='mirg':   # the glass becomes a real mirror
            p=src[0];F=p['F'];P=p['P'];n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);ar=np.linalg.norm(n,axis=1);n/=ar[:,None]+1e-12;z=P[F][:,:,2].mean(1);fr=n[:,2]>.99;z0=z[fr][np.argmax(ar[fr])];gl=fr&(abs(z-z0)<.0012)&(ar>.0004);print('glass faces',gl.sum(),'area',ar[gl].sum()/2)
            f=F[gl];use,inv=np.unique(f,return_inverse=True);N=np.zeros((len(use),3));N[:,2]=1;src=[dict(p,F=F[~gl]),dict(mat='mirror',F=inv.reshape(-1,3),P=P[use],N=N,U=P[use][:,:2],C=np.ones((len(use),3)))]
    if id in LEAN:src=lean(id,src)
    P=np.concatenate([p['P'] for p in src]);lo,hi=P.min(0),P.max(0);sh=np.zeros(3)
    if kind=='d':sh=np.zeros(3)
    elif kind=='w':sh=-np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]])
    elif kind=='c':sh=-np.array([(lo[0]+hi[0])/2,hi[1],(lo[2]+hi[2])/2])
    elif id in kit2.KEEP7:sh=np.zeros(3)
    elif not ph or 1:sh=-np.array([(lo[0]+hi[0])/2 if 'pot' not in str(r) else 0,lo[1],(lo[2]+hi[2])/2 if 'pot' not in str(r) else 0])
    if id in KID:sh[0]=0;sh[2]=-lo[2] if kind=='w' else 0
    if hasattr(r,'rows'):a,b=r.sh;sh=np.zeros(3) if id[:-2] in kit2.KEEP7 and kind!='w' else -np.array([(a[0]+b[0])/2,(a[1]+b[1])/2 if kind=='w' else a[1],a[2] if kind=='w' else (a[2]+b[2])/2])   # it stands where the closed one stood
    for p in src:p['P']=p['P']+sh
    P=P+sh;lo,hi=lo+sh,hi+sh;o=0;Fa=[];PRE[id]=sh
    kept=[{k:(v.copy() if hasattr(v,'copy') else v) for k,v in p.items()} for p in src] if id in SETS else None
    for p in src:Fa.append(p['F']+o);o+=len(p['P'])
    Fa=np.concatenate(Fa);N=np.concatenate([p['N'] for p in src]);occ=ao(P,N,Fa,kind in 'wc') if id[:4]!='drga' else np.ones(len(P));soft=grp in('Seating','Beds') and id not in('barst','stool')
    pl=id[0]=='p' and grp=='Plants';lv=[] if kind in 'dh' and grp in('Clothes','Doors') or grp in('Soft things','Plants','Lamps','Rugs','Fences','Outdoor lights','Roof') and id not in('throw',) or id in kit2.TREES7 or id in kit2.SINK else levels(P,Fa,soft);blob=b'';meta=[];o=0;span=np.maximum(hi-lo,1e-5)
    for p in src:
        n=len(p['P']);U=p['U'];ulo,uhi=U.min(0),U.max(0);us=np.maximum(uhi-ulo,1e-6);nn=np.where(np.linalg.norm(p['N'],axis=1,keepdims=True)<.5,[[0,1.,0]],p['N']);l1=np.abs(nn).sum(1,keepdims=True)+1e-9;q=nn/l1;e=q[:,[0,2]].copy();neg=q[:,1]<0;e[neg]=((1-np.abs(q[:,[2,0]]))*np.where(q[:,[0,2]]>=0,1,-1))[neg]
        F=p['F'][:,::-1].astype(np.uint32);big=n>65535
        if p['mat'].startswith(('@art','@paint10','@paint20')) or p['mat'].startswith('pic_') and grp!='Rugs' and (kind=='w' or n<=16):occ[o:o+n]=1   # a flat picture: its corners sit under the frame, the picture itself is not in shade
        b=np.round((p['P']-lo)/span*65535).astype('<u2').tobytes()+np.round((e*.5+.5)*65535).astype('<u2').tobytes()+np.round((U-ulo)/us*65535).astype('<u2').tobytes()+np.round(np.clip(np.column_stack([np.clip(p['C'],0,1.0),occ[o:o+n]]),0,1)*255).astype('u1').tobytes();b+=b'\0'*(-len(b)%4);b+=F.astype('<u4').tobytes();o+=n
        meta.append(dict(m=p['mat'],n=n,i=int(F.size),u=[float(x) for x in(*ulo,*us)]));blob+=b
    L=[]
    for l in lv:c_=l.pop('c');L.append(l);blob+=c_.tobytes();
    # soft contact shadow: how much sky the ground under and around the piece loses
    if kind in 'fh' and hi[1]>.02 and grp!='Roof' and id not in kit2.SINK:
        pad=.35 if max(span[0],span[2])>.35 else .12;W=[lo[0]-pad,lo[2]-pad,span[0]+2*pad,span[2]+2*pad];r_=48;X,Z=np.meshgrid(W[0]+(np.arange(r_)+.5)/r_*W[2],W[1]+(np.arange(r_)+.5)/r_*W[3]);O=np.stack([X.ravel(),0*X.ravel()-.001,Z.ravel()],1);s=rs.EmbreeScene();TriangleMesh(s,(P+[0,.002,0])[Fa].astype('f4'));acc=np.zeros(len(O));rg=np.random.RandomState(0)
        for k in range(160):
            rr=np.sqrt((k+.5)/160);ph_=2*pi*(k*.618+rg.rand(len(O))*.05);D=np.stack([rr*np.cos(ph_),np.full(len(O),np.sqrt(1-rr*rr)),rr*np.sin(ph_)],1).astype('f4');t=s.run(O.astype('f4'),D,query='DISTANCE');acc+=np.clip(np.minimum(t,9)/1.1,0,1)
        v=acc/160;ed=np.minimum(np.minimum((X-W[0])/pad,(W[0]+W[2]-X)/pad),np.minimum((Z-W[1])/pad,(W[1]+W[3]-Z)/pad)).ravel();v=1-(1-v)*np.clip(ed*2,0,1);sha=np.round(v*255).astype('u1')
    else:W=None;sha=np.zeros(0,'u1')
    hd=json.dumps(dict(lo=[float(x) for x in lo],sp=[float(x) for x in span],parts=meta,levels=L,shw=None if W is None else [float(x) for x in W],shr=48,**(dict(pull=[[round(q[0]+float(sh[1]),3),round(q[1]+float(sh[1]),3),*q[2:]] for q in r.pull]) if getattr(r,'pull',None) else {}))).encode();raw=struct.pack('<I',len(hd))+hd;raw+=b'\0'*(-len(raw)%4)+blob+sha.tobytes();open(f'raw/{id}.bin','wb').write(zlib.compress(raw,9))
    e=dict(id=id,n=nm,w=wd,k=kind,g=grp,s=[round(float(x),3) for x in span])
    if tn:e['t']=tn
    if id.endswith('_o') or not nm or id[:3]=='gc_':e['h']=1
    if id in kit2.ZS:e['zs']=kit2.ZS[id]
    if id[:2]=='rp' and len(id)==4:e['cw']=[[*w,n_,id[:3]+k] for (k,w),n_ in zip(RCW.items(),('Ruby and gold','Ivory and sage','Emerald and gold','Midnight and copper','Rose and gray','Saffron and terracotta'))]   # the other colours of the same rug
    lm=kit2.LAMP.get(id) or PHL.get(id)
    if lm:
        q=[p['P'] for p in src if p['mat'] in('glow','neon')];q=np.concatenate(q) if q else None;b=(q.min(0)+q.max(0))/2 if q is not None else np.array([(lo[0]+hi[0])/2,lo[1]+(hi[1]-lo[1])*(.45 if kind!='f' else .5 if lm[1]<.2 else .8),(lo[2]+hi[2])/2])
        if id=='brcan':b[1]=hi[1]+.012
        if id in('brlan','wolan'):b[1]=lo[1]+.4*(hi[1]-lo[1])
        if id=='gr_hal':b[1]=lo[1]-.012   # below its brass foot, which would shade the whole room
        if lm[0]==1 and q is not None:b[1]=q[:,1].min()-.004
        e['l']=[round(float(x),4) for x in b]+[lm[0],lm[1]]
    if id in kit2.YARD7:e['yd']=kit2.YARD7[id]
    if id in kit2.FENCE:e['fn']=kit2.FENCE[id.replace('_o','')]
    if id in MM:e['mm']=MM[id]
    if id in kit2.HSPOT:e['hs']=[round(float(x),4) for x in np.array(kit2.HSPOT[id])+PRE[id]]
    if id in kit2.RODS:e['pg']=[round(float(x),4) for q in kit2.RODS[id] for x in np.array(q)+PRE[id]]
    H_=kit2.HPEG;sh_=lambda q:[round(float(x),4) for x in np.array(q)+PRE[id]]
    if id in H_['h']:a,b,c=H_['h'][id];e['ph']=[round(float(a+PRE[id][1]),4),round(float(b+PRE[id][2]),4),round(float(c+PRE[id][1]),4)]   # a hat: where a peg and where a stand holds it
    if id in H_['k']:e['pk']=[round(float(H_['k'][id][0]+PRE[id][2]),4)]+[x for q in H_['k'][id][1] for x in sh_(q)]
    if id in H_['s']:e['pt']=sh_(H_['s'][id])
    if id in kit2.FEAST_:e['fe']=kit2.FEAST_[id]   # belongs to a holiday or tradition
    if id in kit2.RIT_:e['rt']=2 if id=='hj_mez' else 1   # used in a ritual: never on the floor; 2 on a doorpost
    if id in kit2.MIRR:e['mi']=kit2.MIRR[id]
    if kept:
        import split;e['sp']=[];ch=[];done=[]
        for j,(g,name) in enumerate(split.pieces(kept,SETS[id],id)):
            q=np.concatenate([p['P'] for p in g]);key=(name,tuple((p['mat'],len(p['P'])) for p in g),tuple(np.round(q.max(0)-q.min(0),3)),tuple(np.round(np.concatenate([p['C'] for p in g]).mean(0),2)));kid=next((d[1] for d in done if d[0]==key and not ph),None)
            if kid is None:
                kid=f'{id}-{j}';k2,_=build((kid,name,'',kind,grp,lambda g=g:[dict(p) for p in g],tn));k2['h']=1;ch.append(k2);PRE[key]=PRE[kid]
                if id in MM:k2['mm']=MM[id]
                done.append((key,kid))
            a=np.array([(q[:,0].min()+q[:,0].max())/2,(q[:,1].min()+q[:,1].max())/2 if kind=='w' else q[:,1].min(),q[:,2].min() if kind=='w' else (q[:,2].min()+q[:,2].max())/2]);e['sp'].append([kid,*[round(float(x),4) for x in a]])
        e['_ch']=ch
    return e,f"{id}:{sum(len(p['F']) for p in src)}t/{len(L)}L/{os.path.getsize(f'raw/{id}.bin')//1024}K"
def safe(i):
    c=C[i]
    try:return build(c)
    except Exception as e:
        import traceback;return None,'ERR '+c[0]+' '+traceback.format_exc()[-300:]
def mats_of(i):   # the materials named in a model's header
    import glob,re
    out=set()
    for f in [f'raw/{i}.bin',f'site/items/{i}.bin']:
        if os.path.exists(f):
            b=open(f,'rb').read()
            if b[:1]==b'x':
                import zlib;b=zlib.decompress(b)
            n=int.from_bytes(b[:4],'little');h=json.loads(b[4:4+n]);out|={'"%s"'%p['m'] for p in h['parts'] if p['m'][0]!='@'};break
    return out
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='join':
        old={e['id']:e for e in json.load(open('site/catalog.json'))};old.update({k:v for f in sorted(os.listdir('parts')) for k,v in json.load(open('parts/'+f)).items()});K_=[old[i] for i in _o if i in old]+[old[i] for i in sorted({q[0] for e in old.values() if e['id'] in _o for q in e.get('sp',[])})]
        for e,c in((old[c[0]],c) for c in C if c[0] in old):e.update(n=c[1],w=c[2],g=c[4]);c[0] in MM and e.update(mm=MM[c[0]])
        K_=[e for e in K_ if e['id'][:3]!='mk_'];_i=[e['id'] for e in K_].index('booktall');K_[_i:_i]=[dict(e) for e in MK];import meta,mirrors;meta.tag(K_);mirrors.tag([e for e in K_ if e['id'][:3]!='mk_']);import re;_g=set(re.findall(r"'([^']+)'",open('web/kinds.js').read().split('const T=')[0]));_b={e['g'] for e in K_}-_g;assert not _b,f'categories the item list does not show: {_b}';json.dump(K_,open('site/catalog.json','w'),separators=(',',':'));print(len(K_),'in catalog; missing',[i for i in _o if i not in old]);sys.exit()
    L=[i for i,c in enumerate(C) if len(sys.argv)<2 or c[0] in sys.argv[1:]]
    with Pool(4) as p:R=p.map(safe,L,chunksize=1)
    R+=[(k,'') for r in R if r[0] for k in r[0].pop('_ch',[])]
    _m=json.load(open('site/mats.json'));_x={(r[0]['id'],q[1:-1]) for r in R if r[0] for q in mats_of(r[0]['id'])if q[1:-1] not in _m};assert not _x,f'materials that do not exist: {_x}'
    ids=[r[0]['id'] for r in R if r[0]];import subprocess;subprocess.run(['node','slim.mjs',*ids]) if ids else 0;subprocess.run([sys.executable,'zfix.py',*ids]) if ids else 0;subprocess.run([sys.executable,'clocks.py',*ids]) if ids else 0;subprocess.run([sys.executable,'flow.py',*ids]) if ids else 0;subprocess.run([sys.executable,'titles.py',*ids],stdout=subprocess.DEVNULL) if ids else 0   # raw/ keeps the full models, the game gets the light ones
    print(' '.join(r[1] for r in R if 'ERR' in r[1] or len(R)<30));os.makedirs('parts',exist_ok=True);json.dump({r[0]['id']:r[0] for r in R if r[0]},open(f'parts/{int(__import__("time").time()*1000)}.json','w'))
    if len(sys.argv)>1 and sys.argv[1]=='part':pass
    if len(sys.argv)<2:json.dump([r[0] for r in R if r[0]],open('site/catalog.json','w'),separators=(',',':'))
