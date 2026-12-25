"""Takes resting heights for the new rooms from a saved copy of the running house -> site/start_beach.json. python3 settle.py saved.json"""
import json,sys
a=json.load(open('site/start_beach.json'));b={x[0]:x for x in json.load(open(sys.argv[1]))['i']};n=0
for x in a['i']:
    if x[0] in a['nr']:
        m=[y for y in b.values() if y[1]==x[1] and abs(y[3][0]-x[3][0])+abs(y[3][2]-x[3][2])<.06]
        if not m:m=[b[i] for i in(x[0]-3,) if i in b and b[i][1]==x[1]]
        if m:
            y=m[0];x[3]=y[3];x[7]=y[7];n+=1;x[6]=0
            if y[6] in b:q=b[y[6]];x[6]=next((z[0] for z in a['i'] if z[1]==q[1] and abs(z[3][0]-q[3][0])+abs(z[3][2]-q[3][2])<.06),0)
A={x[0]:x for x in a['i']}
for i,t,h in(('towel','oside',.461),('v2','odine',.741),('plates','odine',.741),('bowl','odine',.741)):   # these rest on slatted tops
    for x in a['i']:
        if x[0] in a['nr'] and x[1]==i and x[3][1]<.02:
            o=min((y for y in a['i'] if y[0] in a['nr'] and y[1]==t),key=lambda y:abs(y[3][0]-x[3][0])+abs(y[3][2]-x[3][2]));x[3][1]=h;x[6]=o[0]
json.dump(a,open('site/start_beach.json','w'));print(n,'settled',len(a['nr']))
