"""Takes resting heights for the new rooms from a saved copy of the running house -> site/start_beach.json. python3 settle.py saved.json"""
import json,sys
a=json.load(open('site/start_beach.json'));b={x[0]:x for x in json.load(open(sys.argv[1]))['i']};n=0
for x in a['i']:
    if x[0] in a['nr'] and x[0] in b and b[x[0]][1]==x[1]:x[3]=b[x[0]][3];x[6]=b[x[0]][6];x[7]=b[x[0]][7];n+=1
A={x[0]:x for x in a['i']}
for i,t,h in(('towel','oside',.461),('v2','odine',.741),('plates','odine',.741),('bowl','odine',.741)):   # these rest on slatted tops
    for x in a['i']:
        if x[0] in a['nr'] and x[1]==i and x[3][1]<.02:
            o=min((y for y in a['i'] if y[0] in a['nr'] and y[1]==t),key=lambda y:abs(y[3][0]-x[3][0])+abs(y[3][2]-x[3][2]));x[3][1]=h;x[6]=o[0]
json.dump(a,open('site/start_beach.json','w'));print(n,'settled',len(a['nr']))
