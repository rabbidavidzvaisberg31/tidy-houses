"""Builds a house shell from a plan and bakes its daylight: lightmaps, light grids, reflections -> site/<out>.bin
python3 house.py room|beach|vic [--fast]"""
import numpy as np,capfix,json,struct,zlib,sys,make as K,base,ringw,spiral,vic,craft,villa,ranch,tiny,lodge,school,factory,barca,deco,greek,glas,pomo,shot,prair,kyoto,vien,brown,riad,cargo,tudor,treeh,seven,castle,paris,penta,pentb,pentc,pentd,lhouse,singa,baire,auck,sanaa,haiti,gonda,haban,beij,hanok,lagos,telav,scot,thai,sydn,pueb,djen,hanoi,nasr,andal,gyrec,gyreb,gyrea,gyre,oasis,cairo,levan,jord,stak,tokyo,marin,queen,persi,tashk,hoopc,hoopb,hoopa,hoop,havel,himal,colon,cape,onda,recre,libr,svalb,torf,dacha,pent,cotta,mill,octa,sheph,cabo,afram,sanfr,earth,dome,dutch,cresc,chato,bavar,bohem,calco,neco,farmh,neocl,venez,montr,wald,club,sailb,jer,grdn,prk,splt,yach,van,camper,tent,hbot,bunkr,sovi,mobil,eigh,bauh,swah,palaf,finca,spanish,chalet; from math import pi; from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh; import cv2; from scipy.ndimage import gaussian_filter,zoom; from multiprocessing import Pool
QF=.12 if '--fast' in sys.argv else 1; NM=['back','left','front','right','ceil','floor']; NN=[(0,0,1),(1,0,0),(0,0,-1),(-1,0,0),(0,-1,0),(0,1,0)]
WHT=(.76,.74,.70);OAK=(.42,.31,.21);TIL=(.72,.71,.69)
# rooms: id, name, x0,x1,z0,z1, floor colour, first view direction. windows: room, wall, from, to, sill, top, panes. doors: room, room, from, to, height. sky: room, x0,x1,z0,z1
HOUSES=dict(
 room=dict(H=2.75,tx=.05,u0=.73,rooms=[('living','Living room',-3.2,3.2,-2.7,2.7,OAK,-.46)],win=[(0,0,-1.75,1.35,.42,2.38,3),(0,1,-1.35,.95,.0,2.38,2)],doors=[],sky=[]),
 # out: rooms under the sky, and which of their sides are house walls; way: an open pane of a glass wall you can walk through; bare: stretches of those sides with no wall
 beach=dict(H=2.85,tx=.075,u0=.73,rooms=[
  ('living','Living room',-3.2,3.0,-5.2,0,OAK,.5),('kitchen','Kitchen',3.12,9.0,-5.2,0,OAK,-.5),('bed','Main bedroom',-8.0,-3.32,-5.2,0,OAK,.45),('closet','Closet',-8.0,-5.5,.12,4.2,OAK,2.75),
  ('bath','Bathroom',-5.38,-2.9,.12,4.2,TIL,.62),('hall','Entry',-2.78,-.2,1.72,5.8,OAK,-2.8),('teen','Bedroom two',-.08,4.9,1.72,5.8,OAK,.3),('laundry','Laundry and pantry',5.02,9.0,1.72,5.8,TIL,2.7),
  ('hway','Hallway',-2.78,9.0,.12,1.6,OAK,.3),('deck','Back deck',-8.1,9.1,-8.6,-5.34,(.36,.27,.19),.35),('patio','Front patio',-8.1,-2.9,4.34,8.8,(.42,.39,.35),-.45),('mech','Mechanical room',9.12,11.2,1.72,5.8,(.45,.44,.42),-.35)],
  win=[(0,0,-2.85,2.65,0,2.45,4),(1,0,4.6,8.6,1.02,2.45,4),(1,3,-4.4,-1.0,0,2.45,3),(2,0,-7.6,-4.0,0,2.45,3),(2,1,-4.4,-3.2,.95,2.45,1),(3,1,1.6,2.8,1.55,2.45,1),(4,2,-4.75,-3.55,1.45,2.45,1),(5,2,-2.45,-.55,0,2.45,2),(6,2,.9,4.2,.45,2.45,4),(7,2,5.9,8.2,1.15,2.45,2),(11,3,3.0,4.4,1.75,2.45,1),(8,3,.42,1.3,.45,2.45,1)],
  doors=[(0,1,-4.1,-.7,2.45),(0,2,-1.35,-.4,2.12),(0,8,-2.35,-.65,2.45),(2,3,-7.2,-6.25,2.12),(2,4,-5.1,-4.15,2.12),(8,5,-2.35,-.65,2.45),(4,8,.55,1.4,2.12),(5,6,4.2,5.15,2.12),(1,8,6.6,7.6,2.12),(8,7,6.6,7.6,2.12),(8,6,4.0,4.78,2.12),(6,7,2.2,3.1,2.12),(10,5,4.55,5.5,2.12),(7,11,3.2,4.15,2.12)],
  way=[(0,9,-1.475,1.275,2.4),(2,9,-6.4,-5.2,2.4)],out={9:(2,5),10:(0,3,5)},bare=[(10,3,5.94,8.8)],skin=[(10,8,-2.9,9.14,5.94)],
  sky=[(3,-7.2,-6.3,1.9,3.2),(4,-4.7,-3.7,1.2,2.4),(5,-1.95,-1.05,2.9,4.2),(8,1.0,2.2,.5,1.2),(8,5.0,6.2,.5,1.2)]))
HOUSES['vic']=vic.PLAN;HOUSES['craft']=craft.PLAN;HOUSES['villa']=villa.PLAN;HOUSES['ranch']=ranch.PLAN;HOUSES['tiny']=tiny.PLAN;HOUSES["lodge"]=lodge.PLAN;HOUSES["school"]=school.PLAN;HOUSES["factory"]=factory.PLAN;HOUSES["barca"]=barca.PLAN;HOUSES["deco"]=deco.PLAN;HOUSES["greek"]=greek.PLAN;HOUSES["glas"]=glas.PLAN;HOUSES["pomo"]=pomo.PLAN;HOUSES["shot"]=shot.PLAN;HOUSES["prair"]=prair.PLAN;HOUSES["kyoto"]=kyoto.PLAN;HOUSES["vien"]=vien.PLAN;HOUSES["brown"]=brown.PLAN;HOUSES["riad"]=riad.PLAN;HOUSES["cargo"]=cargo.PLAN;HOUSES["tudor"]=tudor.PLAN;HOUSES["treeh"]=treeh.PLAN;HOUSES["seven"]=seven.PLAN;HOUSES["castle"]=castle.PLAN;HOUSES["paris"]=paris.PLAN;HOUSES["chalet"]=chalet.PLAN;HOUSES["spanish"]=spanish.PLAN;HOUSES["finca"]=finca.PLAN;HOUSES["palaf"]=palaf.PLAN;HOUSES["swah"]=swah.PLAN;HOUSES["bauh"]=bauh.PLAN;HOUSES["eigh"]=eigh.PLAN;HOUSES["mobil"]=mobil.PLAN;HOUSES["sovi"]=sovi.PLAN;HOUSES["bunkr"]=bunkr.PLAN;HOUSES["hbot"]=hbot.PLAN;HOUSES["tent"]=tent.PLAN;HOUSES["camper"]=camper.PLAN;HOUSES["van"]=van.PLAN;HOUSES["yach"]=yach.PLAN;HOUSES["splt"]=splt.PLAN;HOUSES["prk"]=prk.PLAN;HOUSES["grdn"]=grdn.PLAN;HOUSES["jer"]=jer.PLAN;HOUSES["sailb"]=sailb.PLAN;HOUSES["club"]=club.PLAN;HOUSES["wald"]=wald.PLAN;HOUSES["montr"]=montr.PLAN;HOUSES["venez"]=venez.PLAN;HOUSES["neocl"]=neocl.PLAN;HOUSES["farmh"]=farmh.PLAN;HOUSES["neco"]=neco.PLAN;HOUSES["calco"]=calco.PLAN;HOUSES["bohem"]=bohem.PLAN;HOUSES["bavar"]=bavar.PLAN;HOUSES["chato"]=chato.PLAN;HOUSES["cresc"]=cresc.PLAN;HOUSES["dutch"]=dutch.PLAN;HOUSES["dome"]=dome.PLAN;HOUSES["earth"]=earth.PLAN;HOUSES["sanfr"]=sanfr.PLAN;HOUSES["afram"]=afram.PLAN;HOUSES["cabo"]=cabo.PLAN;HOUSES["sheph"]=sheph.PLAN;HOUSES["octa"]=octa.PLAN;HOUSES["mill"]=mill.PLAN;HOUSES["cotta"]=cotta.PLAN;HOUSES["pent"]=pent.PLAN;HOUSES["penta"]=penta.PLAN;HOUSES["pentb"]=pentb.PLAN;HOUSES["pentc"]=pentc.PLAN;HOUSES["pentd"]=pentd.PLAN;HOUSES["dacha"]=dacha.PLAN;HOUSES["torf"]=torf.PLAN;HOUSES["svalb"]=svalb.PLAN;HOUSES["libr"]=libr.PLAN;HOUSES["recre"]=recre.PLAN;HOUSES["onda"]=onda.PLAN;HOUSES["cape"]=cape.PLAN;HOUSES["colon"]=colon.PLAN;HOUSES["himal"]=himal.PLAN;HOUSES["havel"]=havel.PLAN;HOUSES["hoop"]=hoop.PLAN;HOUSES["hoopa"]=hoopa.PLAN;HOUSES["hoopb"]=hoopb.PLAN;HOUSES["hoopc"]=hoopc.PLAN;HOUSES["tashk"]=tashk.PLAN;HOUSES["persi"]=persi.PLAN;HOUSES["queen"]=queen.PLAN;HOUSES["marin"]=marin.PLAN;HOUSES["tokyo"]=tokyo.PLAN;HOUSES["stak"]=stak.PLAN;HOUSES["jord"]=jord.PLAN;HOUSES["levan"]=levan.PLAN;HOUSES["cairo"]=cairo.PLAN;HOUSES["oasis"]=oasis.PLAN;HOUSES["gyre"]=gyre.PLAN;HOUSES["gyrea"]=gyrea.PLAN;HOUSES["gyreb"]=gyreb.PLAN;HOUSES["gyrec"]=gyrec.PLAN;HOUSES["andal"]=andal.PLAN;HOUSES["nasr"]=nasr.PLAN;HOUSES["hanoi"]=hanoi.PLAN;HOUSES["djen"]=djen.PLAN;HOUSES["pueb"]=pueb.PLAN;HOUSES["sydn"]=sydn.PLAN;HOUSES["thai"]=thai.PLAN;HOUSES["scot"]=scot.PLAN;HOUSES["telav"]=telav.PLAN;HOUSES["lagos"]=lagos.PLAN;HOUSES["hanok"]=hanok.PLAN;HOUSES["beij"]=beij.PLAN;HOUSES["haban"]=haban.PLAN;HOUSES["gonda"]=gonda.PLAN;HOUSES["haiti"]=haiti.PLAN;HOUSES["sanaa"]=sanaa.PLAN;HOUSES["auck"]=auck.PLAN;HOUSES["baire"]=baire.PLAN;HOUSES["singa"]=singa.PLAN;HOUSES["lhouse"]=lhouse.PLAN
nm=[a for a in sys.argv[1:] if a in HOUSES][0];Hs=HOUSES[nm];H=Hs['H'];TX=Hs['tx']*(2 if QF<1 else 1);import flight;flight.use(nm,Hs.get('stairs',[]));RMS=Hs['rooms'];import thick;TK=thick.Thick(nm,Hs);RM0=RMS;RMS=TK.new;NR=len(RMS);U0=Hs['u0'];T2=.06;OUT=Hs.get('out',{});INR=[R for i,R in enumerate(RMS) if i not in OUT];ST={'vic':vic,'craft':craft,'villa':villa,'ranch':ranch,'tiny':tiny,'lodge':lodge,"school":school,"factory":factory,"barca":barca,"deco":deco,"greek":greek,"glas":glas,"pomo":pomo,"shot":shot,"prair":prair,"kyoto":kyoto,"vien":vien,"brown":brown,"riad":riad,"cargo":cargo,"tudor":tudor,"treeh":treeh,"seven":seven,"castle":castle,"paris":paris,"lhouse":lhouse,"singa":singa,"baire":baire,"auck":auck,"sanaa":sanaa,"haiti":haiti,"gonda":gonda,"haban":haban,"beij":beij,"hanok":hanok,"lagos":lagos,"telav":telav,"scot":scot,"thai":thai,"sydn":sydn,"pueb":pueb,"djen":djen,"hanoi":hanoi,"nasr":nasr,"andal":andal,"gyrec":gyrec,"gyreb":gyreb,"gyrea":gyrea,"gyre":gyre,"oasis":oasis,"cairo":cairo,"levan":levan,"jord":jord,"stak":stak,"tokyo":tokyo,"marin":marin,"queen":queen,"persi":persi,"tashk":tashk,"hoopc":hoopc,"hoopb":hoopb,"hoopa":hoopa,"hoop":hoop,"havel":havel,"himal":himal,"colon":colon,"cape":cape,"onda":onda,"recre":recre,"libr":libr,"svalb":svalb,"torf":torf,"dacha":dacha,"pent":pent,"penta":penta,"pentb":pentb,"pentc":pentc,"pentd":pentd,"cotta":cotta,"mill":mill,"octa":octa,"sheph":sheph,"cabo":cabo,"afram":afram,"sanfr":sanfr,"earth":earth,"dome":dome,"dutch":dutch,"cresc":cresc,"chato":chato,"bavar":bavar,"bohem":bohem,"calco":calco,"neco":neco,"farmh":farmh,"neocl":neocl,"venez":venez,"montr":montr,"wald":wald,"club":club,"sailb":sailb,"jer":jer,"grdn":grdn,"prk":prk,"splt":splt,"yach":yach,"van":van,"camper":camper,"tent":tent,"hbot":hbot,"bunkr":bunkr,"sovi":sovi,"mobil":mobil,"eigh":eigh,"bauh":bauh,"swah":swah,"palaf":palaf,"finca":finca,"spanish":spanish,"chalet":chalet}.get(Hs.get('style'));VIC=ST is not None;EXT=getattr(ST,'EXT',7);WD=getattr(ST,'WOOD','white');FANCY=getattr(ST,'BLOCKS',ST is vic);Y0=[R[8] if len(R)>8 else 0 for R in RMS];HH=[R[9] if len(R)>9 else H for R in RMS];STR0=Hs.get('stairs',[]);STR=TK.stairs(STR0)
STEPR=dict(vic=[(-.75,.95,7.40,8.32,-.75,'white'),(-.95,.95,-10.6,-11.52,-.75,'black')],craft=[(-2.15,-.65,7.62,8.54,-.75,'white'),(-.8,1.0,-8.5,-9.44,-.75,'white')],school=[(-.9,1.1,-7.7,-9.2,-.9,'black')],factory=[(-1.25,-.05,-7.3,-8.8,-.9,'black')],
 greek=[(-1.55,1.55,8.25,9.2,-.62,'black'),(-3.5,-1.9,-12.25,-13.2,-.62,'black')],shot=[(-2.45,-.5,-10.2,-11.12,-.75,'white')],lhouse=[(1.0,2.2,-6.4,-7.36,-.6,'white')],tiny=[(.28,1.32,6.1,7.05,-.62,'white')])
