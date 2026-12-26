"""Hangs doors in the houses whose furnishing script has none: python3 doorset.py [house ...]. Outside doors, bedrooms, bathrooms, closets and work rooms get one; wide openings between living rooms stay open."""
import json,math,sys,importlib
W_='#f1efe9'   # house: (front door, its color, back door, its color, inner door, its color)
ST=dict(deco=('drgla','#2f6f6b','drgla','#2f6f6b','drfla',W_),greek=('drpan','#23392f','drpan','#23392f','drpan',W_),glas=('drpan','#5b4a66','drgla','#33323a','drpan',W_),pomo=('drfla','#c9483c','drgla',W_,'drfla',W_),shot=('drpan','#7a3440','drgla','#4f7466','drpan',W_),prair=('drgla','#6b4326','drgla','#6b4326','drpan','#7a5230'))
CL=('powder','mech','laundry','closet','bath','mbath','dress','cloak','pantry','main','two','three','bed','study','library','den','deck');YAW=(0,90,180,-90)
for h in sys.argv[1:] or ST:
    P=importlib.import_module(h).PLAN;E=importlib.import_module(h).EXT;f=f'site/start_{h}.json';J=json.load(open(f));L=[r for r in J['i'] if not str(r[1]).startswith(('drpan','drfla','drgla'))];n=max(r[0] for r in L);s=ST[h];R=P['rooms'];k=0
    for d in P['doors']:
        A,B,lo,hi,_=d[:5];out=A>=E or B>=E
        if not out and (hi-lo>1.05 or not any(R[i][0].startswith(CL) for i in(A,B)) or {R[A][0],R[B][0]} in(({'mech','laundry'},) if h=='greek' else ({'bed','living'},))):continue
        x0,x1,z0,z1=R[A][2:6];X0,X1,Z0,Z1=R[B][2:6];w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];c=(lo+hi)/2;x,z=(c,at) if w in(0,2) else (at,c)
        q=(s[0],s[1]) if out and (w==2) else (s[2],s[3]) if out else (s[4],s[5]);W=hi-lo;a=math.radians(YAW[w]);n+=1;k+=1;L.append([n,q[0]+('' if W<1.3 else 'w' if W<2.5 else 'q'),q[1],[x,R[A][8],z],a,[0,math.sin(a/2),0,math.cos(a/2)],0,w])
    J['i']=L;json.dump(J,open(f,'w'),separators=(',',':'));print(h,k,'doors')
