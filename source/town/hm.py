import ground as G,numpy as np,cv2
H=G.H;i=np.unravel_index(H.argmax(),H.shape);print('top',H.max(),'at x',i[1]+G.X0,'z',i[0]+G.Z_0,[(q['id'],round(q['len'],1),round(float(np.abs(np.diff(q['y'])/np.diff(q['u'])).max()),2)) for q in G.SECS if q['id'] in('KW','K1','K2','H3')])
im=cv2.applyColorMap((H.clip(0,32)*7.9).astype('u1'),cv2.COLORMAP_TURBO);gy,gx=np.gradient(H);im=(im*np.clip(.75-.9*(gx*.6+gy*.4),.2,1.3)[...,None]).clip(0,255).astype('u1')
for l in G.lots:cv2.polylines(im,[np.array([[x-G.X0,z-G.Z_0] for x,z in G.lrect(l).exterior.coords]).round().astype(int)],True,(255,255,255),1)
for q in G.SECS:cv2.polylines(im,[(q['P']-[G.X0,G.Z_0]).round().astype(int)],False,(40,40,40),4)
cv2.polylines(im,[(G.RL[:,:2]-[G.X0,G.Z_0]).round().astype(int)],False,(255,120,0),4)
cv2.imwrite('h.png',cv2.resize(im,None,fx=1.4,fy=1.4))
