"""contact sheet of finished items as the game loads them: python3 itemview.py out.png <columns> id...  (az= el=)"""
import sys,json,zlib,numpy as np,kitview as V;from PIL import Image,ImageDraw
def mesh(i,d='site/items'):
    b=zlib.decompress(open(f'{d}/{i}.bin','rb').read());n=int.from_bytes(b[:4],'little');H=json.loads(b[4:4+n]);o=4+n;o+=(4-o%4)%4;g={}
    for p in H['parts']:
        k=p['n'];P=np.frombuffer(b,'<u2',k*3,o).reshape(-1,3)/65535*np.array(H['sp'])+np.array(H['lo']);e=np.frombuffer(b,'<u2',k*2,o+k*6).reshape(-1,2)/32767.5-1;y=1-np.abs(e).sum(1);x,z=e[:,0].copy(),e[:,1].copy();m=y<0;x[m],z[m]=((1-np.abs(e[m,1]))*np.where(e[m,0]>=0,1,-1),(1-np.abs(e[m,0]))*np.where(e[m,1]>=0,1,-1))
        N=np.c_[x,y,z];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;C=np.frombuffer(b,'u1',k*4,o+k*14).reshape(-1,4)[:,:3]/255;o+=k*18;o+=(4-(k*18)%4)%4;F=np.frombuffer(b,'<u4',p['i'],o).reshape(-1,3)[:,::-1];o+=(p['i']+sum(l[1] for l in p.get('l',[])))*4;g.setdefault(p['m'],[]).append((P,F,None,C,N))
    return type('M',(),dict(p=g))()
if __name__=='__main__':
    A=[a for a in sys.argv[1:] if a[:3] not in('az=','el=')];c=int(A[1]);T=[]
    for i in A[2:]:im=Image.fromarray(V.shot(mesh(i)));ImageDraw.Draw(im).text((5,3),i,fill=(0,0,0));T.append(im)
    w,h=T[0].size;O=Image.new('RGB',(w*c,h*-(-len(T)//c)))
    for k,im in enumerate(T):O.paste(im,(k%c*w,k//c*h))
    O.save(A[0])
