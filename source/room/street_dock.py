# ---------- a boat at the pier: no land comes with it, it lies where its berth is (runs after the first half of street_lot.py)
LAND=Polygon();GR=(-300.,0.,-298.6,1.4);NOG=box(-299.,.1,-298.9,.2);HILL=None;FLT={}
f=loc((Q['front'][0],0,Q['front'][1]));DOOR[LOT]=[float(f[0]),float(f[2])];c=loc((0,0,0));LAB[LOT]=[float(c[0]),Q['lab']+GY[LOT],float(c[2])];LOTI['dock']=1
cx,cz=float(c[0]),float(c[2])
for x,z,bx in Q['ropes']:   # mooring lines in the boat's own frame: from a cleat on the deck to a small iron bollard that stands on the pier just inside its edge, with a little slack
    a=loc((x,.10,z));e=loc((bx,0,Q['front'][1]+.22));e=np.array([float(e[0]),.30,float(e[2])]);cyl('black',[(*(e+[0,y,0]),r) for y,r in((0,.10),(.02,.075),(.17,.06),(.19,.10),(.24,.10),(.26,.05))],10,local=False,h='')
    a=np.array(a,float);e=e+[0,.13,0];t=np.linspace(0,1,9);cyl('cream',[(*(a+(e-a)*s+np.array([0,-.35*4*s*(1-s),0])),.018) for s in t],6,local=False,h='')
LAMPS=[];LAMPH={LOT:Q['lamps']};PARKED=[]
WK={LOT:{k:Q[k] for k in('body','flat','step','low','path')}};BACKS={LOT:Q['back']};FLR=[];ways()
