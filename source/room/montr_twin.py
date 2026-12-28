"""The Montreal pair: the right-hand house as it is furnished in montr_half.json, and the left-hand one, its mirror, where others live: a musician downstairs, a painter upstairs -> site/start_montr.json"""
import json,math,montr
R='/home/user/realroom/';J=json.load(open(R+'montr_half.json'));RM=montr.PLAN['rooms'];N=montr.N1;ZW=montr.ZW;U=montr.U
_c=json.load(open(R+'site/catalog.json'));C={i['id']:i for i in(_c if isinstance(_c,list) else _c.values())}
def room(p):
    for r in RM[:N]:
        if r[2]-.15<=p[0]<=r[3]+.15 and r[4]-.15<=p[2]<=r[5]+.15 and r[8]-.05<=p[1]<r[8]+3.2:return r[0]
PL,TE,OC,SA,BL,WI,BR='#6d4358','#3b6468','#b88a3e','#7f9277','#46586e','#7b3b3b','#8a5f42'
# more room to walk in the first house's lower kitchen and bedroom (and so in the twin's): thing, where it stood, where it stands now, turned to
U3=3.25;MV=[(0,'bs_sof',1.00,2.72,1.05,5.55,180),(0,'bs_chr',1.05,5.45,2.62,2.80,-50),(0,'bs_isl',-1.35,-4.50,-1.46,-4.92,90),(0,'dchair',-.82,-4.85,-.86,-5.20,-90),(0,'dchair',-.82,-4.15,-.86,-4.62,-90),(0,'bs_ice',-.22,-3.55,-.34,-3.24,180),(0,'ct_enam',-1.50,-4.60,-1.46,-4.92,None),
 (0,'bs_bed',2.18,-4.95,2.18,-5.10,None),(0,'bs_nst',3.04,-3.80,3.04,-3.96,None),(0,'bs_nst',3.04,-6.10,3.04,-6.25,None),
 (U3,'bistro',-1.35,-4.62,-1.60,-4.75,None),(U3,'foch',-1.97,-4.62,-1.60,-4.13,180),(U3,'foch',-.73,-4.62,-1.60,-5.37,0),(U3,'ct_enam',-1.60,-4.60,-1.60,-4.75,None),(U3,'bs_bd2',2.18,-4.60,2.18,-4.80,None),(U3,'bs_nst',3.04,-3.62,3.04,-3.82,None),(U3,'radc',3.16,-5.54,3.16,-5.76,None)]
mv=[]
for f,id,x,z,x1,z1,yw in MV:
    r=next(r for r in J['i'] if r[1]==id and -.5<r[3][1]-f<3 and abs(r[3][0]-x)<.03 and abs(r[3][2]-z)<.03);old=list(r[3]);dy=0 if yw is None else math.radians(yw)-r[4]
    for q in J['i']:
        if q[6]==r[0]:
            o=list(q[3]);dx,dz=o[0]-old[0],o[2]-old[2];q[3]=[x1+dx*math.cos(dy)+dz*math.sin(dy),o[1],z1-dx*math.sin(dy)+dz*math.cos(dy)];q[4]+=dy;q[5]=[0,math.sin(q[4]/2),0,math.cos(q[4]/2)];mv.append([q[0],q[1],o,list(q)])
    r[3]=[x1,old[1],z1];r[4]+=dy;r[5]=[0,math.sin(r[4]/2),0,math.cos(r[4]/2)];mv.append([r[0],id,old,list(r)])
J['fx']=J['fx']+[[{'m':[g],'r':[],'a':[]} for g in mv]]
# what is different next door: (room, thing[, number]) -> another thing, its color, a small shift (in the first house's own directions); None = left out
SW={('parlor','bs_sof'):(None,PL),('parlor','bs_arm'):(None,TE),('parlor','bs_chr'):None,('parlor','rugbs'):('rugtu',None),('parlor','bs_clm'):('bs_dom',None),('parlor','bs_tea'):('bs_ste',None),('parlor','bs_ovm'):('a_gpiano',None),
 ('dining','bs_buf'):None,('dining','bs_tea'):None,('dining','bs_mdc'):None,('dining','bs_brg'):('a_teapot',None),('dining','gr_app'):('bs_vas',None),('dining','rugwr'):('rugbs',None),
 ('main','bs_bed'):(None,WI),('main','rugro'):('rugwr',None),('kitchen','bread'):('bs_ket',None),('kitchen','tu_pie'):('bs_chs',None),
 ('base','sofa'):None,('base','rugb'):None,('base','cofw'):None,('base','books'):None,('base','tvst'):None,('base','tv'):None,('base','booklow'):None,('base','piano'):None,('base','pstool'):None,('base','bear'):None,('base','desk'):None,('base','dchair'):None,
 ('hallu','hcons'):('bs_crd',None) if 0 else (None,None),('lib','bs_lib'):(None,WI),('lib','wingc'):(None,TE),('lib','bs_din'):(None,None),('lib','rugtu'):('rugbs',None),('lib','books2'):('st_wat',None),
 ('kitchu','crang'):(None,'#bcd3c6'),('kitchu','ps_frg'):(None,'#bcd3c6'),('kitchu','pdais'):('bs_vas',None),('kitchu','toast'):('bread',None),('mainu','bs_bd2'):(None,BL),('mainu','bs_rok'):None,('mainu','rugwr'):('rugro',None),('mainu','bs_drs'):(None,None),
 ('mech','ironb'):None,('stor','cardb'):('st_cly',None) if 0 else (None,None)}
