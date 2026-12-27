from e1h import sub
sub('godot/yard.gd',[
('var fresh = false\n','var fresh = false; var cc = {}\n'),
('			c = M._solid({"k": "f", "id": e.id + "_o" if gate else e.id, "n": _At.new(Vector3(0, o.y, 0), e.n.basis), "tip": Basis(Vector3.UP, e.yaw).inverse() * e.n.basis}, y0)\n','''			var tp = Basis(Vector3.UP, e.yaw).inverse() * e.n.basis; var ck = str([e.id, snappedf(o.y - y0, 0.04), tp.is_equal_approx(Basis.IDENTITY), Vector3i(tp.y * 30.0), Vector3i(tp.x * 30.0)])
			if not cc.has(ck): cc[ck] = M._solid({"k": "f", "id": e.id + "_o" if gate else e.id, "n": _At.new(Vector3(0, o.y, 0), e.n.basis), "tip": tp}, y0)
			c = cc[ck]
'''),
])
sub('web/index.html',[
# styles: the yard has the menu and the tools
('.street #undo,.street #redo,.street #paint,.street #light,.street #room,.street #sheet,.street #lp2,.street #pt{display:none!important}','.street:not(.yard) #undo,.street:not(.yard) #redo,.street #paint,.street #light,.street #room,.street:not(.yard) #sheet,.street #lp2,.street #pt,.yard #lab,.yard #pile,.yard #mvr,.yard #spl,.yard #opn,.yard #dall{display:none!important}'),
('<button class="pill" id="room">More</button></div>','<button class="pill" id="room">More</button><button class="pill" id="yx" hidden>Done</button></div>'),
('<button class="go" id="scg">Go inside</button></div>','<button class="go" id="scg">Go inside</button><button class="alt" id="scy">Decorate outside</button></div>'),
('#sc .go{grid-column:1/3}','#sc .go,#sc .alt{grid-column:1/3;margin:0}'),
('Every doorway</button>','Every doorway</button><button id="fyd" hidden><svg class="i" viewBox="0 0 24 24"><path d="M5 21V8l2-3 2 3v13M15 21V8l2-3 2 3v13M2 12h20M2 17h20"/></svg>Fence the yard</button>'),
# groups
("const GR=['All','Outdoors','Cars',","const YG=['Garden','Water','Fences','Outdoor lights','Driveway','Roof','Outdoor sports','Play','Tools'],GR0=['All','Outdoors',...YG,'Cars',"),
("Stuff:'Everyday stuff'};","Stuff:'Everyday stuff',Water:'Pools, ponds and fountains',Garden:'Trees, garden and sheds',Fences:'Fences and gates',Driveway:'Driveway, bins and bikes',Roof:'On the roof','Outdoor sports':'Sports',Play:'Play equipment',Tools:'Garden tools',Outdoors:'Everything outdoors'};let YD='',GR=GR0.filter(g=>g!=='Roof');"),
("const inG=x=>group==='Outdoors'?(x.r||[]).includes('Outdoors'):x.g===group;","const inG=x=>group==='Outdoors'?(x.r||[]).includes('Outdoors'):x.g===group,here1=x=>YD?x.k!=='d':!x.yd;"),
("const cat=C2.filter(x=>passes(x,F))","const cat=C2.filter(x=>here1(x)&&passes(x,F))"),
("const n=C2.filter(x=>passes(x,F)&&","const n=C2.filter(x=>here1(x)&&passes(x,F)&&"),
("const roomKey=()=>{const n=","const roomKey=()=>{if(YD)return'Outdoors';const n="),
("const fit=()=>{if(SX)return;","const fit=()=>{if(SX&&!YD)return;"),
("$('opn').hidden=!d.open;","$('opn').hidden=!d.open;$('fyd').hidden=!d.fn;"),
# saving the yard
("const go=async s=>{cur=s;","const go=async s=>{if(SX){cur=s;const d=JSON.parse(s);await texFor({s:{},i:d.i});send('yload',d);ysave(d.i);return btns()}cur=s;"),
(" near(d){scard(d.h,d.d)}",""" ystate(d){if(d.h!==YD)return;const s=JSON.stringify({i:d.i});if(s===cur)return;if(cur){hist.push(cur);if(hist.length>60)hist.shift()}fut=[];cur=s;ysave(d.i);btns()},nospot(d){hint({r:'Turn the view so you can see the roof, then drag it there.',u:'Turn the view so you can see the roof, then drag it there.',s:'There isn’t room for that here. Move to a bigger patch of lawn, then try again.',w:'Turn the view so you can see a wall of the house, then drag it there.'}[d.y],6000)},fenced(d){Sound.play('drop');hint(d.n?'Fenced. Tap a panel to change its color, or Undo to take it all back.':'There is already a fence all the way round.')},
 near(d){if(!YD)scard(d.h,d.d)}"""),
("picked(d){scard(d.h)}","picked(d){if(!YD)scard(d.h)}"),
("PARK=d.park||[];parked(d.h);for(const q of d.h)SD[q.id]=q.doors||[];","PARK=d.park||[];for(const q of d.h){SD[q.id]=q.doors||[];OUT[q.id]=q.out||[];GYD[q.id]=q.y}parked(d.h);"),
("$('scg').hidden=s;","$('scg').hidden=$('scy').hidden=s;"),
])
s=open('web/index.html').read()
i=s.index("let PARK=[];const SR={};async function parked");j=s.index("async function street()")
s=s[:i]+'''let PARK=[],YDEF={};const SR={},OUT={},GYD={};
/* what stands outside: the yard is kept by itself; a porch or deck belongs to the rooms, so it is the same inside and out */
const onDeck=(h,p)=>(OUT[h]||[]).some(o=>p[0]>o[0]-.12&&p[0]<o[1]+.12&&p[2]>o[2]-.12&&p[2]<o[3]+.12&&p[1]>o[4]-.3&&p[1]<o[4]+4),isYd=x=>{const c=by[x[1]];return!!(c&&(c.yd||c.g==='Fences'))},deckRow=(h,r)=>!isYd(r)&&onDeck(h,r[3]);
const yrows=h=>{const D=(SR[h].i).filter(r=>{const c=by[r[1]]||by[zb[r[1]]];return c&&c.k!=='d'&&deckRow(h,r)}),Y=(store.get('house.'+h+'.yard',null)||YDEF[h]||{i:[]}).i,m=Math.max(0,...D.map(r=>r[0]));return[...D,...Y.map(r=>{r=[...r];r[0]+=m;if(r[6])r[6]+=m;return r})]};
function ysave(L){const h=YD,ds=new Map(L.map(r=>[r[0],r])),top=r=>{for(let n=0;r[6]&&ds.has(r[6])&&n<9;n++)r=ds.get(r[6]);return r},D=L.filter(r=>deckRow(h,top(r))),Y=L.filter(r=>!deckRow(h,top(r)));store.set('house.'+h+'.yard',{i:Y});const old=SR[h].i,keep=old.filter(r=>{const c=by[r[1]]||by[zb[r[1]]];return!c||c.k==='d'||!deckRow(h,r)}),sig=q=>JSON.stringify(q.map(r=>r.slice(1,6)));if(sig(old.filter(r=>!keep.includes(r)))===sig(D))return;const off=Math.max(0,...old.map(r=>r[0])),kd=new Set(keep.map(r=>r[0])),K=keep.map(r=>r[6]&&!kd.has(r[6])?[...r.slice(0,6),0,...r.slice(7)]:r);SR[h]={...SR[h],i:[...K,...D.map(r=>{r=[...r];r[0]+=off;r[6]=r[6]&&ds.has(r[6])?r[6]+off:0;if(!r[11])r.length=r[10]?11:10;return r})]};store.set(HS[h].key,SR[h])}
async function parked(hs){const Y={};for(const h of hs)if(SR[h.id])Y[h.id]=yrows(h.id);await Promise.all([...new Set(PARK.map(q=>q[0]))].map(id=>asset(id).catch(e=>console.error(id,e))));await texFor({s:{},i:Object.values(Y).flat()});send('st',{things:PARK,yards:Y})}
function yard(h){YD=h;const on=!!h;document.body.classList.toggle('yard',on);$('yx').hidden=!on;$('walk').hidden=on;hist=[];fut=[];cur=null;GR=GR0.filter(g=>on||g!=='Roof');group=on?'Outdoors':'All';scard('');send('st',{edit:h});send('sel',{});$('tools').hidden=true;$('where').querySelector('span').textContent=on?'Outside':'The street';if(on){cur=JSON.stringify({i:yrows(h)});list();btns();send('st',{yget:1});if(!store.get('house.yardseen')){hint('Drag anything onto the lawn, the driveway, a wall or the roof. Drag the ground to turn, pinch to come closer.',9000);store.set('house.yardseen',1)}}else{document.documentElement.style.setProperty('--h','0px');send('sheet',{f:0});send('st',{pick:h||''})}fit()}
$('scy').onclick=()=>yard(sh);$('yx').onclick=()=>{const h=YD;yard('');send('st',{pick:h})};$('fyd').onclick=()=>{Sound.play('whoosh');send('fence',{id:selId})};
'''+s[j:]
s=s.replace("SR[h]=(o&&o.i)||st0.i;return","SR[h]=o&&o.i?(h==='beach'?mig(o):mig0(o)):{...st0};return")
s=s.replace("$('scx').onclick=","$('scx').onclick=",1)
open('web/index.html','w').write(s)
