"""Reads downloaded glTF models into plain arrays: one part per material."""
import numpy as np,trimesh,os
from PIL import Image
def load(n):
    s=trimesh.load(f'dl/{n}/{n}.gltf',process=False,force='scene'); out=[]
    for node in s.graph.nodes_geometry:
        M,gn=s.graph[node]; g=s.geometry[gn]
        if not hasattr(g,'faces') or len(g.faces)==0: continue
        P=trimesh.transform_points(g.vertices,M); N=np.asarray(g.vertex_normals)@np.linalg.inv(M[:3,:3]); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
        F=np.asarray(g.faces)
        if np.linalg.det(M[:3,:3])<0: F=F[:,::-1]
        uv=getattr(g.visual,'uv',None); uv=np.zeros((len(P),2)) if uv is None else np.asarray(uv)
        out.append(dict(P=P,N=N,U=np.column_stack([uv[:,0],1-uv[:,1]]),F=F,mat=g.visual.material,name=gn))
    return out
def join(ps):
    o=0;F=[]
    for p in ps: F.append(p['F']+o);o+=len(p['P'])
    return np.concatenate([p['P'] for p in ps]),np.concatenate([p['N'] for p in ps]),np.concatenate([p['U'] for p in ps]),np.concatenate(F),np.concatenate([np.full(len(p['F']),i) for i,p in enumerate(ps)])
class SiMat:
    normalTexture=metallicRoughnessTexture=occlusionTexture=baseColorTexture=baseColorFactor=roughnessFactor=metallicFactor=None
def load_si(n):   # a museum scan: a .glb with Draco-packed meshes
    import json,struct,io,DracoPy
    b=open(f'dl/{n}/{n}.glb','rb').read();l=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+l]);D=b[20+l+8:]
    def bv(i):v=J['bufferViews'][i];o=v.get('byteOffset',0);return D[o:o+v['byteLength']]
    def acc(i):
        a=J['accessors'][i];t={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']];k=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4)[a['type']];v=J['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride') or np.dtype(t).itemsize*k
        r=np.frombuffer(D,np.uint8,count=st*(a['count']-1)+np.dtype(t).itemsize*k,offset=o);r=np.lib.stride_tricks.as_strided(r,(a['count'],np.dtype(t).itemsize*k),(st,1)).copy().view(t).reshape(-1,k);return r.astype(float)/np.iinfo(t).max if a.get('normalized') else r
    def tex(t):return None if t is None else Image.open(io.BytesIO(bv(J['images'][J['textures'][t['index']]['source']]['bufferView'])))
    mats=[]
    for i,m in enumerate(J.get('materials',[{}])):
        p=m.get('pbrMetallicRoughness',{});q=SiMat();q.name=f'{n}_{i}';q.baseColorTexture=tex(p.get('baseColorTexture'));q.metallicRoughnessTexture=tex(p.get('metallicRoughnessTexture'));q.normalTexture=tex(m.get('normalTexture'));q.occlusionTexture=tex(m.get('occlusionTexture'))
        q.baseColorFactor=[int(255*c) for c in p['baseColorFactor']] if 'baseColorFactor' in p else None;q.roughnessFactor=p.get('roughnessFactor',1.);q.metallicFactor=p.get('metallicFactor',1.);mats.append(q)
    out=[]
    def walk(i,M):
        d=J['nodes'][i];L=np.eye(4)
        if 'matrix' in d:L=np.array(d['matrix'],float).reshape(4,4).T
        else:
            x,y,z,w=d.get('rotation',[0,0,0,1]);R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]);L[:3,:3]=R*np.array(d.get('scale',[1,1,1]));L[:3,3]=d.get('translation',[0,0,0])
        M=M@L
        if 'mesh' in d:
            for p in J['meshes'][d['mesh']]['primitives']:
                e=p.get('extensions',{}).get('KHR_draco_mesh_compression')
                if e:
                    g=DracoPy.decode(bv(e['bufferView']));A={k:g.get_attribute_by_unique_id(v)['data'] for k,v in e['attributes'].items()};F=np.asarray(g.faces).reshape(-1,3)
                else:A={k:acc(v) for k,v in p['attributes'].items()};F=acc(p['indices']).reshape(-1,3)
                P=np.asarray(A['POSITION'],float)@M[:3,:3].T+M[:3,3];F=F.astype(int)
                if 'NORMAL' in A:N=np.asarray(A['NORMAL'],float)@np.linalg.inv(M[:3,:3])
                else:from make import smooth;N=smooth(P,F)
                N=N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9);U=np.asarray(A.get('TEXCOORD_0',np.zeros((len(P),2))),float);out.append(dict(P=P,N=N,U=U,F=F,mat=mats[p.get('material',0)],name=J['meshes'][d['mesh']].get('name','m')))
        for c in d.get('children',[]):walk(c,M)
    for r in J['scenes'][J.get('scene',0)]['nodes']:walk(r,np.eye(4))
    return out
_load=load
def load(n):return load_si(n) if n.startswith('si_') else _load(n)