u=max([r[0] for r in J['i']]+[r[0] for v in J['fx'] for g in v for r in g['a']]);new=[];mp={0:0};Q=lambda y:[0,math.sin(y/2),0,math.cos(y/2)];drop=set()
for r in sorted(J['i'],key=lambda r:bool(r[6])):
    k=room(r[3]);s=SW.get((k,r[1]),(0,0))
    if s is None or r[6] in drop:drop.add(r[0]);continue
    u+=1;mp[r[0]]=u;q=r[5];t=list(r);t[0]=u;t[3]=[ZW-r[3][0],r[3][1],r[3][2]];t[4]=-r[4];t[5]=[q[0],-q[1],-q[2],q[3]];t[6]=mp.get(r[6],0);t[7]={1:3,3:1}.get(r[7],r[7])
    if s!=(0,0):
        if s[0]:t[1]=s[0];t[2]=s[1]
        elif s[1]:t[2]=s[1]
    if r[1] in('drwtwo',):t[2]={'#7a2f33':'#1f3f5c','#26443a':'#8a5a24'}.get(r[2],r[2])
    new.append(t)
def a(id,x,z,y=0.,yaw=0.,t=None,on=0,lit=0):   # x as in the first house: the mirror is made here
    global u;u+=1;w=-math.radians(yaw);new.append([u,id,t,[ZW-x,y,z],w,Q(w),on,-1]+([1] if lit else []));return u
def w(rm,wl,at,y,id,t=None):   # on a wall of the first house, seen in the mirror; y above that room's floor
    global u;r=next(q for q in RM[:N] if q[0]==rm);u+=1;x,z=((at,r[4 if wl==0 else 5]) if wl in(0,2) else (r[2 if wl==1 else 3],at));wl={1:3,3:1}.get(wl,wl);yw=(0,math.pi/2,math.pi,-math.pi/2)[wl];new.append([u,id,t,[ZW-x,r[8]+y,z],yw,Q(yw),0,wl])
# downstairs: a piano by the window wall, a cello, stands and a chair; music where the first house keeps its sideboard
g=a('bs_mus',-.92,4.50,yaw=90);a('or_cel',2.95,2.66,yaw=-60);a('or_chr',2.36,3.0,yaw=-50);a('or_std',1.18,4.72 if 0 else 5.0+.0,yaw=30) if 0 else None
a('ps_buf',2.98,.55,yaw=-90);w('main',3,-4.95 if 0 else -3.0,1.7,'bs_sam') if 0 else None
w('hall',1,3.6,1.65,'a_montma');w('hall',3,-.75 if 0 else 1.9,1.7,'a_bridge') if 0 else None;w('main',0,-.0+1.2 if 0 else .45,1.7,'a_oleand') if 0 else None;w('main',1,-6.1 if 0 else -5.6,1.65,'a_applbl')
# the basement: a rehearsal room
B=montr.PLAN['rooms'][17][8]
a('el_kit',2.2,4.75,B,yaw=200);a('el_stk',2.95,2.4,B,yaw=-90);a('el_amp',2.98,1.35,B,yaw=-90);a('el_gtr',2.55,.35,B,yaw=-60);a('el_bas',2.0,.0-.2,B,yaw=-20);a('piano',.0,5.62,B,yaw=180);a('pstool',.0,5.0,B);a('el_mic',.9,3.5,B,yaw=180);a('rugtu',1.0,2.4,B,yaw=0);a('sofa',.35,-.38,B,t=TE)
[w('base',3,z,1.55,'el_foa') for z in(3.4,4.05)]
# upstairs: the painter's easel by the front window, canvases and jars; a day bed in place of the rocker
a('st_ozl',.25 if 0 else 1.55,5.35 if 0 else 5.3,U,yaw=160);a('st_cnv',.35,5.55,U,yaw=180) if 0 else None
a('ct_chr',.75,-5.95 if 0 else -5.85,U,yaw=60);w('mainu',1,-5.0 if 0 else -5.6,1.65,'a_seasid');w('hallu',1,4.75,1.6,'a_ferry');w('kitchu',2,-1.6 if 0 else -1.2,1.65,'a_strawb');w('kitchen',2,-.66,1.86,'a_peach')
S=dict(J['s']);PT=dict(hall='#d5cbb4',parlor='#7c4a45',dining='#4d6472',kitchen='#dfe4d6',main='#c9b88f',hallu='#cfd6d2',lib='#b9a27a',kitchu='#a9c3b6',mainu='#a9b3c4',base='#5b5f6b')
for k,v in list(J['s'].items()):
    r,_,n=k.rpartition('.')
    if r!='ext' and r in{q[0] for q in RM[:N]}:S[f'{r}2.{n}']=['paint',PT[r]] if r in PT and n in '0123' else v
S['bath2.5']=['penny','#ffffff'];S['bathu2.5']=['penny','#ffffff'];S['kitchen2.5']=['check','#c9d6cf']
bad=[r[1] for r in new if r[1] not in C];print('new',len(new),'unknown',bad,'pictures twice',{r[1] for r in new+J['i'] if r[1].startswith('a_') and sum(q[1]==r[1] for q in new+J['i'])>1})
J['i']+=new;J['s']=S;J['fx']=J['fx']+[[{'m':[],'r':[],'a':new}]];json.dump(J,open(R+'site/start_montr.json','w'),separators=(',',':'),ensure_ascii=False)
