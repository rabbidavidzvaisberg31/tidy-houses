"""Real art: paintings from the Metropolitan Museum's open collection, in frames built here."""
import kit2; globals().update({k:v for k,v in kit2.__dict__.items() if not k.startswith('__')})
from kit2 import *
import json,os
GILT=(1.05,.86,.52)
def sweep(m,mat,W,H,pr,C=(1,1,1)):   # a mitred frame: profile of (distance out from the picture edge, height off the wall)
    pr=np.array(pr,float);n=len(pr)
    for k in range(4):
        L=(W,H)[k%2];D=(H,W)[k%2];a=k*pi/2;ax=np.array([np.cos(a),np.sin(a),0]);up=np.array([np.sin(a),-np.cos(a),0]);P=[];U=[];q=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))])
        for s in(-1,1):
            for i in range(n):P.append(ax*s*(L/2+pr[i,0])+up*(D/2+pr[i,0])+[0,0,pr[i,1]]);U.append((s*(L/2+pr[i,0]),q[i]))
        F=[]
        for i in range(n-1):F+=[[i,i+1,n+i],[n+i,i+1,n+i+1]]
        P=np.array(P);F=np.array(F);nn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
        if nn[:,2].sum()<0:F=F[:,::-1]
        m.add(mat,P,F,np.array(U),C)
def rope(m,mat,W,H,o,z,r,C):   # a row of beads along the frame
    for k in range(4):
        L=(W,H)[k%2]+2*o;D=(H,W)[k%2];a=k*pi/2;ax=np.array([np.cos(a),np.sin(a),0]);up=np.array([np.sin(a),-np.cos(a),0]);n=max(6,int(L/(r*2.6)))
        c=np.array([ax*(-L/2+L*(i+.5)/n)+up*(D/2+o)+[0,0,z] for i in range(n)]);b=np.array([[1,0,0],[0,1,0],[-1,0,0],[0,-1,0],[0,0,1]])*r;P=(c[:,None]+b).reshape(-1,3);F=(np.arange(n)[:,None,None]*5+np.array([[0,1,4],[1,2,4],[2,3,4],[3,0,4]])).reshape(-1,3);m.add(mat,P,F,P[:,:2]*4,C)
def art(i,w,h,fr):
    m=M();k=max(.6,min(1.5,(w*h)**.5/.8));cv='@art'+i
    def back(W,H,z=.004):quad(m,'card',W,H,(0,0,z),(.35,.28,.2))
    if fr=='gold':     # broad carved and gilded frame
        t=.075*k;sweep(m,'brass',w,h,[(-.004,.012),(0,.020),(.10*t,.026),(.16*t,.020),(.30*t,.024),(.52*t,.034*k+.008),(.70*t,.046*k+.006),(.82*t,.050*k+.006),(.94*t,.044*k),(t,.030),(t,0)],GILT);rope(m,'brass',w,h,.23*t,.024,.0045*k,GILT)
        for a in(-1,1):
            for b in(-1,1):[L(m,'brass',[(0,.012),(.010,.012),(.022,.004),(.026,0)],(a*(w/2+.72*t)+a*dx*k,b*(h/2+.72*t)+b*dy*k,.044*k+.004),GILT,14,sm=3,rx=pi/2) for dx,dy in((0,0),(-.045,0),(0,-.045))]
    elif fr=='dark':   # black Dutch ripple frame with a gold slip
        t=.085*k;p=[(.012,.020)]+[(.012+(t*.55)*j/16,.022+.012*j/16+(.0022 if j%2 else 0)) for j in range(1,17)];sweep(m,'black',w,h,p+[(.62*t,.046),(.85*t,.048),(t,.034),(t,0)],(.32,.24,.18));sweep(m,'brass',w,h,[(-.004,.012),(0,.019),(.006,.022),(.012,.020)],GILT)
    elif fr=='wood':
        t=.05*k;sweep(m,'walnut',w,h,[(.008,.018),(.016,.026),(.5*t,.030),(.8*t,.034),(t,.028),(t,0)]);sweep(m,'brass',w,h,[(-.004,.012),(0,.018),(.008,.018)],GILT)
    elif fr=='thin':
        sweep(m,'oak',w,h,[(-.003,.012),(-.003,.030),(.002,.032),(.018,.032),(.020,.030),(.020,0)])
    if fr=='print':    # under a wide paper mat in a plain black frame
        a=.07;W,H=w+2*a,h+2*a;sweep(m,'black',W,H,[(-.003,.010),(-.003,.024),(0,.026),(.014,.026),(.016,.024),(.016,0)]);quad(m,'paper',W,H,(0,0,.010),(.96,.955,.94));quad(m,cv,w,h,(0,0,.0112),uv=1);back(W,H)
    else:quad(m,cv,w,h,(0,0,.013),uv=1);back(w,h)
    return m
