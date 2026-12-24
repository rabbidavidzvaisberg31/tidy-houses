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
