# pictures of every room of the church: python3 chv.py a|b|c|d [port] [extra localStorage json]
import subprocess,sys,json
from PIL import Image
S='/tmp/claude-0/s/865137171667/scratchpad/';k=sys.argv[1];port=sys.argv[2] if len(sys.argv)>2 else '8124';ls={"house.lots":{"L2":"church"},"house.mine":["church"],"house.seen":1};ls.update(json.loads(sys.argv[3]) if len(sys.argv)>3 else {})
V=lambda y,p,d,*t:"G.call('view',{yaw:%s,pitch:%s,dist:%s,t:%s});G.call('snapview',{})"%(y,p,d,json.dumps(t));H=lambda r:"document.getElementById('sheet').style.display='none';G.call('sheet',{f:0});G.call('hop',{r:%d})"%r
A=dict(a=[('_',H(0),2500),(0,V(.15,.1,6,0,2.2,1.5),2500),(1,V(.9,.12,4.2,2.2,1.6,5.4),2000),(2,V(1.5,.2,5.5,-.8,1.7,3.4),2000),('_',H(1),1500),(3,V(1.1,.25,4.6,-1.6,1.4,-3.7),2000)],
 b=[('_',H(2),2500),(0,V(.5,.3,2.4,-2.9,1.2,-8.0),2000),('_',H(4),1500),(1,V(1.0,.2,2.9,1.9,1.2,-7.8),2000),('_',H(3),1500),(2,V(.1,.2,2.3,-.6,1.1,-8.1),2000),('_',H(5),1500),(3,V(3.0,.15,2.0,0,1.4,8.8),2000)],
 c=[('_',H(6),2500),(0,V(.5,.25,3.6,1.0,4.0,-3.9),2000),(1,V(-.9,.25,3.0,1.2,4.0,-3.2),1500),('_',H(7),1500),(2,V(.3,.25,2,-2.8,4.1,-4.9),2000),('_',H(8),1500),(3,V(2.6,.25,2,-2.8,4.1,-2.4),2000)],
 d=[('_',H(10),2500),(0,V(.6,.25,5,6.1,1.2,3.8),2500),('_',H(9),2000),(1,V(0,.1,4,0,1.4,11.2),2500),('_',"G.call('outside',{on:true})",3500),(2,'',500),(3,"G.call('view',{yaw:.7,pitch:.3,dist:30,t:[0,3,0]});G.call('snapview',{})",2000)])[k]
print(subprocess.run(['timeout','115','node','look.js',port,S+f'cv{k}_',json.dumps(ls),'?house=church&hq',*[f'{n}|{c}|{w}' for n,c,w in A]],capture_output=True,text=True,env={**__import__('os').environ,'VP':'1100x700'}).stdout[-600:])
o=Image.new('RGB',(2200,1400))
for i in range(4):o.paste(Image.open(S+f'cv{k}_{i}.png').convert('RGB').resize((1100,700)),(i%2*1100,i//2*700))
o.save(S+f'cv{k}.png')
