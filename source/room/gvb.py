import importlib,sys,subprocess,os
S=os.environ['S']
for h in sys.argv[1:]:
    P=importlib.import_module(h).PLAN;R=P['rooms'];q=P['stairs'][-1];b=R[q['a']];u=R[q['b']];uy=u[8] if len(u)>8 else 0
    cx,cz=(q['x0']+q['x1'])/2,(q['z0']+q['z1'])/2;f=b[8]
    # farthest corner of the basement from the stair
    c=[(x,z) for x in(b[2]+.3,b[3]-.3) for z in(b[4]+.3,b[5]-.3)];c.sort(key=lambda p:-(p[0]-cx)**2-(p[1]-cz)**2)
    d=[(x,z) for x in(u[2]+.25,u[3]-.25) for z in(u[4]+.25,u[5]-.25)];d.sort(key=lambda p:-(p[0]-cx)**2-(p[1]-cz)**2)
    m=R[q['a']+1];mc=((m[2]+m[3])/2,(m[4]+m[5])/2)
    v=[f"{c[0][0]},{f+1.6},{c[0][1]},{cx},{f+1},{cz}",f"{c[1][0]},{f+1.6},{c[1][1]},{cx},{f+1},{cz}",f"{d[0][0]},{uy+1.7},{d[0][1]},{cx},{uy+.3},{cz}",f"{d[1][0]},{uy+1.7},{d[1][1]},{cx},{uy+.2},{cz}"]
    print(h,subprocess.run(['python3','geoview.py',h,*v],capture_output=True,text=True).stderr[-200:])
