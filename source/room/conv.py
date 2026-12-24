"""Turns every catalogue piece into items/<id>.bin (+ textures) and writes catalog.json"""
import sys,json,struct,zlib,os,numpy as np,meshoptimizer as mo,make as K; from make import pi
from gl import load,Image; from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh; from multiprocessing import Pool
PF=lambda n,**k:lambda:('ph',n,k)
FAB=['#d9d2c5','#8f9a8b','#6d7f92','#3c4757','#b98b7a','#a9a39b','#57524e','#c9a66b','#7d4a45','#efece6']
WOODW=['#ffffff','#2b2c2e','#8d9a8c','#46566b','#d8cfc0']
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
('paint1','Gold frame painting','picture art frame wall landscape','w','Wall art',PF('fancy_picture_frame_01')),
('paint2','Ornate painting','picture art frame wall city gold','w','Wall art',PF('fancy_picture_frame_02')),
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
import kit;KID={k[0] for k in kit.KIT};C+=kit.KIT+[('bedt','Twin bed','single bed teen kid','f','Beds',lambda:K.bed(1.05),['#8f9a8b','#d9d2c5','#6d7f92','#c79a96','#b38a45','#57524e'])]
def build(c):
    id,nm,wd,kind,grp,fn=c[:6];tn=c[6] if len(c)>6 else None;r=fn();parts=[];tex=0
    if isinstance(r,K.M): src=r.parts();ph=False
    else:
        _,n,k=r;ph=True;src=[];seen={};mx=k.get('max',18000)
        for p in load(n):
            if 'glass' in (p['mat'].name or '').lower() and n!='modern_ceiling_lamp_01' or 'flame' in (p['mat'].name or ''):continue
            c0=p['P'].mean(0)
            if 'sel' in k and not k['sel'](p['name'],c0):continue
            src.append(p)
        tot=sum(len(p['F']) for p in src);Q=np.concatenate([p['P'] for p in src]);lo,hi=Q.min(0),Q.max(0);s=k.get('k',1);cn,sn=np.cos(k.get('ry',0)),np.sin(k.get('ry',0));R=np.array([[cn,0,sn],[0,1,0],[-sn,0,cn]]);piv=np.array([(lo[0]+hi[0])/2,lo[1],(lo[2]+hi[2])/2])
        if 'pot' in k: q=Q[Q[:,1]<lo[1]+.06];piv=np.array([q[:,0].mean(),lo[1],q[:,2].mean()])
        big=max(hi-lo)*s;nm_=len({q['mat'].name for q in src})
        for p in src:
            P,N,U,A,F=simp(p['P'],p['N'],p['U'],np.ones((len(p['P']),3)),p['F'],max(60,int(mx*len(p['F'])/tot)));P=(P-piv)*s@R.T;N=N@R.T
            if 'pot' in k:P=P*k['pot'][2]+[0,k['pot'][1]*.9-.012,0]
            m=p['mat'];ap=f'dl/{n}/alpha.png';cut=Image.open(ap) if os.path.exists(ap) and 'bark' not in m.name and '_pot' not in m.name.replace(n,'') else False;key=m.name
            if key not in seen:
                seen[key]=f'{id}{tex}';tex+=1;simple=m.baseColorTexture is None;texset(m,8 if simple else 1024 if big>1.1 and nm_<4 else 512,cut,seen[key])
            p.update(P=P,N=N,U=U,C=A,F=F,mat='@'+seen[key]+('!' if cut else ''))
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
    P=np.concatenate([p['P'] for p in src]);lo,hi=P.min(0),P.max(0);sh=np.zeros(3)
    if kind=='w':sh=-np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]])
    elif kind=='c':sh=-np.array([(lo[0]+hi[0])/2,hi[1],(lo[2]+hi[2])/2])
    elif not ph or 1:sh=-np.array([(lo[0]+hi[0])/2 if 'pot' not in str(r) else 0,lo[1],(lo[2]+hi[2])/2 if 'pot' not in str(r) else 0])
    if id in KID:sh[0]=0;sh[2]=-lo[2] if kind=='w' else 0
    for p in src:p['P']=p['P']+sh
    P=P+sh;lo,hi=lo+sh,hi+sh;o=0;Fa=[]
    for p in src:Fa.append(p['F']+o);o+=len(p['P'])
    Fa=np.concatenate(Fa);N=np.concatenate([p['N'] for p in src]);occ=ao(P,N,Fa,kind in 'wc');soft=grp in('Seating','Beds') and id not in('barst','stool')
    pl=id[0]=='p' and grp=='Plants';lv=[] if grp in('Soft things','Plants','Lamps') and id not in('throw',) else levels(P,Fa,soft);blob=b'';meta=[];o=0;span=np.maximum(hi-lo,1e-5)
    for p in src:
        n=len(p['P']);U=p['U'];ulo,uhi=U.min(0),U.max(0);us=np.maximum(uhi-ulo,1e-6);nn=np.where(np.linalg.norm(p['N'],axis=1,keepdims=True)<.5,[[0,1.,0]],p['N']);l1=np.abs(nn).sum(1,keepdims=True)+1e-9;q=nn/l1;e=q[:,[0,2]].copy();neg=q[:,1]<0;e[neg]=((1-np.abs(q[:,[2,0]]))*np.where(q[:,[0,2]]>=0,1,-1))[neg]
        F=p['F'][:,::-1].astype(np.uint32);big=n>65535
        b=np.round((p['P']-lo)/span*65535).astype('<u2').tobytes()+np.round((e*.5+.5)*65535).astype('<u2').tobytes()+np.round((U-ulo)/us*65535).astype('<u2').tobytes()+np.round(np.clip(np.column_stack([np.clip(p['C'],0,1.0),occ[o:o+n]]),0,1)*255).astype('u1').tobytes();b+=b'\0'*(-len(b)%4);b+=F.astype('<u4').tobytes();o+=n
        meta.append(dict(m=p['mat'],n=n,i=int(F.size),u=[float(x) for x in(*ulo,*us)]));blob+=b
    L=[]
    for l in lv:c_=l.pop('c');L.append(l);blob+=c_.tobytes();
    # soft contact shadow: how much sky the ground under and around the piece loses
    if kind in 'fh' and hi[1]>.02:
        pad=.35 if max(span[0],span[2])>.35 else .12;W=[lo[0]-pad,lo[2]-pad,span[0]+2*pad,span[2]+2*pad];r_=48;X,Z=np.meshgrid(W[0]+(np.arange(r_)+.5)/r_*W[2],W[1]+(np.arange(r_)+.5)/r_*W[3]);O=np.stack([X.ravel(),0*X.ravel()-.001,Z.ravel()],1);s=rs.EmbreeScene();TriangleMesh(s,(P+[0,.002,0])[Fa].astype('f4'));acc=np.zeros(len(O));rg=np.random.RandomState(0)
        for k in range(160):
            rr=np.sqrt((k+.5)/160);ph_=2*pi*(k*.618+rg.rand(len(O))*.05);D=np.stack([rr*np.cos(ph_),np.full(len(O),np.sqrt(1-rr*rr)),rr*np.sin(ph_)],1).astype('f4');t=s.run(O.astype('f4'),D,query='DISTANCE');acc+=np.clip(np.minimum(t,9)/1.1,0,1)
        v=acc/160;ed=np.minimum(np.minimum((X-W[0])/pad,(W[0]+W[2]-X)/pad),np.minimum((Z-W[1])/pad,(W[1]+W[3]-Z)/pad)).ravel();v=1-(1-v)*np.clip(ed*2,0,1);sha=np.round(v*255).astype('u1')
    else:W=None;sha=np.zeros(0,'u1')
    hd=json.dumps(dict(lo=[float(x) for x in lo],sp=[float(x) for x in span],parts=meta,levels=L,shw=None if W is None else [float(x) for x in W],shr=48)).encode();raw=struct.pack('<I',len(hd))+hd;raw+=b'\0'*(-len(raw)%4)+blob+sha.tobytes();open(f'site/items/{id}.bin','wb').write(zlib.compress(raw,9))
    e=dict(id=id,n=nm,w=wd,k=kind,g=grp,s=[round(float(x),3) for x in span])
    if tn:e['t']=tn
    if id.endswith('_o'):e['h']=1
    return e,f"{id}:{sum(len(p['F']) for p in src)}t/{len(L)}L/{os.path.getsize(f'site/items/{id}.bin')//1024}K"
def safe(i):
    c=C[i]
    try:return build(c)
    except Exception as e:
        import traceback;return None,'ERR '+c[0]+' '+traceback.format_exc()[-300:]
if __name__=='__main__':
    L=[i for i,c in enumerate(C) if len(sys.argv)<2 or c[0] in sys.argv[1:]]
    with Pool(4) as p:R=p.map(safe,L,chunksize=1)
    print(' '.join(r[1] for r in R))
    if len(sys.argv)<2:json.dump([r[0] for r in R if r[0]],open('site/catalog.json','w'),separators=(',',':'))
