"""python3 view.py town.bin out.png W H "x,y,z,tx,ty,tz,fov;..."  [units|all|none]   a quick picture of the town file"""
import sys,json,zlib,struct,re,numpy as np,cv2;from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh
f,out,W,H,V=sys.argv[1:6];W,H=int(W),int(H);built=sys.argv[6] if len(sys.argv)>6 else 'all'
b=zlib.decompress(open(f,'rb').read());n=struct.unpack('<I',b[:4])[0];h=json.loads(b[4:4+n]);o0=4+n;raw=lambda o,c,t:np.frombuffer(b,t,c,o0+o)
src=open('/home/user/realroom/godot/street.gd').read();COL={k:eval(v) for k,v in re.findall(r'"(\w+)": (\[[0-9., ]+\])',src.split('const COL')[1].split('\n')[0])}
COL.update(road=[.10,.10,.105],curb=[.5,.5,.48],walk=[.45,.44,.42],drive=[.42,.41,.40],lawn=[.10,.20,.04],alpine=[.12,.19,.05],sand=[.55,.45,.30],gravel=[.36,.31,.24],bed=[.10,.07,.05],river=[.05,.16,.18]);LF=dict(leafA=[.10,.20,.04],leafB=[.08,.17,.04],leafN=[.05,.12,.05],leafP=[.45,.22,.28],leafG=[.14,.24,.08],leafY=[.3,.28,.06])
MID_=['lawn','alpine','road','curb','walk','drive','gravel','sand','bed'];units={u['id'] for u in h['units']};B_=units if built=='all' else set() if built=='none' else set(built.split(','))
gw,gh,go=h['glight'];GLI=raw(go,gw*gh*3,'u1').reshape(gh,gw,3)/255.;G=h['ground'];T=[];C=[];Nn=[];Lt=[]
def add(g,M=None):
    P=raw(g['P'],g['n']*3,'<u2').reshape(-1,3)/65535*np.array(g['sp'])+g['lo'];N=raw(g['N'],g['n']*3,'i1').reshape(-1,3)/127;I=raw(g['I'],g['i'],'<u4').reshape(-1,3)
    if M:x,y,z,a,s=M;c,q=np.cos(a),np.sin(a);R=np.array([[c,0,q],[0,1,0],[-q,0,c]]);P=P*s@R.T+[x,y,z];N=N@R.T
    t=P[I];T.append(t);k=LF.get(g['m'],[.1,.18,.05]) if g['t']=='leaf' else COL.get(g['m'] or g['k'],[.55,.53,.5]);C.append(np.array([COL[q] for q in MID_])[np.clip(np.round(raw(g['C'],g['n']*4,'u1').reshape(-1,4)[I[:,0],0]/16).astype(int),0,8)] if g['m']=='town' else np.tile(k,(len(I),1)));Nn.append(N[I].mean(1))
    if 'C' in g and g['m']!='town':Lt.append(raw(g['C'],g['n']*4,'u1').reshape(-1,4)[I][:,:,:3].mean(1)/255.)
    elif g['t']=='ground':m=t.mean(1);i=np.clip(((m[:,0]-G[0])/(G[2]-G[0])*gw).astype(int),0,gw-1);j=np.clip(((m[:,2]-G[1])/(G[3]-G[1])*gh).astype(int),0,gh-1);Lt.append(np.full((len(I),3),-1.))
    else:Lt.append(np.tile([.6,.8,.5],(len(I),1)))
PG={}
for g in h['groups']:
    k=g['h']
    if k[:2] in('p_','q1','q2'):
        if k[:2]=='p_':PG.setdefault(k[2:],[]).append(g)
        continue
    if k[:1]=='s' and k[1:] in units and k[1:] not in B_ or k[:1]=='m' and k[1:] in B_:continue
    add(g)
for k,L in h['place'].items():
    for x,y,z,a,s,w in L:
        if w:
            if '|' in w:
                p,q,o=w.split('|')
                if not(o in B_ and ((p in B_)!=(q in B_))):continue
            elif w in units and w not in B_:continue
        for g in PG[k]:add(g,(x,y,z,a,s))
sea=np.array([[[-600,-.35,-900],[-600,-.35,900],[-36,-.35,900]],[[-600,-.35,-900],[-36,-.35,900],[-36,-.35,-900]]],float);T.append(sea);C.append(np.tile([.05,.22,.28],(2,1)));Nn.append(np.tile([0,1.,0],(2,1)));Lt.append(np.ones((2,3)))
T,C,Nn,Lt=map(np.concatenate,(T,C,Nn,Lt));print('tris',len(T));S=rs.EmbreeScene();TriangleMesh(S,T.astype('f4'));SUN=np.array(h['sun']);ims=[]
for v in V.split(';'):
    x,y,z,tx,ty,tz,fov=map(float,v.split(','));e=np.array([x,y,z]);d=np.array([tx,ty,tz])-e;d/=np.linalg.norm(d);r=np.cross(d,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,d);k=np.tan(np.radians(fov)/2);X,Y=np.meshgrid((np.arange(W)+.5)/W*2-1,1-(np.arange(H)+.5)/H*2);D=d+r*(X.ravel()*k*W/H)[:,None]+u*(Y.ravel()*k)[:,None];D/=np.linalg.norm(D,axis=1,keepdims=True);O=np.tile(e,(len(D),1))
    q=S.run(O.astype('f4'),D.astype('f4'),query='INTERSECT');t=S.run(O.astype('f4'),D.astype('f4'),query='DISTANCE');hit=q>=0;im=np.tile([.55,.70,.90],(len(D),1));i=q[hit];p=(O+D*t[:,None])[hit];l=Lt[i].copy();g=l[:,0]<0
    a=np.clip(((p[:,0]-G[0])/(G[2]-G[0])*gw).astype(int),0,gw-1);b_=np.clip(((p[:,2]-G[1])/(G[3]-G[1])*gh).astype(int),0,gh-1);l[g]=GLI[b_,a][g];l=l**2;c=C[i]*(np.array([1,.9,.76])*2.25*l[:,:1]+np.array([.62,.78,1.])*.95*l[:,1:2]+np.array([.4,.39,.31])*.85*l[:,2:3]);fg=1-np.exp(-t[hit]/900);im[hit]=c*(1-fg[:,None])+np.array([.55,.7,.9])*fg[:,None];ims.append((np.clip(im,0,1)**.4545*255).reshape(H,W,3)[...,::-1])
m=len(ims);c=2 if m>1 else 1;rows=[np.hstack(ims[i:i+c]+[np.zeros_like(ims[0])]*(c-len(ims[i:i+c]))) for i in range(0,m,c)];cv2.imwrite(out,np.vstack(rows))