EDGER=dict(greek=[(1,7.90,-5.70,-4.29,'white'),(1,7.90,-3.19,-2.24,'white'),(1,7.90,2.26,3.16,'white'),(1,7.90,4.26,5.66,'white'),(0,-6.10,5.24,7.55,'white'),(0,6.10,5.24,7.55,'white')],lhouse=[(0,2.94,4.14,5.56,'white')])   # ax 1: along x at z=at
SUN=np.array([-np.sin(.13*2*pi)*np.cos(.55),np.sin(.55),-np.cos(.13*2*pi)*np.cos(.55)]);SC=np.array([1.,.90,.76])*15
hd=cv2.imread(f"hd/{Hs.get('hdri','lakeside')}.hdr",-1)[:,:,::-1].astype(float);hd=np.minimum(hd,np.percentile(hd,99.5));hd=zoom(hd,(.25,.25,1),order=1);sky_e=hd*(5.5/np.mean(hd[:hd.shape[0]//2]))
def sky(d):
    u=(U0+np.arctan2(d[:,0],-d[:,2])/(2*pi))%1;v=np.arccos(np.clip(d[:,1],-1,1))/pi;h,w=sky_e.shape[:2];return sky_e[np.minimum((v*h).astype(int),h-1),np.minimum((u*w).astype(int),w-1)]
# where two rooms share a wall: wall number in each
doors=[]
for a,b,p,q,h,way in [(*d,0) for d in Hs['doors']]+[(*d,1) for d in Hs.get('way',[])]:
    A,B=(RMS[a],RMS[b]) if way and nm in thick.PORCH and a in OUT and b in OUT else (RM0[a],RM0[b])
    if 'hole' in Hs.get('round',{}).get(b,{}):
        wa=Hs['round'][b]['dw'];wa=wa[a] if isinstance(wa,dict) else wa;doors.append(dict(a=a,b=b,wa=wa,wb=(wa+2)%4,p=p,q=q,h=h,at=(A[4]-.07,A[2]-.07,A[5]+.07,A[3]+.07)[wa],way=way));continue
    if abs(A[3]-B[2])<.2:wa,wb=3,1;at=(A[3]+B[2])/2
    elif abs(A[2]-B[3])<.2:wa,wb=1,3;at=(A[2]+B[3])/2
    elif abs(A[5]-B[4])<.2:wa,wb=2,0;at=(A[5]+B[4])/2
    else:wa,wb=0,2;at=(A[4]+B[5])/2
    k,l=(2,4) if wa in(1,3) else (4,2);assert abs(A[k+(wa in(2,3))]-B[k+(wb in(2,3))])<.21 and p>=max(A[l],B[l])-.01 and q<=min(A[l+1],B[l+1])+.01,('doorway not on a shared wall',a,b)
    doors.append(dict(a=a,b=b,wa=wa,wb=wb,p=p,q=q,h=h,at=at,way=way))
for a,b,hi,n in Hs.get('trans',[]):   # a window over an inner door: up to where, how many panes
    for d in doors:
        if {d['a'],d['b']}=={a,b} and not d['way']:assert d['h']+.18<hi<min(HH[a],HH[b])-.08 and Y0[a]==Y0[b],('no room for a window over the door',a,b);d.update(t=hi,n=n)
HT=lambda d:d.get('t',d['h'])   # the top of the whole opening
CUT=[d for d in doors if not d['way']]
HG=lambda d:max(T2,abs((RMS[d['a']][4],RMS[d['a']][2],RMS[d['a']][5],RMS[d['a']][3])[d['wa']]-(RMS[d['b']][4],RMS[d['b']][2],RMS[d['b']][5],RMS[d['b']][3])[d['wb']])/2) if d['a'] not in OUT and d['b'] not in OUT else T2   # half the thickness of the wall a doorway goes through
# round and many-sided rooms: {room: dict(kind='round'|'oct', flat=half the flat stretch at a doorway, hole=(x,z,r) for a deck round something)}
VLT={k:np.array(v['p'],float) for k,v in Hs.get('vault',{}).items()};VOP={k:set(v.get('open',())) for k,v in Hs.get('vault',{}).items()};import vault
RND=Hs.get('round',{});OPW=lambda r,w:[] if 'hole' in RND[r] else [(a,b,RND[r].get('cas',ringw.CAS)) for q,k,a,b,*_ in Hs['win'] if (q,k)==(r,w)]+[(d['p'],d['q'],ringw.CAS) for d in doors if (d['a'],d['wa'])==(r,w) or (d['b'],d['wb'])==(r,w)]+[(a,b,ringw.CAS) for k,a,b in RND[r].get('chords',()) if k==w]
SIDE=lambda r,w,out=0.:ringw.Side(ringw.stations(RMS[r],w,OPW(r,w),out,RND[r].get('flat',.58),RND[r].get('kind','round')))
INNER=lambda r,w:(lambda q:(q[1]+q[2],q[0]+q[2],q[1]-q[2],q[0]-q[2])[w])(RND[r]['hole']);SDW={(r,w):SIDE(r,w) for r in RND for w in range(4)};BASEW=lambda r,w:(RMS[r][4],RMS[r][2],RMS[r][5],RMS[r][3])[w]
def ovr(a,b,p,q,lo,hi,way=0,op=''):   # op: 'a', 'b' or both: the ends that run on into the next opening
    A,B=RM0[a],RM0[b];gz,gx=max(A[4]-B[5],B[4]-A[5]),max(A[2]-B[3],B[2]-A[3]);k=0 if gz>gx else 1;c=4 if k==0 else 2;bk=A[c]>B[c+1]-.2;return dict(**(dict(way=1) if way else {}),**(dict(op=op) if op else {}),a=a,b=b,wa=k if bk else k+2,wb=k+2 if bk else k,p=p,q=q,lo=lo,hi=hi,at=(A[c]+B[c+1])/2 if bk else (A[c+1]+B[c])/2)
OVR=[ovr(*o) for o in Hs.get('over',[])]   # openings high in a wall, where a loft looks down
def outwin(r,w):   # windows of the house that open onto this side of a room under the sky
    R=RM0[r];at=(R[4],R[2],R[5],R[3])[w];l=[]
    for q,k,a,b,s,t,n in Hs['win']:
        Q=RMS[q]
        if q not in OUT and abs(Y0[q]-Y0[r])<.6 and k==(w+2)%4 and abs((Q[4],Q[2],Q[5],Q[3])[k]-at)<.2 and a<(R[3] if w in(0,2) else R[5]) and b>(R[2] if w in(0,2) else R[4]):l.append((q,k,a,b,s,t,n))
    return l
PL=[]   # room, wall, origin, u, v, width, height, normal, colour, holes in (u,v)
for r,R in enumerate(RMS):
    x0,x1,z0,z1,fc=R[2:7];y0,H_=Y0[r],HH[r]
    for w in range(6):
        if r in OUT and w not in OUT[r]:continue
        if w>3:o=(x0,y0+H_ if w==4 else y0,z0);ua,va,sw,sh=(1,0,0),(0,0,1),x1-x0,z1-z0;hs=[(a-x0,b-x0,c-z0,d-z0) for q,a,b,c,d in Hs['sky'] if q==r and w==4]+[(q['well'][0]-x0,q['well'][1]-x0,q['well'][2]-z0,q['well'][3]-z0) for q in STR if 'well' in q and ((q['a'],4)==(r,w) or (q['b'],5)==(r,w))]+[(a-x0,b-x0,c-z0,d-z0) for q,a,b,c,d in Hs.get('gfloor',()) if q==r and w==5];col=(.84,.84,.83) if w==4 else fc
        else:
            al=w in(0,2);s0=x0 if al else z0;o=((x0,y0+H_,(z0,0,z1)[w]) if al else ((0,x0,0,x1)[w],y0+H_,z0));ua,va,sw,sh=((1,0,0) if al else (0,0,1)),(0,-1,0),(x1-x0 if al else z1-z0),H_;col=WHT
            hs=[(a-s0,b-s0,H_-t,H_-s) for q,k,a,b,s,t,n in Hs['win'] if q==r and k==w]+[(d['p']-s0,d['q']-s0,H_-HT(d),H_) for d in CUT if (d['a'],d['wa'])==(r,w) or (d['b'],d['wb'])==(r,w)]+[(d['p']-s0,d['q']-s0,H_-d['hi']+y0,H_-d['lo']+y0) for d in OVR if (d['a'],d['wa'])==(r,w) or (d['b'],d['wb'])==(r,w)]
            if r in OUT:hs+=[(a-s0,b-s0,H_-t,H_-s) for _,_,a,b,s,t,_ in outwin(r,w)]+[(a-s0,b-s0,-.1,H_+.1) for q,k,a,b in Hs['bare'] if (q,k)==(r,w)];col=(.80,.79,.76)
        if r in OUT and w!=4:o=tuple(np.array(o,float)+np.array(NN[w],float)*.0065)   # in front of the house's own outside where both lie there
        if r in RND and w<4:   # the same wall, bent: measured along its real length
            sd=SDW[r,w];L=lambda c:float(sd.len(c+s0)[0]);p_=sd.at([0,sd.L])[0];ch=(p_[1]-p_[0])/np.hypot(*(p_[1]-p_[0]));PL.append((r,w,(p_[0][0],o[1],p_[0][1]),(ch[0],0,ch[1]),va,sd.L,sh,NN[w],col,[(L(a),L(b),c,d) for a,b,c,d in hs],None,(sd,1,ringw.run([SDW[r,k].L for k in range(4)])[w])));continue
        PL.append((r,w,o,ua,va,sw,sh,NN[w],col,hs))
for r,w,a,b,z in Hs.get('skin',[]):PL.append((r,w,(a,H,z),(1,0,0),(0,-1,0),b-a,H,(0,0,1),(.80,.79,.76),[(p-a,q-a,H-t,H-s_) for q0,k,p,q,s_,t,n in Hs['win'] if k==2 and abs(RMS[q0][5]+.14-z)<.02]))
if VIC:   # windows and doors as the outside walls see them: side, from, to, bottom, top, where
    AT=lambda r,w:(RM0[r][4]-.14,RM0[r][2]-.14,RM0[r][5]+.14,RM0[r][3]+.14)[w];XW=[(w,a,b,Y0[r]+s_,Y0[r]+t,AT(r,w)) for r,w,a,b,s_,t,n in Hs['win'] if r not in RND];XD=[(d['wa'],d['p'],d['q'],Y0[d['a']],Y0[d['a']]+d['h'],AT(d['a'],d['wa'])) for d in doors if d['b'] in OUT and not(d['way'] and d['a'] in OUT)];ST.planes(PL,XW,XD,*((ringw.Tower(PL,Hs,TK.side(SIDE),doors,Y0,EXT),) if RND else ()));TK.walls(PL)
    if Hs.get('clip'):PL[:]=__import__('ext').cutpl(PL,Hs,EXT)
def deeper(r,w,a,b,lo,hi):   # an opening in the outside wall: how much more than 14 cm there is to go through
    if not TK.on or not VIC or r in TK.thin:return 0.
    return TK.d if r in RND and (any(q['k']=='c' for q in TK.W) or nm in __import__('thick').OWN) else TK.at(w,(a+b)/2,Y0[r]+(lo+hi)/2,(RM0[r][4]-.14,RM0[r][2]-.14,RM0[r][5]+.14,RM0[r][3]+.14)[w])
WX=[deeper(r,w,a,b,lo,hi) for r,w,a,b,lo,hi,n in Hs['win']]
def deepd(d):   # the same for a door that leads outside
    r,w=(d['a'],d['wa']) if d['a'] not in OUT else (d['b'],d['wb']);return deeper(r,w,d['p'],d['q'],0,d['h']) if (d['a'] in OUT)!=(d['b'] in OUT) else 0.
GLASS=[]
def slab(m,p,t=.05):   # the underside and the edges of a roof face; cloth is thin, and its strips run on into each other
    cl=p[12] if len(p)>12 else None;t=.016 if cl else t;on=cl and any(len(q)>12 and q[12] and q[12][2]>0 and np.linalg.norm(np.array(p[2])+np.array(p[4])*p[6]-np.array(q[2]))<.02 for q in PL)   # another strip follows below
    o,u,v,n=(np.array(p[i],float) for i in(2,3,4,7));uv=p[10] if len(p)>10 and p[10] else [(0,0),(p[5],0),(p[5],p[6]),(0,p[6])];C=np.array([o+u*a+v*b for a,b in uv]);D=C-n*t;k=len(C)
    F=np.array([[0,i,i+1] for i in range(1,k-1)]);f=lambda P,F,nn:m.add('ext',P,F if np.cross(P[F[0][1]]-P[F[0][0]],P[F[0][2]]-P[F[0][0]])@nn>0 else F[:,::-1],np.zeros((len(P),2)),N=np.tile(nn,(len(P),1)));c=C.mean(0)
    if len(p)>9 and p[9]:   # a roof light goes through the underside as well
        from shapely.geometry import Polygon,box as bx_;from shapely import constrained_delaunay_triangles as cdt;q_=Polygon(uv)
        for a,b,e,g in p[9]:q_=q_.difference(bx_(a,e,b,g))
        T_=[np.array(x.exterior.coords)[:3] for r_ in getattr(q_,'geoms',[q_]) for x in cdt(r_).geoms];f(np.array([o+u*x+v*y-n*t for w_ in T_ for x,y in w_]),np.arange(3*len(T_)).reshape(-1,3),-n)
    else:f(D,F,-n)
    for i in range(k):
        a,b=C[i],C[(i+1)%k];e=np.cross(b-a,n);l=np.linalg.norm(e)
        if l<1e-6 or cl and cl[2]>0 and max(uv[i][1],uv[(i+1)%k][1])<.001 or on and min(uv[i][1],uv[(i+1)%k][1])>p[6]-.001:continue
        e/=l;e=e if e@(a-c)>0 else -e;f(np.array([a,b,b-n*t,a-n*t]),np.array([[0,1,2],[0,2,3]]),e)
import moldings as ML
def skirt(ST,put,g_,cuts,G_):   # the house's own interior trim, with every plain board along the floor turned into the baseboard of its style
    WL_=[(*q['well'],Y0[q['a']]+HH[q['a']]) for q in Hs.get('stairs',[]) if 'well' in q and 'a' in q]
    bx0=vic.bx;last=[None];OU={**OUT,**base.quiet(Hs)};walls=[(r,w,(R[4],R[2],R[5],R[3])[w],1 if w<2 else -1) for r,R in enumerate(RMS) if r not in OU for w in range(4)]
    def lay(m,mt,r,w,a,b,h):
        R=RMS[r];lo,hi=(R[2],R[3]) if w in(0,2) else (R[4],R[5]);ML.run(ML.Wall(m,mt,w in(0,2),(R[4],R[2],R[5],R[3])[w],1 if w<2 else -1,Y0[r],bx0),nm,a,b,h,a>lo+.01,b<hi-.01);last[0]=(r,w,round(a,3),round(b,3),h)
    def put_(r,w,wd,h,d,c,y,o,rr=.003,mt=None):
        if mt:return put(r,w,wd,h,d,c,y,o,rr,mt)
        if nm in ML.S and r not in OU and w<4 and .045<=h<=.22 and d<=.03 and abs(y-h/2)<.004 and abs(o-d/2)<.006 and wd>.02:return lay(G_(r,w),ML.wood(nm,RMS[r][0],getattr(ST,'WOOD','white')),r,w,c-wd/2,c+wd/2,h)
        if last[0] and last[0][:4]==(r,w,round(c-wd/2,3),round(c+wd/2,3)) and h<.04 and 0<=y-last[0][4]<.03:return   # its cap is part of the profile
        put(r,w,wd,h,d,c,y,o,rr)
    def bx_(m,mat,w,h,d,c,ry=0,rx=0,rz=0,**k):
        if rx==0 and rz==0 and (ry==0 or abs(abs(ry)-pi/2)<1e-3):   # a beam, or a board of the ceiling, ends at the edge of the opening over a flight of stairs, never crosses it (mouldings along its walls stay)
            W,D=(w,d) if ry==0 else (d,w)
            for q in WL_:
                ox,oz=min(c[0]+W/2,q[1])-max(c[0]-W/2,q[0]),min(c[2]+D/2,q[3])-max(c[2]-D/2,q[2])
                if not(q[4]-.45<c[1]<q[4]+.03 and (min(ox,oz)>(.05 if h>.075 else .30) or min(ox,oz)>0 and (ox>.9*(q[1]-q[0]) and q[2]+.2<c[2]<q[3]-.2 or oz>.9*(q[3]-q[2]) and q[0]+.2<c[0]<q[1]-.2))):continue
                if '--geo' in sys.argv:print('beamcut',nm,round(c[1],2),flush=True)
                X0,X1,Z0,Z1=c[0]-W/2,c[0]+W/2,c[2]-D/2,c[2]+D/2;a0,a1=max(X0,q[0]),min(X1,q[1])
                for e0,e1,f0,f1 in((X0,q[0],Z0,Z1),(q[1],X1,Z0,Z1),(a0,a1,Z0,q[2]),(a0,a1,q[3],Z1)):
                    if e1-e0>.03 and f1-f0>.03:bx_(m,mat,e1-e0,h,f1-f0,((e0+e1)/2,c[1],(f0+f1)/2),**k)
                return
        if nm in ML.S and rx==0 and rz==0 and d<=.05 and h<=.22 and w>.02:
            al=abs(ry)<.01;u,v=(c[0],c[2]) if al else (c[2],c[0])
            for r,W_,b,s in walls:
                if (W_ in(0,2))!=al or abs(b+s*d/2-v)>.006:continue
                R=RMS[r];lo,hi=(R[2],R[3]) if al else (R[4],R[5]);y=c[1]-Y0[r]
                if u-w/2<lo-.01 or u+w/2>hi+.01:continue
                if h>=.045 and d<=.03 and abs(y-h/2)<.004:return lay(m,mat,r,W_,u-w/2,u+w/2,h)
                if last[0] and last[0][:4]==(r,W_,round(u-w/2,3),round(u+w/2,3)) and h<.04 and 0<=y-last[0][4]<.03:return
        bx0(m,mat,w,h,d,c,ry=ry,rx=rx,rz=rz,**k)
    vic.bx=bx_
    try:ST.inside(put_,g_,RMS,OU,Y0,HH,cuts)
    finally:vic.bx=bx0
    ML.crown(nm,g_,RMS,{**OU,**{k:() for k in VLT}},Y0,HH,H,Hs.get('stairs',[]),vic.mold)
def trims():
    WR=lambda r:ML.wood(nm,RMS[r][0],getattr(ST,'WOOD','white')) if r not in OUT else getattr(ST,'WOOD','white')
    G={};g_=lambda k,mt:G.setdefault((*(k if isinstance(k,tuple) else (k,4 if k in OUT else 5)),mt),K.M())
    def put(r,w,wd,h,d,c,y,o,rr=.003,mt=None):   # c along the wall, o out from it into the room
        WD=mt or WR(r);R=RMS[r];y+=Y0[r];g=G.setdefault((r,w,WD),K.M());al=w in(0,2);base=(R[4],R[2],R[5],R[3])[w] if 'hole' not in RND.get(r,()) else INNER(r,w);s=1 if w<2 else -1
        (vic.bx if VIC else K.B)(g,WD,wd,h,d,(c,y,base+s*o) if al else (base+s*o,y,c),r=rr,seg=.35,ry=0 if al else pi/2)
    wall=lambda r,w,m_=None:ML.Wall(G.setdefault((r,w,m_ or WR(r)),K.M()),m_ or WR(r),w in(0,2),(RMS[r][4],RMS[r][2],RMS[r][5],RMS[r][3])[w],1 if w<2 else -1,Y0[r],vic.bx)
    STR=STR0;dp=.134;hem=Hs.get('hem');cs=.060 if hem else .105 if VIC else .075;cth=.007 if hem else .026 if VIC else .018;cuts={}   # hem: openings in cloth, bound with a flat seam
    for (r,w,a0,a1,y0,y1,n),dx_ in zip(Hs['win'],WX):
        dp=.134+dx_
        if not n:   # an opening only: the house brings its own frame and glass
            if y0<.1:cuts.setdefault((r,w),[]).append((a0,a1))
            continue
        W=a1-a0;c=(a0+a1)/2;e=.012;WW=getattr(ST,'WINW',None);P=lambda wd,h,d,a,y,o:put(r,w,wd,h,d,a,y,o);Q_=(lambda wd,h,d,a,y,o:put(r,w,wd,h,d,a,y,o,mt=WW)) if WW else P   # WINW: linings and casings of the windows in another material than the doors
        Q_(W+2*e,e*2,dp,c,y1+e,-dp/2-.002)   # a hair behind the wall's face
        for s,a in((-1,a0),(1,a1)):Q_(e*2,y1-y0,dp,a+s*e,(y0+y1)/2,-dp/2-.002)
        sl_=y0>.1 and not hem;Q_(W+(.12 if sl_ else 0),.034,dp+(.06 if sl_ else 0),c,y0-.017+(0 if y0>.1 else .006),-dp/2+(.03 if sl_ else 0));hem and P(W+2*cs,cs,cth+.002,c,y0-cs/2,cth/2+.001);f=.045
        ways=[d for d in doors if d['way'] and (d['a'],d['wa'])==(r,w)]
        for i in range(n+1):
            x=a0+W*i/n
            if not any(d['p']+.02<x<d['q']-.02 for d in ways):P(f,y1-y0,.05,x+(f/2 if i==0 else -f/2 if i==n else 0),(y0+y1)/2,-dp+.03)
        P(W,f,.05,c,y1-f/2,-dp+.03);x=a0
        for p,q in [(d['p'],d['q']) for d in ways]+[(a1,a1)]:
            if p-x>.05:P(p-x,f,.05,(x+p)/2,y0+f/2,-dp+.03)
            x=q
        for d in ways:   # the open panes stand slid behind their neighbors
            for s,a in((-1,d['p']),(1,d['q'])):
                pw=min((d['q']-d['p'])/2,W/n)*.96;m=a+s*pw/2
                for t in(-1,1):P(.04,y1-y0-.06,.03,m+t*(pw/2-.02),(y0+y1)/2,-dp+.075)
                for y in(y0+.05,y1-.07):P(pw,.04,.03,m,y,-dp+.075)
        fine=nm in ML.S and not hem and r not in OUT
        if fine:ML.casing(wall(r,w,WW),nm,a0,a1,y0,y1,cs,FANCY and y1-y0>.5,y0<.1);FANCY and y1-y0>.5 and Hs.get('midrail',True) and P(W,.04,.045,c,(y0+y1)/2,-dp+.05)
        else:
            for s,a in((-1,a0),(1,a1)):P(cs,y1-y0+cs,cth,a+s*cs/2,(y0+y1+cs)/2,cth/2)
            P(W+2*cs,cs,cth+.002,c,y1+cs/2,cth/2+.001)
        if FANCY and y1-y0>.5 and not fine:
            P(W+2*cs+.06,.03,.055,c,y1+cs+.012,.026);Hs.get('midrail',True) and P(W,.04,.045,c,(y0+y1)/2,-dp+.05)
            for a in(a0-cs/2,a1+cs/2):P(cs+.018,cs+.018,cth+.014,a,y1+cs/2,cth/2+.006);P(.055,.055,.012,a,y1+cs/2,cth+.016)
        if y0<.1:cuts.setdefault((r,w),[]).append((a0-cs,a1+cs))
    for d in CUT:
        hg=HG(d)
        for r,w in((d['a'],d['wa']),(d['b'],d['wb'])):
            # outside, everything stands 4 mm behind the house's own door trim; inside, the two linings meet without overlapping: nothing in the same plane
            k_=.004 if r in OUT else 0;D_={**d,'p':d['p']-k_,'q':d['q']+k_,'h':HT(d)+k_,'h0':d['h']};d=D_;hg=HG(d)+(0 if r in OUT else deepd(d));dl=hg+.004 if r==d['a'] or k_ else hg-.0035;W=d['q']-d['p'];c=(d['p']+d['q'])/2;e=.012;put(r,w,W+2*e,2*e,dl,c,d['h']+e,-dl/2+.002*(dl>hg),mt=Hs.get('archd',{}).get((d['a'],d['b'])))
            cth_=cth-.002 if k_ else cth;am=Hs.get('archd',{}).get((d['a'],d['b']))   # a masonry arch: lined in its own stone, no wooden frame round it
            for s,a in((-1,d['p']),(1,d['q'])):put(r,w,2*e,d['h'],dl,a+s*e,d['h']/2,-dl/2+.002*(dl>hg),mt=am)
            if am:cuts.setdefault((r,w),[]).append((d['p'],d['q']));continue
            if 't' in d and r==d['a']:   # the bar over the door, the panes and what holds them
                y0,y1=d['h0'],d['h'];put(r,w,W,.066,2*hg+.012,c,y0+.035,-hg);f_=.032;put(r,w,W,f_,.044,c,y1-f_/2,-hg);put(r,w,W,f_,.044,c,y0+.068+f_/2,-hg)
                for s,a in((-1,d['q']),(1,d['p'])):put(r,w,f_,y1-y0-.068,.044,a+s*f_/2,(y0+y1+.068)/2,-hg)
                for i in range(1,d['n']):put(r,w,.024,y1-y0-.10,.034,d['p']+W*i/d['n'],(y0+y1+.068)/2,-hg)
                R=RMS[r];al=w in(0,2);o_=(R[4],R[2],R[5],R[3])[w]+(-hg if w<2 else hg);vic.bx(g_((r,w),'clear'),'clear',W-.05,y1-y0-.12,.005,(c,Y0[r]+(y0+y1+.068)/2,o_) if al else (o_,Y0[r]+(y0+y1+.068)/2,c),r=.001,seg=.35,ry=0 if al else pi/2)
            if nm in ML.S and not hem and r not in OUT:ML.casing(wall(r,w),nm,d['p'],d['q'],0,d['h'],cs,FANCY)
            else:
                for s,a in((-1,d['p']),(1,d['q'])):put(r,w,cs,d['h']+cs,cth_,a+s*cs/2,(d['h']+cs)/2,cth_/2);FANCY and (put(r,w,cs+.016,.24,cth_+.012,a+s*cs/2,.12,cth_/2+.006),put(r,w,cs+.018,cs+.018,cth_+.014,a+s*cs/2,d['h']+cs/2,cth_/2+.007),put(r,w,.055,.055,.012,a+s*cs/2,d['h']+cs/2,cth_+.018))
                put(r,w,W+2*cs,cs,cth_+.002,c,d['h']+cs/2,cth_/2+.001);FANCY and put(r,w,W+2*cs+.05,.03,.055,c,d['h']+cs+.012,.026)
            cuts.setdefault((r,w),[]).append((d['p']-cs,d['q']+cs))
    for d in OVR:
        W=d['q']-d['p'];c=(d['p']+d['q'])/2;e=.012;h=d['hi']-d['lo'];m=(d['lo']+d['hi'])/2
        gs=Hs.get('gallery',{}).get(RMS[d['b']][0]) if not d.get('way') else None   # the galleries round a tall room: the railing of its grand stair, plastered arches
        for r,w in((d['a'],d['wa']),(d['b'],d['wb']))[:1 if gs else 2] if not Hs.get('freeover') else ():   # freeover: open right up to the slanting ceiling, no frame
            y=Y0[r];mt='white' if gs else None;op=d.get('op','');R=RMS[r];TD=2*abs(d['at']-(R[4],R[2],R[5],R[3])[w])-.004 if gs else T2+.004;to=-TD/2 if gs else -T2/2   # under a gallery's arches one lining goes through the whole wall
            u0,u1=d['p']-e*('a' not in op),d['q']+e*('b' not in op);put(r,w,u1-u0,2*e,TD,(u0+u1)/2,d['hi']+e-y,to,mt=mt);put(r,w,u1-u0,2*e,TD,(u0+u1)/2,d['lo']-e+.004-y,to,mt=mt)
            for s,a in((-1,d['p']),(1,d['q'])):('a' if s<0 else 'b') in op or put(r,w,2*e,h,TD,a+s*e,m-y,to,mt=mt)
        z=d['at'];wd=Hs.get('rail','oak');k=g_((d['a'],5),wd);al=d['wa'] in(0,2);bar=lambda l,h_,t,u,y,r,**kw:vic.bx(k,wd,l if al else t,h_,t if al else l,(u,y,z) if al else (z,y,u),r=r,seg=.5)
        if d.get('way') and Hs.get('waybar'):k=g_((d['a'],5),Hs['waybar']);wd=Hs['waybar']   # bar() takes these two when it runs
        if d.get('way'):bar(W,.05,.17,c,d['lo']-.016,.006);continue   # a way through at the head or the foot of half a flight
        if gs:
            hr=RMS[d['b']];flight.gallery(lambda r,mt:g_((r,5),mt),gs,d['a'],d['p'],d['q'],d['lo'],z,al,1 if z<((hr[4]+hr[5])/2 if al else (hr[2]+hr[3])/2) else -1);continue
        bar(W,.05,.08,c,d['lo']+.92,.01);bar(W,.035,.05,c,d['lo']+.10,.005)
        for x in np.arange(d['p']+.06,d['q']-.02,.115):bar(.024,.80,.024,x,d['lo']+.50,.003)
    b=.11;t=.016
    for r in OUT if not VIC else []:
        for w in OUT[r]:
            if w>3:continue
            for _,_,a0,a1,y0,y1,_ in outwin(r,w):   # outside casings
                c=(a0+a1)/2;W=a1-a0
                for s,a in((-1,a0),(1,a1)):put(r,w,.1,y1-y0+.1,.022,a+s*.05,(y0+y1+.1)/2,.011)
                put(r,w,W+.26,.12,.03,c,y1+.06,.014)
                if y0>.1:put(r,w,W+.26,.05,.07,c,y0-.025,.035)
    if VIC:
        ST.outside(lambda r,mt:g_(r if isinstance(r,tuple) else (r,27 if r==EXT else 5),mt),XW,XD,GLASS);[slab(g_((EXT,27),'ext'),p) for p in PL if p[1]==22 and p[5]>.05];gt=None if __import__('os').environ.get('NOGUT') else __import__('gutters').of(nm);gt and __import__('gutters').draw(g_((EXT,27),gt['m']),gt);G_=lambda r,w:G.setdefault((r,w,WR(r)),K.M());skirt(ST,put,g_,cuts,G_);Hs.get('clip') and __import__('ext').clip([m for k,m in G.items() if k[:2]==(EXT,27)],Hs);base.draw(Hs,g_,Y0,HH)
        for x0,x1,za,zb,yb,mt,*sd in STEPR.get(nm,()):   # a rail on both sides of every flight outside that climbs more than half a metre: from, to, top edge, foot, how far down
            m=g_((EXT,27),mt);e=np.sign(zb-za);za+=e*.06;zb-=e*.10;L=abs(zb-za);n=max(1,round(L/.125))
            for x in[x0+.05,x1-.05] if not sd else [(x0+.05,x1-.05)[k] for k in sd[0]]:
                rx=np.arctan2(-yb,L)*e;ln=np.hypot(L,yb);zm=(za+zb)/2
                for y,h,w in((.90,.045,.05),(.16,.025,.03)):vic.bx(m,mt,w,h,ln+.04,(x,yb/2+y,zm),rx=rx,r=.008,seg=.6)
                for u in(0,1):vic.bx(m,mt,.05,1.06,.05,(x,yb*u+.42,za+(zb-za)*u),r=.006,seg=.6);vic.bx(m,mt,.07,.03,.07,(x,yb*u+.965,za+(zb-za)*u),r=.008,seg=.6)
                for i in range(1,n):u=i/n;vic.bx(m,mt,.018,.74,.018,(x,yb*u+.53,za+(zb-za)*u),r=.003,seg=.8)
        for ax,at,a,b_,mt in EDGER.get(nm,()):   # and a rail along the open edges of a high porch
            m=g_((EXT,27),mt);l=b_-a;n=max(2,round(l/.115));q=lambda w,h,t,u,y:vic.bx(m,mt,*((w,h,t) if ax else (t,h,w)),(*((u,y,at) if ax else (at,y,u)),),r=.004,seg=.6)
            for h,t,y in((.05,.08,.90),(.035,.05,.12)):q(l,h,t,(a+b_)/2,y)
            for i in range(1,n):q(.03,.76,.03,a+l*i/n,.51)
        for q in STR:
            if q.get('own'):continue   # drawn by the house itself
            if 'cx' in q:
                up=[t for t in STR if t is not q and t['a']==q['b'] and 'cx' in t and abs(t['cx']-q['cx'])<.05 and t.get('dbl')==q.get('dbl')];spiral.draw(lambda r,mt:g_(r,mt),dict(q,top=Y0[up[0]['b']] if up else Y0[q['b']]+HH[q['b']],low=not any(t['b']==q['a'] and 'cx' in t and abs(t['cx']-q['cx'])<.05 for t in STR)),Y0[q['a']],Y0[q['b']],Y0[q['a']]+HH[q['a']],bool(up));continue
            if q['ax']==0:
                if q.get('stack'):q=dict(q,cover=next(([t['x0'],t['x1']] for t in STR if t is not q and t['a']==q['b'] and abs(t['z0']-q['z0'])<.02),None))
                if 'well' in q:vic.stairx(g_,q,Y0[q['a']],Y0[q['b']],RM0[q['a']][1:6],RM0[q['b']][1:6]);vic.shaft(g_,q,Y0[q['a']]+HH[q['a']],Y0[q['b']],0)
                else:vic.stairx(g_,q,*q['ys'],RM0[q['a']][1:6] if q.get('rw') else None)   # rw: with handrails on the walls of its stairwell
                continue
            if 'ys' in q:vic.stair(g_,dict(q,ra=q.get('ra') or RM0[q['a']][1:6],Ha=HH[q['a']]),*q['ys']);continue
            vic.stair(g_,dict(q,nx=next(([t['x0'],t['x1']] for t in STR if q.get('well') and t is not q and t['a']==q['b'] and t.get('ax')==1 and not(t.get('main') or t.get('sq') or t.get('ys')) and t['x0']<q['x1'] and t['x1']>q['x0'] and t['z0']<q['z1'] and t['z1']>q['z0'] and (Y0[t['b']]-Y0[t['a']])*(t['z1']-q['well'][3]-.045)/(t['z1']-t['z0'])<1),None),ra=RM0[q['a']][1:6],Ha=HH[q['a']],cov=any(t is not q and t['a']==q['b'] and (t.get('main') or t.get('sq')) and t['x0']<q['x1'] and t['x1']>q['x0'] and t['z0']<q['z1'] and t['z1']>q['z0'] for t in STR),over=any(t is not q and t['b']==q['a'] and t.get('well') and t['well'][0]<q['x1'] and t['well'][1]>q['x0'] and t['well'][2]<q['z1'] and t['well'][3]>q['z0'] for t in STR)),Y0[q['a']],Y0[q['b']],RM0[q['b']][1:6]);vic.shaft(g_,q,Y0[q['a']]+HH[q['a']],Y0[q['b']],0)
    elif OUT:outside(G)
    for r,R in enumerate(RMS):
        if r in OUT or VIC:continue
        for w in range(4):
            lo,hi=(R[2],R[3]) if w in(0,2) else (R[4],R[5]);x=lo
            for p,q in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:ML.run(wall(r,w),nm,x,p,b,x>lo+.01,p<hi-.01) if nm in ML.S else put(r,w,p-x,b,t,(x+p)/2,b/2,t/2)
                x=q
    for r,a,b_,c,d in Hs['sky']:
        g=G.setdefault((r,4,'white'),K.M());h=.3;e=.012;H=Y0[r]+HH[r]
        for x,z,w_,l in((a-e,(c+d)/2,2*e,d-c+4*e),(b_+e,(c+d)/2,2*e,d-c+4*e),((a+b_)/2,c-e,b_-a,2*e),((a+b_)/2,d+e,b_-a,2*e)):K.B(g,'white',w_,h,l,(x,H+h/2-.004,z),r=.003,seg=.35)
        for x in(a+.02,b_-.02):K.B(g,'white',.04,.04,d-c,(x,H+h-.02,(c+d)/2),r=.003,seg=.35)
        for z in(c+.02,d-.02):K.B(g,'white',b_-a,.04,.04,((a+b_)/2,H+h-.02,z),r=.003,seg=.35)
    if TK.on and VIC:thicken(G)
    if hasattr(ST,'late'):ST.late(lambda r,mt:G.setdefault((r,27,mt),K.M()))   # trim laid on the walls where they really stand
    return {k:v.parts()[0] for k,v in G.items() if v.p}
def thicken(G):   # the outside of the house moves out by what its walls are thicker than drawn
    global XW,XD
    TK.G=[];TK.C=[];TK.stacks(PL);TK.steep(PL);TK.flats(PL);TK.roofs(PL);TK.towers([(np.asarray(V,float),F) for k,m in G.items() if k[1]==27 for L in m.p.values() for V,F,*o in L])
    for k,m in G.items():
        r,w=k[:2]
        if w>=100:   # hangs on a bent wall, still laid out flat
            q=(w-100)%10;v=np.zeros(3);v[2 if q in(0,2) else 0]=TK.d*(1 if q>1 else -1)*((w-100)//10 not in TK.thin)
            for L in m.p.values():
                for j,(V,*o) in enumerate(L):L[j]=(np.asarray(V,float)+v,*o)
        elif w==27 or r in OUT and w>=4:
            for L in m.p.values():
                for j,(V,F,*o) in enumerate(L):L[j]=((TK.soft if k[2] in thick.THATCH.get(nm,()) else TK.move)(V,F),F,*o)
    sg=lambda w:1 if w>1 else -1;mv=lambda l:[(w,a,b,lo,hi,at+sg(w)*TK.at(w,(a+b)/2,(lo+hi)/2,at)) for w,a,b,lo,hi,at in l]
    for i,g in enumerate(GLASS):
        if g[0]=='q':c=np.array(g[1],float);d=TK.off(c);d=d[np.argmax(np.abs(d).sum(1))];c[:,0]+=d[0];c[:,2]+=d[1];u_=np.cross(c[1]-c[0],c[2]-c[0]);c=c[::-1] if u_[1]<-.35*np.linalg.norm(u_) else c;GLASS[i]=('q',c)   # glass in a roof looks up, or it is a dark mirror from the room below
        elif g[0]=='r':_,r,w,a,b,lo,hi,at=g;GLASS[i]=(_,r,w,a,b,lo,hi,at+sg(w)*TK.d*(r not in TK.thin))
        else:GLASS[i]=mv([g])[0]
    XW,XD=mv(XW),mv(XD);n=len(PL);PL[:]=TK.tops(list(PL),[TK.plane(p,i) if p[1]>=20 else p for i,p in enumerate(PL)]);print('roof bent by',round(getattr(TK,'bent',0),3),'porch walls',getattr(TK,'moved',0))
def outside(G):   # railings, steps, low garden walls and the edge of the roof
    g=lambda r,w:G.setdefault((r,w,'white'),K.M());_,_,x0,x1,z0,z1,*_=RMS[9];st=(4.6,6.6)
    def rail(m,a,b,at,al):
        n=max(1,round((b-a)/1.55));pt=(lambda u,y:(u,y,at)) if al else (lambda u,y:(at,y,u));ry=0 if al else pi/2
        for i in range(n+1):K.B(m,'white',.075,.98,.075,pt(a+(b-a)*i/n,.49),r=.006,seg=.3);K.B(m,'white',.11,.022,.11,pt(a+(b-a)*i/n,1.045),r=.005,seg=.3)
        K.B(m,'white',b-a,.045,.095,pt((a+b)/2,1.012),r=.008,seg=.4,ry=ry)
        for y in(.13,.29,.45,.61,.77,.92):K.B(m,'white',b-a,.012 if y>.13 else .04,.012 if y>.13 else .04,pt((a+b)/2,y),r=.003,seg=.5,ry=ry)
    rail(g(9,0),x0+.06,st[0],z0+.06,True);rail(g(9,0),st[1],x1-.06,z0+.06,True);rail(g(9,1),z0+.06,z1-.06,x0+.06,False);rail(g(9,3),z0+.06,z1-.06,x1-.06,False)
    for i in range(2):y=-.15*(i+1);K.B(g(9,5),'white',st[1]-st[0],.05,.34,((st[0]+st[1])/2,y-.025,z0-.19-.3*i),r=.008,seg=.4);vic.step_(lambda *a:vic.bx(g(9,5),'white',*a),st[0]+.02,st[1]-.02,z0-.19-.3*i,.30,y-.03,-.15*(i+2)-(0 if i<1 else .03),-.48)
    K.B(g(9,5),'white',x1-x0,.2,.03,((x0+x1)/2,-.101,z0-.015),r=.004,seg=.4);[K.B(g(9,5),'white',z1-z0,.2,.03,(x,-.101,(z0+z1)/2),r=.004,seg=.4,ry=pi/2) for x in(x0-.015,x1+.015)]
    _,_,x0,x1,z0,z1,*_=RMS[10]
    def low(m,w,d,c):K.B(m,'white',w,.42,d,(c[0],.21,c[1]),r=.008,seg=.4);K.B(m,'white',w+.05,.05,d+.07,(c[0],.445,c[1]),r=.01,seg=.4)
    low(g(10,1),.16,z1-z0,(x0+.08,(z0+z1)/2));low(g(10,2),1.9,.16,(x0+.95,z1-.08));low(g(10,2),1.75,.16,(x1-.875,z1-.08));low(g(10,3),.16,z1-5.98,(x1-.08,(z1+5.98)/2))
    e=lambda r,x0,x1,z0,z1:(K.B(g(r,8),'white',x1-x0,.2,z1-z0,((x0+x1)/2,H+.09,(z0+z1)/2),r=.01,seg=.5),K.B(g(r,8),'white',x1-x0+.06,.04,z1-z0+.06,((x0+x1)/2,H+.21,(z0+z1)/2),r=.008,seg=.5))
    e(9,-8.6,9.6,-5.9,-5.18);e(10,-8.6,-2.9,4.18,4.85);e(10,-3.4,9.6,5.78,6.45);e(10,-3.4,-2.75,4.85,5.78)
ARCH=Hs.get('arch')   # a round roof over tall rooms: half its width, where it springs, how far it rises; the walls and ceiling stop just under it
def arched(P,w):
    hw,ys,ri,e=(*ARCH,2)[:4];bow=lambda t:max(0,1-t**e)**(1/e);top=lambda x:ys+ri*bow(abs(x)/hw);wide=lambda y:hw*bow(min(1,max(y-ys,0)/ri));R=[]   # e: 2 a round roof, 1 a ridge like a tent's
    for q in P:
        q=[np.array(c,float) for c in q];x0,x1=min(c[0] for c in q),max(c[0] for c in q);y0,y1=min(c[1] for c in q),max(c[1] for c in q)
        if w in(1,3):t=top(x0);R+=[[np.array((c[0],min(c[1],t),c[2])) for c in q]] if y0<t-.01 else [];continue
        if w==4:h=wide(y0);R.append([np.array((np.clip(c[0],-h,h),c[1],c[2])) for c in q]);continue
        if y1<=ys:R.append(q);continue
        ys_=[y0,*[y for y in np.arange(ys,y1,.14) if y>y0+.01],y1];up=q[0][1]>q[2][1];lf=q[0][0]<q[1][0]
        for a,b in zip(ys_,ys_[1:]):
            ha,hb=wide(a),wide(b);A=(max(x0,-ha),min(x1,ha));B=(max(x0,-hb),min(x1,hb))
            if A[1]-A[0]<.01:continue
            if B[1]<B[0]:B=(np.clip(sum(A)/2,-hb,hb),)*2
            c=[(B[0],b),(B[1],b),(A[1],a),(A[0],a)];c=c if up else [c[3],c[2],c[1],c[0]];c=c if lf else [c[1],c[0],c[3],c[2]];R.append([np.array((u,v,q[0][2])) for u,v in c])
    return R
def holes_(r,w):   # openings in the floor or ceiling of a round room
    R=RMS[r];h=[[(q['well'][i],q['well'][j]) for i,j in((0,2),(1,2),(1,3),(0,3))] if 'cx' not in q else ringw.circ(q['cx'],q['cz'],q['r1']+.03,48) for q in STR if ('well' in q or 'cx' in q) and ((q['a'],4)==(r,w) or (q['b'],5)==(r,w))]
    if 'hole' in RND.get(r,{}):h.append(ringw.circ(*RND[r]['hole']))
    return h
def quads(p):   # a wall under a slanting ceiling ends where it meets it; the ceiling is as many flat faces as it has planes
    if p[1]<6 and p[1]!=5 and p[0] in VLT:
        V=VLT[p[0]]
        if p[1]<4:return vault.under(*quads0(p),V)
        r=p[0];R=RMS[r];Q=ringw.ring([ringw.Side(ringw.stations(R,k,OPW(r,k),.03,RND[r].get('flat',.58),RND[r].get('kind','round'))) for k in range(4)]) if r in RND else np.array([(R[2]-.03,R[4]-.03),(R[3]+.03,R[4]-.03),(R[3]+.03,R[5]+.03),(R[2]-.03,R[5]+.03)]);P=[];F=[]
        for k,c in vault.faces(V,Q):
            if k in VOP[r]:continue
            b=len(P);n=vault.normal(V,k);P+=list(c);f=[[b,b+i,b+i+1] for i in range(1,len(c)-1)];F+=f if vault.newell(c)@n>0 else [q[::-1] for q in f]
        if not P:c=vault.faces(V,Q)[0][1][:3];P=list(c.mean(0)+(c-c.mean(0))*.01);F=[[0,1,2]]   # all of glass
        return np.array(P),np.array(F)
    if p[1] in(20,21) and len(p)>11 and p[11] and Hs.get('xvault'):   # the outside of a round wall ends under its dome
        P,F=quads0(p)
        for x,z,R_,y0,V in Hs['xvault']:
            if len(P) and np.hypot(P[:,0]-x,P[:,2]-z).max()<R_ and P[:,1].max()>y0+.02 and P[:,1].min()<y0+9:P,F=vault.under(P,F,V,-.03)
        return P,F
    return quads0(p)
def quads0(p):
    if len(p)>11 and p[11]:   # a wall that bends
        sd,sg=p[11][:2];y=p[2][1];sw,sh,hs=p[5],p[6],p[9];inn=p[1]<6;e=.03 if inn else 0;us=sorted({0.,sw,*[float(np.clip(x,0,sw)) for h in hs for x in h[:2]],*[float(l) for l in sd.Q[:,5]]});us=[u for i,u in enumerate(us) if not i or u-us[i-1]>1e-4];vs=sorted({-e,sh+e,*[(sh+e if x>sh-.01 else -e if x<.01 else x) for h in hs for x in h[2:]]});P=[];F=[]
        for a,b in zip(us,us[1:]):
            (A,B),_=sd.at([a,b])
            for c,f in zip(vs,vs[1:]):
                if any(h[0]<(a+b)/2<h[1] and h[2]<(c+f)/2<h[3] for h in hs):continue
                k=len(P);P+=[(A[0],y-c,A[1]),(B[0],y-c,B[1]),(B[0],y-f,B[1]),(A[0],y-f,A[1])];n=sd.at([(a+b)/2])[1][0]*sg;g=np.cross(np.subtract(P[k+1],P[k]),np.subtract(P[k+3],P[k]));F+=[[k,k+1,k+2],[k,k+2,k+3]] if g[0]*n[0]+g[2]*n[1]>0 else [[k,k+2,k+1],[k,k+3,k+2]]
        return np.array(P),np.array(F)
    if p[1] in(4,5) and (p[0] in RND or any('cx' in q and ((q['a'],4)==tuple(p[:2]) or (q['b'],5)==tuple(p[:2])) for q in STR)):   # the floor or ceiling of a round room
        r,w=p[:2];y=p[2][1];R=RMS[r];e_=.03 if r not in OUT else 0;S_=None if r not in RND else [ringw.Side(ringw.stations(R,k,OPW(r,k),.03 if r not in OUT else 0.,RND[r].get('flat',.58),RND[r].get('kind','round'))) for k in range(4)];Q,F=ringw.fill(ringw.ring(S_) if S_ else [(R[2]-e_,R[4]-e_),(R[3]+e_,R[4]-e_),(R[3]+e_,R[5]+e_),(R[2]-e_,R[5]+e_)],holes_(r,w));P=np.stack([Q[:,0],np.full(len(Q),y),Q[:,1]],1);N=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])[:,1];F=np.where((N*p[7][1]<0)[:,None],F[:,::-1],F)
        if w==5 and r not in OUT:   # and on under each doorway, half from either side
            for d in CUT:
                for q,k in((d['a'],d['wa']),(d['b'],d['wb'])):
                    if q!=r or 'hole' in RND.get(r,{}):continue
                    s=1 if k>1 else -1;t0=BASEW(r,k)+s*.03;lo,hi=sorted((t0,BASEW(r,k)+s*(HG(d)+deepd(d))));b=len(P);c=[(d['p'],lo),(d['p'],hi),(d['q'],hi),(d['q'],lo)] if k in(0,2) else [(lo,d['p']),(lo,d['q']),(hi,d['q']),(hi,d['p'])];P=np.r_[P,[(x,y,z) for x,z in c]];F=np.r_[F,[[b,b+1,b+2],[b,b+2,b+3]]]
        return P,F
    if len(p)>10 and p[10]:   # a gable or a hip: any shape; openings only where the house asks for them (cutpoly)
        o,u,v=map(np.array,p[2:5]);q_=np.array(p[10],float);e_=np.roll(q_,-1,0)-q_;c_=e_[:,0]*np.roll(e_[:,1],-1)-e_[:,1]*np.roll(e_[:,0],-1);cc_=c_.min()<-1e-6 and c_.max()>1e-6;hk=[[(a,c),(b,c),(b,d),(a,d)] for a,b,c,d in p[9]] if Hs.get('cutpoly') and p[9] else [];q_,F=ringw.fill(q_,hk) if cc_ or hk else (q_,np.array([[0,i,i+1] for i in range(1,len(q_)-1)]));P=np.array([o+u*a+v*b for a,b in q_]);N=np.cross(P[F[0][1]]-P[F[0][0]],P[F[0][2]]-P[F[0][0]]);return P,(F[:,::-1] if N@np.array(p[7])<0 else F)
    r,w,o,u,v,sw,sh,nn,al,hs=p[:10];o,u,v=map(np.array,(o,u,v));e=.03 if w<6 and r not in OUT else 0;fix=lambda a,s:-e if a<.01 else s+e if a>s-.01 else a
    hs=[(fix(a,sw),fix(b,sw),fix(c,sh),fix(d,sh)) for a,b,c,d in hs];us=sorted({-e,sw+e,*[h[0] for h in hs],*[h[1] for h in hs]});vs=sorted({-e,sh+e,*[h[2] for h in hs],*[h[3] for h in hs]});P=[]
    for i in range(len(us)-1):
        for j in range(len(vs)-1):
            a,b=(us[i]+us[i+1])/2,(vs[j]+vs[j+1])/2
            if any(h[0]<a<h[1] and h[2]<b<h[3] for h in hs):continue
            P.append([o+u*a+v*b for a,b in((us[i],vs[j]),(us[i+1],vs[j]),(us[i+1],vs[j+1]),(us[i],vs[j+1]))])
    if w==5 and r not in OUT or w==5 and r==10:   # the floor runs under each doorway, half from either side
        for d in CUT:
            for q,k in((d['a'],d['wa']),(d['b'],d['wb'])):
                if q!=r:continue
                R=RMS[r];s=1 if k>1 else -1;t0=(R[4],R[2],R[5],R[3])[k];lo,hi=sorted((t0,t0+s*(HG(d)+deepd(d))));y_=Y0[r];P.append([np.array(c,float)+[0,y_,0] for c in(((d['p'],0,lo),(d['q'],0,lo),(d['q'],0,hi),(d['p'],0,hi)) if k in(0,2) else ((lo,0,d['p']),(hi,0,d['p']),(hi,0,d['q']),(lo,0,d['q'])))])
    if w==5 and r in OUT:   # two terraces joined by an open way: the first one's floor goes on to the second's, along all they share
        for d in doors:
            if not d['way'] or d['a']!=r or d['b'] not in OUT or abs(Y0[r]-Y0[d['b']])>.02 or r in RND or d['b'] in RND:continue
            A_,B_=RMS[r],RMS[d['b']];k=d['wa'];t0=(A_[4],A_[2],A_[5],A_[3])[k];t1=(B_[4],B_[2],B_[5],B_[3])[d['wb']];l_=2 if k in(0,2) else 4;a_,b_=max(A_[l_],B_[l_]),min(A_[l_+1],B_[l_+1]);lo,hi=sorted((t0,t1))
            if .02<hi-lo<.21:P.append([np.array(c,float)+[0,Y0[r],0] for c in(((a_,0,lo),(b_,0,lo),(b_,0,hi),(a_,0,hi)) if k in(0,2) else ((lo,0,a_),(hi,0,a_),(hi,0,b_),(lo,0,b_)))])
    if ARCH and w<5 and Y0[r]+HH[r]>ARCH[1]+1:P=arched(P,w)
    P=np.array(P).reshape(-1,3);k=np.arange(0,len(P),4)[:,None];F=np.concatenate([k+[0,1,2],k+[0,2,3]]);N=np.cross(P[1]-P[0],P[3]-P[0]);return P,(F[:,::-1] if N@np.array(nn)<0 else F)
T=trims();import sashes;LV,LW=sashes.split(T,Hs['win'],RMS,Y0,nm,[d for d in doors if d['way']],WX);
if RND:   # bend the trim of the round rooms into place, and what hangs on the outside of them
    for (r,w,mt),t in list(T.items()):
        if r in RND and w<4:T[r,w,mt]=ringw.bend_part(t,SDW[r,w],w,BASEW(r,w),1 if w<2 else -1)
        if w>=100:   # 100+10*room+side: an outer wall of that room
            q,k=divmod(w-100,10);b_=ringw.bend_part(t,SDW[q,k],k,BASEW(q,k),1 if k<2 else -1);del T[r,w,mt];o=T.get((r,27,mt))
            if o is None:T[r,27,mt]=b_;continue
            m=len(o['P']);m2=len(b_['P']);lf0,lf1=o.get('lf') or [],b_.get('lf') or [];v0=lf0[0][1] if lf0 else m;v1=lf1[0][1] if lf1 else m2   # what stands still first, then the leaves of both
            j2=lambda x,y:np.concatenate([x[:v0],y[:v1],x[v0:],y[v1:]]);sh0=lambda f:np.where(f<v0,f,f+v1);sh1=lambda f:np.where(f<v1,f+v0,f+m);F0,F1=np.asarray(o['F']),np.asarray(b_['F']);a_=F0[:,0]<v0;c_=F1[:,0]<v1
            T[r,27,mt]=dict(P=j2(o['P'],b_['P']),N=j2(o['N'],b_['N']),F=np.concatenate([sh0(F0[a_]),sh1(F1[c_]),sh0(F0[~a_]),sh1(F1[~c_])]),**({'C':j2(o['C'],b_['C'])} if o.get('C') is not None and b_.get('C') is not None else {}),**({'lf':[[j,a+v1,b+v1] for j,a,b in lf0]+[[j,a+m,b+m] for j,a,b in lf1]} if lf0 or lf1 else {}))
    if Hs.get('clip'):   # what was bent into place last must not stand in a room or a doorway either
        bad_=__import__('ext').within(Hs)
        for (r,w,mt),t in T.items():
            if r!=EXT or w!=27 or mt=='turf':continue
            F0=np.asarray(t['F']);v0=t['lf'][0][1] if t.get('lf') else len(t['P']);t['F']=F0[~(bad_(t['P'],F0)&(F0[:,0]<v0))]
    for i,q in enumerate(GLASS):
        if q[0]!='r':continue
        _,r,w,a,b,lo,hi,at_=q;c=np.array([(x,y,at_) if w in(0,2) else (at_,y,x) for x,y in((a,lo),(b,lo),(b,hi),(a,hi))],float);c=ringw.bend(c,np.zeros((4,3)),SDW[r,w],w,BASEW(r,w),1 if w<2 else -1)[0];n_=np.cross(c[1]-c[0],c[2]-c[0]);m_=c.mean(0)-[(RMS[r][2]+RMS[r][3])/2,0,(RMS[r][4]+RMS[r][5])/2];GLASS[i]=('q',c if n_@(m_*[1,0,1])>0 else c[::-1])
    for i,q in enumerate(LV):
        r,w,a,b=Hs['win'][q['w']][:4]
        if r in RND:LV[i]=ringw.bend_leaf(q,SDW[r,w],w,BASEW(r,w),1 if w<2 else -1,(a+b)/2)
P=[];F=[];ow=[];o=0;NP=len(PL)
for i,p in enumerate(PL):a,b=quads(p);P.append(a);F.append(b+o);ow+=[i]*len(b);o+=len(a)
for (r,w,mt),t in T.items():
    if mt in('stain','clear'):continue   # daylight comes through glass
    P.append(t['P']);F.append(t['F']+o);ow+=[NP+r]*len(t['F']);o+=len(t['P'])
P=np.concatenate(P);F=np.concatenate(F);ow=np.array(ow);FN=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);FN/=np.linalg.norm(FN,axis=1,keepdims=True)+1e-12
if '--geo' in sys.argv:
    import pickle
    def nm_(p):return f'ext.{p[1]-20}' if p[1]>=20 else f'{RMS[p[0]][0]}.{p[1]}'
    it=[(nm_(p),nm_(p),*quads(p)) for p in PL]+[(f"{'outside' if w==27 else RMS[r][0]}:{w}:{mt}",mt,t['P'],t['F']) for (r,w,mt),t in T.items()]
    pickle.dump(dict(items=it),open(f'/tmp/claude-0/s/865137171667/scratchpad/geo_{nm}.pkl','wb'));sys.exit()
if '--ext' in sys.argv:   # hand the outside of the house to street.py: faces, trim, panes and front doors
    import pickle
    key=lambda r,w:f'ext.{w-20}' if w>=20 else 'ext.0' if w<4 and VIC else f'{RMS[r][0]}.{w}'
    RG={}
    if not VIC and OUT:outside(RG)
    pickle.dump(dict(tk=TK if TK.on and VIC else None,planes=[(key(p[0],p[1]),*quads(p),p[2],p[3],p[4],p[5],p[6],p[7],p[11] if len(p)>11 else None,p[12] if len(p)>12 else None) for p in PL if p[1]>=20 or p[0] in OUT],trim=[(mt,t['P'],t['N'],t['F'],t['C'] if mt=='stain' else None) for (r,w,mt),t in T.items() if w==27 or r in OUT],lf=[t.get('lf') for (r,w,mt),t in T.items() if w==27 or r in OUT],leaf=LV,rail=[(mt,*[t[k] for k in 'PNF']) for (r,w,mt),t in ((k,v.parts()[0]) for k,v in RG.items() if v.p and k[1]!=8)],glass=GLASS,xd=XD if VIC else [],xw=XW if VIC else [],path=Hs.get('path'),drive=Hs.get('drive'),gy=Hs.get('gy',-.45),rooms=[(*R[:6],Y0[i],HH[i],i in OUT) for i,R in enumerate(RMS)],win=Hs['win'],doors=doors),open(f'/tmp/claude-0/s/865137171667/scratchpad/ext_{nm}.pkl','wb'));sys.exit()
S=rs.EmbreeScene();TriangleMesh(S,P[F].astype('f4'));A_=lambda i:np.array([p[i] for p in PL],float);PO,PU,PV,PW,PH=A_(2),A_(3),A_(4),A_(5),A_(6)
shape=lambda p:(max(2,int(round(p[6]/TX))),max(2,int(round(p[5]/TX))));SH=np.array([shape(p) for p in PL]);OF=np.concatenate([[0],np.cumsum(SH[:,0]*SH[:,1])]);RAD=None;TRIM=np.tile([1.2,1.15,1.05],(NR,1))
CRV={i:p[11] for i,p in enumerate(PL) if len(p)>11 and p[11]}
def norms(p):   # which way each spot of a wall faces: one direction, or one for every spot
    if p[1]==4 and p[0] in VLT:q=texels(p);return vault.normal(VLT[p[0]],vault.which(VLT[p[0]],q[:,0],q[:,2]))
    if not(len(p)>11 and p[11]):return np.array(p[7],float)
    h,w=shape(p);n=p[11][0].at((np.arange(w)+.5)*p[5]/w)[1]*p[11][1];return np.tile(np.stack([n[:,0],np.zeros(w),n[:,1]],1),(h,1))
def within(P,r):   # spots of a round room's floor that lie behind its walls: just inside instead
    R=RMS[r];q=ringw.ring([SDW[r,k] for k in range(4)]);P=P.copy();n=len(q)
    for _ in range(2):
        for i in range(n):
            a,b=q[i],q[(i+1)%n];d=b-a;m=np.array([-d[1],d[0]])/np.hypot(*d);m=m if m@(np.array([(R[2]+R[3])/2,(R[4]+R[5])/2])-a)>0 else -m;k=np.maximum(0,.03-((P[:,[0,2]]-a)@m));P[:,0]+=m[0]*k;P[:,2]+=m[1]*k
    if 'hole' in RND[r]:x,z,c=RND[r]['hole'][:3];d=np.hypot(P[:,0]-x,P[:,2]-z) if len(RND[r]['hole'])<4 else np.max([(P[:,0]-x)*np.cos(k*pi/4)+(P[:,2]-z)*np.sin(k*pi/4) for k in range(8)],0);k=np.maximum(1,(c+.03)/np.maximum(d,1e-3));P[:,0]=x+(P[:,0]-x)*k;P[:,2]=z+(P[:,2]-z)*k
    return P
def texels(p):
    q=texels0(p)
    if p[1]<5 and p[0] in VLT:q=np.array(q);t=vault.top(VLT[p[0]],q[:,0],q[:,2]);q[:,1]=t if p[1]==4 else np.minimum(q[:,1],t-.03)
    return q
def texels0(p):
    h,w=shape(p);u,v=np.meshgrid((np.arange(w)+.5)*p[5]/w,(np.arange(h)+.5)*p[6]/h)
    if len(p)>11 and p[11]:q=p[11][0].at(u.ravel())[0];return np.stack([q[:,0],p[2][1]-v.ravel(),q[:,1]],1)
    if p[0] in RND and p[1] in(4,5):return within(np.array(p[2])+u.reshape(-1,1)*np.array(p[3])+v.reshape(-1,1)*np.array(p[4]),p[0])
    return np.array(p[2])+u.reshape(-1,1)*np.array(p[3])+v.reshape(-1,1)*np.array(p[4])
def radiance(O,D):
    h=S.run(O.astype('f4'),D.astype('f4'),output=1);t=h['primID'];hit=t>=0;c=np.empty((len(O),3));m=~hit;c[m]=sky(D[m]);k=np.nonzero(hit)[0];q=O[k]+D[k]*h['tfar'][k][:,None];w=ow[t[k]];tr=w>=NP;c[k[tr]]=TRIM[np.minimum(w[tr]-NP,len(TRIM)-1)]*(.8+.4*np.abs(FN[t[k[tr]],1:2]))
    k=k[~tr];w=w[~tr];r=q[~tr]-PO[w];hh,ww=SH[w,0],SH[w,1];x=(r*PU[w]).sum(1)
    for c_ in np.intersect1d(w,list(CRV)) if CRV else ():m_=w==c_;x[m_]=CRV[c_][0].near(q[~tr][m_][:,[0,2]])
    x=np.clip(x/PW[w]*ww-.5,0,ww-1.001);y=np.clip((r*PV[w]).sum(1)/PH[w]*hh-.5,0,hh-1.001);i=x.astype(int);j=y.astype(int);fx=(x-i)[:,None];fy=(y-j)[:,None];b=OF[w]+j*ww+i;c[k]=(RAD[b]*(1-fx)+RAD[b+1]*fx)*(1-fy)+(RAD[b+ww]*(1-fx)+RAD[b+ww+1]*fx)*fy;return c
def gather(O,N,n,seed):
    N=np.asarray(N,float)
    if N.ndim==1:N=N[None]
    a=np.array([0,1.,0]) if abs(N[0,1])<.9 else np.array([1.,0,0]);t=np.cross(a,N);q_=abs(t).max(1)<1e-6;t[q_]=np.cross(np.array([1.,0,0]) if a[1] else np.array([0,1.,0]),N[q_]);t/=np.linalg.norm(t,axis=1,keepdims=True);b=np.cross(N,t);g=np.random.RandomState(seed);acc=np.zeros((len(O),3));O=O+N*.003
    for k in range(n):r=np.sqrt((k+g.rand(len(O)))/n);ph=2*pi*(k*.618034+g.rand(len(O))*.35);acc+=radiance(O,(r*np.cos(ph))[:,None]*t+(r*np.sin(ph))[:,None]*b+np.sqrt(1-r*r)[:,None]*N)
    return acc/n
def job(a):
    global RAD,TRIM
    i,f,n,s=a;d=np.load(f);RAD,TRIM=d['r'],d['t'];p=PL[i];return gather(texels(p),norms(p),n,s).reshape(*shape(p),3)
def job2(a):
    global RAD,TRIM
    O,N,f,n,s=a;d=np.load(f);RAD,TRIM=d['r'],d['t'];return gather(O,N,n,s)
if __name__=='__main__':
    RT='--retrim' in sys.argv
    if RT:   # only the woodwork anew; the light stays as it was baked
        old=zlib.decompress(open(f'site/{nm}.bin','rb').read());n_=struct.unpack('<I',old[:4])[0];R0=json.loads(old[4:4+n_]);pl_=[p for p in R0['parts'] if p['m']=='plane'];assert len(pl_)==NP and all(tuple(q['lm'])==shape(p)[::-1] for q,p in zip(pl_,PL)),'the walls have changed: bake again'
        tail=old[4+n_+sum(p['v']*24+p['i']*4 for p in R0['parts']):];C0=[r['c0'] for r in R0['rooms']];gx,gy,gz=R0['grid'];AC=R0['atlas'][0]//512;E=[np.empty(shape(p)+(0,)) for p in PL]
    else:
        sun=[]
        for p in PL:O=texels(p)+norms(p)*.004;nl=np.maximum(0,norms(p)@SUN);vis=S.run(O.astype('f4'),np.tile(SUN,(len(O),1)).astype('f4'),query='DISTANCE')>50;sun.append((vis*nl).reshape(*shape(p),1)*SC)
        rad=[s*np.array(p[8]) for s,p in zip(sun,PL)];tmp=f'/tmp/claude-0/s/865137171667/scratchpad/bake_{nm}.npz';flat=lambda l:np.concatenate([a.reshape(-1,3) for a in l]);TR=TRIM.copy()
        with Pool(4) as pool:
            for it in range(5):
                np.savez(tmp,r=flat(rad),t=TR);n=max(8,int((64,64,80,110,420 if NR==1 else 300)[it]*QF));E=pool.map(job,[(i,tmp,n,it*7+i) for i in np.argsort(-SH.prod(1))],chunksize=1);E=dict(zip(np.argsort(-SH.prod(1)),E));E=[np.stack([gaussian_filter(E[i][:,:,c],(5. if PL[i][0]<NR and PL[i][0] not in OUT and Y0[PL[i][0]]<-1.5 else 4. if PL[i][0]<NR and PL[i][0] not in OUT and all(w_[0]!=PL[i][0] for w_ in Hs['win']) else 1.0) if it==4 else 1.5,mode='nearest') for c in range(3)],2) for i in range(NP)];rad=[(s+e)*np.array(p[8]) for s,e,p in zip(sun,E,PL)]
                TR=np.array([np.mean([E[i].mean((0,1)) for i,p in enumerate(PL) if p[0]==r and p[1]<4 or p[0]==r and r in OUT and p[1]<20],0)*.8 for r in range(NR)]);print(it,TR.mean(1).round(2),flush=True)
            np.savez(tmp,r=flat(rad),t=TR);g0=(14,6,12) if NR==1 else (12,6,10);gx,gy,gz=g0;gr=np.stack(np.meshgrid(np.arange(gx),np.arange(gy),np.arange(gz),indexing='ij'),-1).reshape(-1,3);O=np.concatenate([(lambda q:np.c_[q[:,0],np.minimum(q[:,1],vault.top(VLT[i],q[:,0],q[:,2])-.06),q[:,2]] if i in VLT else q)((lambda q:within(q,i) if i in RND else q)(np.array([R[2],Y0[i],R[4]])+(gr+.5)/g0*[R[3]-R[2],HH[i],R[5]-R[4]])) for i,R in enumerate(RMS)]);A=pool.map(job2,[(O,n,tmp,max(20,int(500*QF)),k) for k,n in enumerate([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)])])
        RAD,TRIM=flat(rad),TR
        def dirs(w,h):u,v=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h);t=v*pi;p=(u-.5)*2*pi;return np.stack([np.sin(t)*np.sin(p),np.cos(t),-np.sin(t)*np.cos(p)],2).reshape(-1,3),np.sin(t).ravel()
        ds,sa=dirs(128,64);KS=[]
        for (w_,h_),e in(((128,64),90),((64,32),28),((32,16),9),((32,16),3)):k=np.clip(dirs(w_,h_)[0]@ds.T,0,1)**e*sa;KS.append((w_,h_,k/k.sum(1,keepdims=True)))
        AT=[];C0=[];d=dirs(512,256)[0]
        for i,R in enumerate(RMS):
            c0=np.array([(R[2]+R[3])/2+(.5*(-1 if ST is craft else 1) if VIC and R[0] in('hall','landing','foyer','gallery') else 0),Y0[i]+1.25,(R[4]+R[5])/2+(.2 if NR==1 else 0)]);C0.append(c0.tolist());pano=np.minimum(radiance(np.tile(c0,(len(d),1)),d).reshape(256,512,3),24);s2=pano.reshape(64,4,128,4,3).mean((1,3)).reshape(-1,3);at=np.zeros((320,512,3));at[:256]=pano;x=0
            for w_,h_,k in KS:at[256:256+h_,x:x+w_]=(k@s2).reshape(h_,w_,3);x+=w_+2
            AT.append(at)
        G=np.stack(A,1).reshape(NR,gx,gy,gz,6,3);lvl=np.array([np.mean([E[i].mean() for i,p in enumerate(PL) if p[0]==r and p[1]<6-2*(r not in OUT)]) for r in range(NR)]);GA=np.clip((1.28/lvl)**.55,.75,2.4)*np.array([9 if R[0] in('cellar','boiler') or R[0]=='mech' and Y0[RMS.index(R)]<-1.5 else 10 if R[0]=='shop' else 5.5 if Y0[RMS.index(R)]<-1.5 else 1 for R in RMS])**(.12 if nm=='brown' else 1) if NR>1 else np.ones(1);GA=np.array([(3.0/lvl[i] if i in(8,9) and not VIC else 2.4/lvl[i]) if i in OUT else g for i,g in enumerate(GA)]);print('level',lvl.round(2),'gain',GA.round(2))   # eyes adjust to darker rooms
        XG=2.0/np.mean([e.mean() for e,p in zip(E,PL) if p[1]>=20]) if VIC else 1;E=[e*(XG if p[1]>=20 else GA[p[0]]) for e,p in zip(E,PL)];G=G*GA[:,None,None,None,None,None]
        if VIC:   # daylight under a clear sky is very blue: the eye takes most of that out
            ds_=lambda e:e*.45+(e@[.3,.59,.11])[...,None]*np.array([1.03,1,.955])*.55
            E=[ds_(e) if p[1]>=20 or p[0] in OUT else e for e,p in zip(E,PL)]
            for i in OUT:G[i]=ds_(G[i])
            DN=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float)   # walls round a court or a terrace: as bright as everything else that stands there, not measured by the sunny fronts
            for k,(p,e) in enumerate(zip(PL,E)):
                if p[1]<20 or abs(p[7][1])>.3:continue
                q=np.array([np.array(p[2])+np.array(p[3])*p[5]*u+np.array(p[4])*p[6]*v+np.array(p[7])*.35 for u in(.1,.3,.5,.7,.9) for v in(.1,.3,.5,.7,.9)]);ins=[(i,sum(bool(np.all(c>=[RMS[i][2],Y0[i],RMS[i][4]]) and np.all(c<=[RMS[i][3],Y0[i]+HH[i],RMS[i][5]])) for c in q)) for i in OUT];n=sum(c for _,c in ins)
                if n<13:continue
                t=sum(c*G[i][...,int(np.argmax(DN@np.array(p[7],float))),:].mean() for i,c in ins)/n;f=float(np.clip(t/max(e.mean(),1e-3),1,3.5));E[k]=e*f;print('court wall',p[1],np.round(p[2],1),'x',round(f,2))
        AT=[a*g for a,g in zip(AT,GA)];AC=4 if NR>24 else 2 if NR>12 else 1;AT+=[AT[0]*0]*(-NR%AC);atlas=np.concatenate([np.concatenate(AT[i:i+AC],1) for i in range(0,len(AT),AC)]);AT=AT[:NR]
    parts=[];blob=b'';qz=0xFFF0;hf=lambda a:(np.minimum(a,60000).astype('<f2').view('<u2')&qz).tobytes();lm=[]
    def mesh(P,N,F):
        global blob
        return P.astype('<f4').tobytes()+N.astype('<f4').tobytes()+F[:,::-1].astype('<u4').tobytes()
    for p,e in zip(PL,E):
        a,f=quads(p);N_=np.tile(np.array(p[7],float),(len(a),1));cv={}
        if p[1]==4 and p[0] in VLT:cv=dict(vlt=1);n_=np.cross(a[f[:,1]]-a[f[:,0]],a[f[:,2]]-a[f[:,0]]);n_/=np.linalg.norm(n_,axis=1,keepdims=True)+1e-12;N_=np.zeros_like(a);[np.add.at(N_,f[:,k_],n_) for k_ in range(3)];N_/=np.linalg.norm(N_,axis=1,keepdims=True)+1e-12
        if len(p)>12:f_=np.clip((a-np.array(p[2]))@np.array(p[4])/p[6],0,1)[:,None];N_=np.array(p[12][0])*(1-f_)+np.array(p[12][1])*f_;N_/=np.linalg.norm(N_,axis=1,keepdims=True)
        if len(p)>11 and p[11]:N_,l_=ringw.along(a,f,*p[11]);N_[:,1]=l_;cv=dict(crv=[round(v,5) for v in p[11][2]])   # where the height of its normal would be (always nothing) a bent wall carries the length along it
        parts.append(dict(n='plane',r=p[0],w=p[1],m='plane',v=len(a),i=int(f.size),o=p[2],ua=p[3],va=p[4],sz=[p[5],p[6]],lm=[e.shape[1],e.shape[0]],**cv));blob+=mesh(a,N_,f);RT or lm.append(hf(e))
    for (r,w,mt),t in T.items():parts.append(dict(n='trim',r=r,w=w,m='trim',mat=mt,v=len(t['P']),i=int(t['F'].size),**({'lf':t['lf']} if t.get('lf') else {})));blob+=mesh(t['P'],t['N'] if mt!='stain' else np.array(t['C'],float)[:,:3],t['F'])   # colored glass carries its color where its normals would be
    WT=[TK.sides(i) for i in range(NR)]
    if NR>1:   # tops of the walls, for looking down into the house
        for lv in sorted(set(Y0)):
            I_=[R for R in INR if (R[8] if len(R)>8 else 0)==lv and RMS.index(R) not in VLT];
            if not I_:continue
            r0=RMS.index(I_[0]);yt=max(Y0[RMS.index(R)]+HH[RMS.index(R)] for R in I_)
            t_=lambda R:WT[RMS.index(R)];X=sorted({v for R in I_ for v in(R[2]-t_(R)[1],R[2],R[3],R[3]+t_(R)[3])});Z=sorted({v for R in I_ for v in(R[4]-t_(R)[0],R[4],R[5],R[5]+t_(R)[2])});Q=[]
            for i in range(len(X)-1):
                for j in range(len(Z)-1):
                    cx,cz=(X[i]+X[i+1])/2,(Z[j]+Z[j+1])/2
                    if not any(R[2]<cx<R[3] and R[4]<cz<R[5] for R in I_) and any(R[2]-t_(R)[1]<cx<R[3]+t_(R)[3] and R[4]-t_(R)[0]<cz<R[5]+t_(R)[2] for R in I_ if RMS.index(R) not in RND):Q+=[(X[i],yt,Z[j]),(X[i],yt,Z[j+1]),(X[i+1],yt,Z[j+1]),(X[i+1],yt,Z[j])]
            for R in I_:
                if RMS.index(R) in RND:
                    for w in range(4):
                        a_,b_=(SIDE(RMS.index(R),w,o_).Q[:,1:3] for o_ in(0.,max(t_(R))))
                        for i in range(len(a_)-1):
                            c_=[a_[i],a_[i+1],b_[i+1],b_[i]];s_=sum(c_[j][0]*c_[(j+1)%4][1]-c_[(j+1)%4][0]*c_[j][1] for j in range(4))
                            if abs(s_)>1e-7:Q+=[(x,yt,z) for x,z in(c_[::-1] if s_>0 else c_)]
            RR_=[((R[2],Y0[i_],R[4]),(R[3],Y0[i_]+HH[i_],R[5]),0) for R in I_ for i_ in[RMS.index(R)]];Q=[(x,capfix.at(sum(q[0] for q in Q[j_//4*4:j_//4*4+4])/4,sum(q[2] for q in Q[j_//4*4:j_//4*4+4])/4,RR_,lv,yt),z) for j_,(x,_,z) in enumerate(Q)]   # as high as the rooms beside them
            Q=np.array(Q);k=np.arange(0,len(Q),4)[:,None];f=np.concatenate([k+[0,1,2],k+[0,2,3]]);parts.append(dict(n='cap',r=r0,w=7,m='cap',top=yt,v=len(Q),i=int(f.size)));blob+=mesh(Q,np.tile([0,1.,0],(len(Q),1)),f)
        for i in VLT:   # and of those under slanting ceilings, following the slant
            R=RMS[i];Q=[]
            if i in RND:sd=[(SIDE(i,w,0.).Q[:,1:3],SIDE(i,w,max(WT[i])).Q[:,1:3]) for w in range(4)]
            else:
                e=WT[i];C_=lambda e_:[(R[2]-e_[1],R[4]-e_[0]),(R[3]+e_[3],R[4]-e_[0]),(R[3]+e_[3],R[5]+e_[2]),(R[2]-e_[1],R[5]+e_[2])];a0,b0=C_((0,0,0,0)),C_(e);ln=lambda p,q:np.linspace(p,q,12);sd=[(ln(a0[k_],a0[(k_+1)%4]),ln(b0[k_],b0[(k_+1)%4])) for k_ in range(4)]
            for a_,b_ in sd:
                for j in range(len(a_)-1):
                    y_=[float(vault.top(VLT[i],*a_[j+d_])) for d_ in(0,1)];c_=[(*a_[j],y_[0]),(*a_[j+1],y_[1]),(*b_[j+1],y_[1]),(*b_[j],y_[0])];s_=sum(c_[k_][0]*c_[(k_+1)%4][1]-c_[(k_+1)%4][0]*c_[k_][1] for k_ in range(4))
                    if abs(s_)>1e-7:Q+=[(x,y,z) for x,z,y in(c_[::-1] if s_>0 else c_)]
            Q=np.array(Q);k=np.arange(0,len(Q),4)[:,None];f=np.concatenate([k+[0,1,2],k+[0,2,3]]);parts.append(dict(n='cap',r=i,w=7,m='cap',top=float(Q[:,1].max()),v=len(Q),i=int(f.size)));blob+=mesh(Q,np.tile([0,1.,0],(len(Q),1)),f)
    if GLASS:   # panes that show the sky when the house is seen from outside
        Q=[];N_=[]
        for q_ in [g for g in GLASS if g[0]=='q']:c=np.array(q_[1],float);n_=np.cross(c[1]-c[0],c[2]-c[0]);Q+=list(c);N_+=[(n_/np.linalg.norm(n_)).tolist()]*4
        for w,a,b,s_,t,at in [g for g in GLASS if g[0]!='q']+([(w,p,q,s_,t,at-(.2 if w>1 else -.2)) for w,p,q,s_,t,at in XD if q-p<4]):
            al=w in(0,2);nn=((0,0,-1.),(-1.,0,0),(0,0,1.),(1.,0,0))[w];c=[((x,y,at) if al else (at,y,x)) for x,y in((a,s_),(b,s_),(b,t),(a,t))];c=np.array(c,float)
            if np.cross(c[1]-c[0],c[2]-c[0])@np.array(nn)<0:c=c[::-1]
            Q+=list(c);N_+=[nn]*4
        Q=np.array(Q);k=np.arange(0,len(Q),4)[:,None];f=np.concatenate([k+[0,1,2],k+[0,2,3]]);parts.append(dict(n='pane',r=EXT,w=25,m='pane',v=len(Q),i=int(f.size)));blob+=mesh(Q,np.array(N_,float),f)
    hdr=json.dumps(dict(name=nm,parts=parts,H=H,rooms=[dict(id=R[0],n=R[1],lo=[R[2],Y0[i],R[4]],hi=[R[3],Y0[i]+HH[i],R[5]],c0=c,yaw=R[7],out=sorted(OUT[i]) if i in OUT else None,**({'wt':[round(v,3) for v in WT[i]]} if i not in OUT and max(WT[i])>.141 else {}),**({'vault':[[round(float(c_),5) for c_ in q_] for q_ in VLT[i]]} if i in VLT else {}),**({'sides':[SDW[i,w].Q.round(4).tolist() for w in range(4)],**({'hole':RND[i]['hole']} if 'hole' in RND[i] else {})} if i in RND else {})) for i,(R,c) in enumerate(zip(RMS,C0))],doors=doors,over=OVR,sky=Hs['sky'],bare=Hs.get('bare',[]),win=[[r,w,a,b,s_,t,[q for q in OUT if w<4 and any(o[0]==r and o[1]==w and o[2]==a for k in OUT[q] if k<4 for o in outwin(q,k))]] for r,w,a,b,s_,t,n in Hs['win']],leaf=LV,lw=LW,grid=[gx,gy,gz],atlas=[512*AC,320*((NR+AC-1)//AC)],stairs=STR,ext=VIC,**({k:Hs[k] for k in('lift','cross','ground','gy','lot','path','foot','drive') if k in Hs} if VIC else {}),sun=SUN.tolist(),sunc=SC.tolist(),u0=U0),default=float).encode();hdr+=b' '*(-len(hdr)%4)
    raw=struct.pack('<I',len(hdr))+hdr+blob+(tail if RT else b''.join(lm)+hf(G.transpose(4,3,2,0,1,5))+hf(atlas));open(f'site/{nm}.bin','wb').write(zlib.compress(raw,9));print(len(raw)>>10,'K',len(zlib.compress(raw,9))>>10,'K packed');__import__('carve').house(nm)
    if RT:sys.exit()
    from PIL import Image
    t=lambda a:Image.fromarray((np.clip(a*.55/(1+a*.55*.6),0,1)**(1/2.2)*255).astype('u1'));v=[t(a[:256]).resize((768,384)) for a in AT];O=Image.new('RGB',(1536,384*((NR+1)//2)))
    for i,a in enumerate(v):O.paste(a,(i%2*768,i//2*384))
    O.save(f'/tmp/claude-0/s/865137171667/scratchpad/pano_{nm}.png')