# id, museum number, title, artist, search words, width and height as hung (m), frame, colors of period, story fields
ART=[
('wheat','436535','Wheat Field with Cypresses','Vincent van Gogh','landscape yellow blue sky',.93,.73,'thin'),
('irises','436528','Irises','Vincent van Gogh','flowers blue white vase',.92,.737,'thin'),
('vgself','436532','Self-Portrait with a Straw Hat','Vincent van Gogh','face man portrait',.318,.406,'wood'),
('wave','39799','The Great Wave','Katsushika Hokusai','sea ocean japanese print blue mount fuji under the wave off kanagawa',.57,.385,'print'),
('lilies','437127','Bridge over a Pond of Water Lilies','Claude Monet','garden green flowers impressionist',.74,.927,'gold'),
('dance','438817','The Dance Class','Edgar Degas','ballet dancers impressionist',.772,.835,'gold'),
('circus','437654','Circus Sideshow','Georges Seurat','night dots pointillism music',1.2,.80,'thin'),
('jatte','437658','Study for A Sunday on La Grande Jatte','Georges Seurat','park dots pointillism people',1.041,.705,'thin'),
('cards2','435868','The Card Players','Paul Cezanne','game men table',.819,.654,'gold'),
('apples','435882','Still Life with Apples and Primroses','Paul Cezanne','fruit flowers kitchen dining',.924,.73,'gold'),
('pitcher','437881','Young Woman with a Water Pitcher','Johannes Vermeer','dutch window blue',.406,.457,'dark'),
('remb','437397','Rembrandt, Self-Portrait','Rembrandt','face man dutch portrait hat',.673,.803,'dark'),
('harvest','435809','The Harvesters','Pieter Bruegel the Elder','summer farm field people landscape',1.45,1.07,'dark'),
('horses','435702','The Horse Fair','Rosa Bonheur','animals large wide',2.05,.97,'gold'),
('delaw','11417','Washington Crossing the Delaware','Emanuel Leutze','history american revolution boat flag large',2.05,1.2,'gold'),
('andes','10481','Heart of the Andes','Frederic Edwin Church','mountains waterfall jungle landscape large',1.9,1.045,'wood'),
('rocky',"10154","The Rocky Mountains, Lander's Peak",'Albert Bierstadt','landscape lake american west large',1.9,1.14,'gold'),
('gulf','11122','The Gulf Stream','Winslow Homer','sea boat storm sharks',1.248,.764,'gold'),
('madx','12127','Madame X','John Singer Sargent','portrait woman black dress tall',.80,1.51,'gold'),
('venice','437853','Venice, from the Porch of Madonna della Salute','J. M. W. Turner','boats canal italy blue sky',1.222,.914,'gold'),
('moon','438417','Two Men Contemplating the Moon','Caspar David Friedrich','night tree forest',.438,.349,'gold'),
('toledo','436575','View of Toledo','El Greco','storm city spain landscape',.96,1.08,'dark'),
('gpiano','459112','Two Young Girls at the Piano','Auguste Renoir','music girls impressionist',.864,1.118,'gold'),
('mada','436819','Mada Primavesi','Gustav Klimt','portrait girl flowers purple pink',.90,1.22,'thin'),
('boating','436947','Boating','Edouard Manet','sail blue water beach',1.18,.89,'gold'),
('lion','438822','The Repast of the Lion','Henri Rousseau','jungle animals green plants',1.35,.955,'thin'),
('iris8','39664','Irises at Yatsuhashi','Ogata Korin','japanese gold flowers bridge screen wide',2.1,1.0,'thin'),
('fbat','456949','Great Indian Fruit Bat','Bhawani Das','animal drawing nature',.72,.54,'print'),
('pupils','436840','Self-Portrait with Two Pupils','Adelaide Labille-Guiard','portrait women artist french',.90,1.27,'gold'),
('emmav','701989','Emma Van Name','Joshua Johnson','portrait child strawberries pink folk',.584,.737,'wood'),
('bubble','435888','Soap Bubbles','Jean Simeon Chardin','boy window',.632,.61,'gold'),
('merien','437053','The Afternoon Meal','Luis Melendez','still life fruit melon bread grapes kitchen dining',1.3,.89,'dark'),
('marco','435839','Piazza San Marco','Canaletto','venice italy city square tower',1.124,.686,'gold'),
('sculls','10819','The Champion Single Sculls','Thomas Eakins','rowing boat river sport philadelphia',1.175,.819,'gold'),
('rattray','jv01','Rattray Marsh, Autumn','Jules Vaisberg','landscape boardwalk fall trees stream nature red orange living artist',.92,.68,'thin'),
('grlil','jv02','Grandma Lil','Jules Vaisberg','portrait woman hat face living artist',.46,.605,'wood'),
]
def _pic(i,w,h,fr):
    try:
        a,b=kit2_Image(f'site/items/art{i}_d.jpg');h=w*b/a if w>=h else h;w=w if w>=h else h*a/b
    except FileNotFoundError:pass
    return art(i,w,h,fr)
def kit2_Image(f):
    from PIL import Image
    with Image.open(f) as im:return im.size
AFR=dict(gold='Classic',dark='Classic',wood='Classic',thin='Modern',print='Modern')
KIT15=[('a_'+a[0],a[2],'painting picture art frame wall real museum '+a[3].lower()+' '+a[4],'w','Art',(lambda a=a:_pic(a[1],a[5],a[6],a[7])),None) for a in ART]
