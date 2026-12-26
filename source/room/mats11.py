"""Two 1930s rugs, own designs: overlapping arcs and bars; a round one with moons and steps -> site/mats/pic_*.jpg"""
import json,numpy as np;from PIL import Image,ImageDraw
from math import pi
M=json.load(open('site/mats.json'));R=np.random.RandomState(4)
hexc=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
def picz(k,im,w,h):
    a=np.asarray(im.resize((w,h),Image.LANCZOS)).astype(float)/255;n=R.normal(0,1,(h,w));n=(n+np.roll(n,1,0)+np.roll(n,1,1))/3;l=np.repeat(np.repeat(R.normal(0,1,(h//16+1,w//16+1)),16,0),16,1)[:h,:w];l=(l+np.roll(l,8,0)+np.roll(l,8,1)+np.roll(np.roll(l,8,0),8,1))/4
    a=np.clip(a*(1+.06*n+.02*l)[...,None],0,1);Image.fromarray((a*255).astype('u1')).save(f'site/mats/pic_{k}_d.jpg',quality=87);M['pic_'+k]=dict(t='pic_'+k,rep=0,fab=1,c=[1,1,1],r=.92,m=0,pic=1)
CR,TE,CO,GO,BK,SA=[hexc(c) for c in('#ddd2ba','#2f6360','#b9604a','#c99f56','#262a2c','#94a898')]
q=2;W,H=1152*q,768*q;im=Image.new('RGB',(W,H),CR);D=ImageDraw.Draw(im)
def disc(x,y,r,c):D.ellipse([x-r,y-r,x+r,y+r],fill=c)
def rings(x,y,L):
    for r,c in L:disc(x*W,y*H,r*H,c)
D.rectangle([0,0,W,.10*H],fill=SA)
rings(.20,1.02,[(.66,BK),(.645,SA),(.52,CR),(.50,GO),(.38,CR),(.36,TE),(.20,CR),(.18,CO)])
rings(.86,-.02,[(.80,BK),(.785,TE),(.62,CR),(.60,CO),(.44,CR),(.42,GO),(.27,CR),(.25,BK)])
for i,(x,w,y0,y1,c) in enumerate(((.415,.030,.16,.93,BK),(.460,.018,.26,.93,GO),(.492,.018,.36,.93,CO),(.524,.010,.46,.93,BK))):D.rectangle([x*W,y0*H,(x+w)*W,y1*H],fill=c)
for i,y in enumerate((.70,.755,.81)):D.rectangle([(.60+.05*i)*W,y*H,.93*W,(y+.022)*H],fill=(BK,TE,GO)[i])
b=.035*H
for a,c in((0,BK),(.026*H,CR)):
    for bx in([a,a,W-a,b+a*.3],[a,H-b-a*.3,W-a,H-a],[a,a,b+a*.3,H-a],[W-b-a*.3,a,W-a,H-a]):D.rectangle([bx[0],bx[1],bx[2]-1,bx[3]-1],fill=c) if a==0 else None
picz('rugar',im,1152,768)
N=768*q;im=Image.new('RGB',(N,N),BK);D=ImageDraw.Draw(im);c=N/2
for r,k in((.485,TE),(.40,CR),(.385,SA),(.30,CR)):disc(c,c,r*N,k)
for j in range(8):   # a stepped fan in each eighth
    a=j*pi/4;u=np.array([np.cos(a),np.sin(a)]);v=np.array([-u[1],u[0]])
    for r0,r1,w,k in((.12,.468,.052,GO),(.12,.43,.030,BK),(.12,.365,.012,CR)):
        P=[c+(u*x+v*y)*N for x,y in((r0,-w*.45),(r1,-w),(r1,w),(r0,w*.45))];D.polygon([tuple(p) for p in P],fill=k)
    a+=pi/8;disc(c+np.cos(a)*.345*N,c+np.sin(a)*.345*N,.036*N,CO);disc(c+np.cos(a)*.345*N,c+np.sin(a)*.345*N,.020*N,CR)
for r,k in((.165,BK),(.155,CO),(.10,CR),(.088,TE),(.035,GO)):disc(c,c,r*N,k)
picz('rugdr',im,768,768);json.dump(M,open('site/mats.json','w'),separators=(',',':'))
A=Image.open('site/mats/pic_rugar_d.jpg');B=Image.open('site/mats/pic_rugdr_d.jpg');O=Image.new('RGB',(1920,768));O.paste(A,(0,0));O.paste(B,(1152,0));O.resize((1200,480)).save('/tmp/claude-0/s/865137171667/scratchpad/rugs.png')
