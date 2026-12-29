"""Furnishes the public library -> site/start_libr.json"""
from startlib import *
H=House('libr');a,on,w,c=H.a,H.on,H.w,H.c;U=H.M.U;I=H.M.IX;YB=H.M.YB
GN='#2f4a3a';OX='#6d2b2a';NV='#26344a';TN='#b08a52'
H.y=0
_x=lambda n,m,t=None:{(I[p],I[q]):(m,t) for p,q in n}
H.doors(('drwtwo','#4a3426'),('drsix' if 0 else 'drwsix','#6b4a33'),('drwsix','#6b4a33'),extra={(I['vest'],I['porch']):('drgla','#4a3426')})
H.floor(vest='check',hall='herr' if 0 else 'cork' if 0 else 'qoak')
H.save()
