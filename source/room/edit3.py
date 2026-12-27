def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(s.count(a),a[:100]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('godot/main.gd',[('_strap(it, BINOC)','_strap(it, Vector3(0, 0, -1))'),('Vector3(-0.83, 0, 0.56)','Vector3(-0.4, 0, 0.92)')])
ed('conv.py',[("            src.append(dict(mat=mt,F=np.concatenate(fs),**{a:np.concatenate([p[a] for p in l]) for a in 'PNUC'}))\n","""            src.append(dict(mat=mt,F=np.concatenate(fs),**{a:np.concatenate([p[a] for p in l]) for a in 'PNUC'}))
        if id=='mirg':   # the glass becomes a real mirror
            p=src[0];F=p['F'];P=p['P'];n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);ar=np.linalg.norm(n,axis=1);n/=ar[:,None]+1e-12;z=P[F][:,:,2].mean(1);fr=n[:,2]>.99;z0=z[fr][np.argmax(ar[fr])];gl=fr&(abs(z-z0)<.0012)&(ar>.0004);print('glass faces',gl.sum(),'area',ar[gl].sum()/2)
            f=F[gl];use,inv=np.unique(f,return_inverse=True);N=np.zeros((len(use),3));N[:,2]=1;src=[dict(p,F=F[~gl]),dict(mat='mirror',F=inv.reshape(-1,3),P=P[use],N=N,U=P[use][:,:2],C=np.ones((len(use),3)))]
""")])
ed('web/index.html',[
("const d={id,parts,levels:h.levels,","const hull=new Float32Array(DIRS.length*3),al=h.parts.map((p,i)=>i);{const best=DIRS.map(()=>-1e9);for(const P of raw)for(let i=0;i<P.length;i+=3){const x=P[i],y=P[i+1],z=P[i+2];for(let k=0;k<DIRS.length;k++){const D=DIRS[k],s=x*D[0]+y*D[1]+z*D[2];if(s>best[k]){best[k]=s;hull[k*3]=x;hull[k*3+1]=y;hull[k*3+2]=z}}}}\n const d={id,hull:put(new Uint8Array(hull.buffer)),parts,levels:h.levels,"),
(",al=h.parts.map((p,i)=>i);",";") if 0 else ("o+=(4-o%4)%4;const parts=[];","o+=(4-o%4)%4;const parts=[],raw=[];"),
("const u8=t=>put(new Uint8Array(t.buffer));","raw.push(P);const u8=t=>put(new Uint8Array(t.buffer));"),
("async function asset(id){","const DIRS=[];for(let i=0;i<74;i++){const y=1-(i+.5)/37,r=Math.sqrt(1-y*y),a=i*2.399963;DIRS.push([r*Math.cos(a),y,r*Math.sin(a)])}for(const v of[[1,0,0],[0,1,0],[0,0,1]])DIRS.push(v,v.map(x=>-x));\nasync function asset(id){"),
('<button class="pill" id="room">Room</button>','<button class="pill" id="light">Light</button><button class="pill" id="room">Room</button>'),
('>Tip over</button>','>Rotate</button><button id="lamp"><svg class="i" viewBox="0 0 24 24"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.500 10.900V15h7v-1.100A6 6 0 0 0 12 3z"/></svg><span></span></button>'),
('<div class="sw" id="tints"></div><div class="r">','<div class="sw" id="tints"></div><div id="dials" hidden><div class="d"><span id="d1">Spin</span><div class="dl" data-ax="spin" role="slider" tabindex="0" aria-labelledby="d1" aria-valuenow="0"></div></div><div class="d"><span id="d2">Tip</span><div class="dl" data-ax="tip" role="slider" tabindex="0" aria-labelledby="d2" aria-valuenow="0"></div></div><div class="d"><span id="d3">Roll</span><div class="dl" data-ax="roll" role="slider" tabindex="0" aria-labelledby="d3" aria-valuenow="0"></div></div><div class="r"><button id="tipq">Tip over</button><button id="strt">Straighten</button><button id="dx">Done</button></div></div><div class="r" id="acts">'),
('.sw{display:flex','''#dials{width:min(400px,calc(100vw - 40px));padding:4px 6px 0}.d{display:grid;grid-template-columns:44px 1fr;align-items:center;font-size:14px;font-weight:600}.dl{height:44px;touch-action:none;cursor:ew-resize;position:relative;background:repeating-linear-gradient(90deg,#8d877e 0 2px,#0000 2px 14px) var(--x,0) 50%/100% 16px no-repeat;background-repeat:repeat-x;-webkit-mask:linear-gradient(90deg,#0000,#000 22%,#000 78%,#0000);mask:linear-gradient(90deg,#0000,#000 22%,#000 78%,#0000)}.dl::after{content:"";position:absolute;left:50%;top:8px;bottom:8px;width:3px;margin-left:-1px;border-radius:2px;background:var(--ink)}
#lp2{position:fixed;left:0;right:0;bottom:0;margin:auto;max-width:560px;background:var(--paper);border-radius:20px 20px 0 0;box-shadow:0 -2px 14px #0002;padding:14px var(--sr) var(--sb) var(--sl);display:grid;gap:8px}#lp2 .row{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}#lp2 .row button{min-height:44px;border-radius:14px;border:1px solid var(--line);background:#fff;font-weight:600}#lp2 .row button[aria-pressed=true]{background:var(--ink);color:#fff}#lp2 label{display:grid;grid-template-columns:96px 1fr;align-items:center;gap:8px;font-weight:600}#lp2 input{width:100%;height:36px;margin:0;accent-color:var(--ink)}#lp2 .e{display:flex;gap:8px}#lp2 .e button{flex:1;min-height:46px}
.sw{display:flex'''),
('<div class="panel" id="pr" hidden>','''<div id="lp2" role="dialog" aria-label="Light" hidden><div class="row" id="tod"><button data-t="0">Morning</button><button data-t="0.3">Day</button><button data-t="0.62">Sunset</button><button data-t="1">Night</button></div><label>Time of day<input type="range" id="l_t" min="0" max="1" step="0.01"></label><label>Brightness<input type="range" id="l_b" min="-1" max="1" step="0.02"></label><label>Warmth<input type="range" id="l_w" min="-1" max="1" step="0.02"></label><label>Lamps<input type="range" id="l_k" min="0.15" max="2" step="0.02"></label><div class="e"><button class="alt" id="lall"></button><button class="alt" id="lres">Reset</button><button class="go" id="lx">Done</button></div></div>
<div class="panel" id="pr" hidden>'''),
("$('tip').hidden=d.k!=='f'&&d.k!=='h';}}","$('lamp').hidden=!d.lamp;$('lamp').lastChild.textContent=d.on?'Turn off':'Turn on';$('lamp').setAttribute('aria-pressed',!!d.on);if(dialFor!==selId+d.u)dials(false)}else dials(false)}"),
("$('tip').onclick=()=>send('tip');","""let dialFor='';function dials(on){$('dials').hidden=!on;$('acts').hidden=on;if(on)$('tints').hidden=true;else if(selId&&by[selId].t)$('tints').hidden=false}
$('tip').onclick=()=>dials(true);$('dx').onclick=()=>dials(false);$('tipq').onclick=()=>send('tip');$('strt').onclick=()=>send('straight');$('lamp').onclick=()=>{Sound.play('tick');send('lamp')};
for(const el of document.querySelectorAll('.dl')){let x0=0,v=0,id=null,pos=0;const ax=el.dataset.ax,go=(a,o)=>{send('rot',{ax,a:a*Math.PI/180,...o});el.style.setProperty('--x',pos+a/.8+'px');el.setAttribute('aria-valuenow',Math.round(a))};
 el.onpointerdown=e=>{id=e.pointerId;el.setPointerCapture(id);x0=e.clientX;v=0;go(0,{s:1})};el.onpointermove=e=>{if(e.pointerId===id){v=(e.clientX-x0)*.8;go(v)}};el.onpointerup=el.onpointercancel=e=>{if(e.pointerId!==id)return;id=null;go(v,{e:1});pos+=v/.8};
 el.onkeydown=e=>{const s={ArrowRight:5,ArrowLeft:-5}[e.key];if(s){e.preventDefault();go(s,{s:1,e:1});pos+=s/.8}}}
/* ---- light ---- */
const LT=()=>({t:.3,b:0,w:0,k:1,...(JSON.parse(cur).l||{})}),lampsIn=()=>JSON.parse(cur).i.filter(x=>by[x[1]]&&by[x[1]].g==='Lamps'&&x[1]!=='fan');
function lightUI(){const l=LT();for(const k of'tbwk')$('l_'+k).value=l[k];tod(l.t);const L=lampsIn(),on=L.some(x=>x[8]);$('lall').hidden=!L.length;$('lall').textContent=on?'Lamps off':'Lamps on';$('lall').dataset.on=on?'':'1'}
const tod=t=>{for(const b of $('tod').children)b.setAttribute('aria-pressed',Math.abs(b.dataset.t-t)<.02)},vals=()=>Object.fromEntries([...'tbwk'].map(k=>[k,+$('l_'+k).value]));
for(const k of'tbwk'){$('l_'+k).oninput=()=>{send('light',vals());if(k==='t')tod(+$('l_t').value)};$('l_'+k).onchange=()=>send('light',{...vals(),done:true})}
$('tod').onclick=e=>{const b=e.target.closest('button');if(!b)return;$('l_t').value=b.dataset.t;tod(+b.dataset.t);if(b.dataset.t==='1'&&!lampsIn().some(x=>x[8]))send('lamp',{all:true});send('light',{...vals(),done:true})};
$('lall').onclick=()=>{Sound.play('tick');send('lamp',{all:!!$('lall').dataset.on})};$('lres').onclick=()=>{for(const[k,v]of[['t',.3],['b',0],['w',0],['k',1]])$('l_'+k).value=v;tod(.3);send('light',{...vals(),done:true})};
const lp2=on=>{$('lp2').hidden=!on;$('sheet').style.visibility=on?'hidden':'';if(on){send('desel');lightUI()}fit()};$('light').onclick=()=>lp2($('lp2').hidden);$('lx').onclick=()=>lp2(false);"""),
("const fit=()=>document.documentElement.style.setProperty('--h',$('sheet').offsetHeight+'px')||started&&send('sheet',{f:$('ui').hidden?0:$('sheet').offsetHeight/innerHeight})","const fit=()=>{const h=($('lp2').hidden?$('sheet'):$('lp2')).offsetHeight;document.documentElement.style.setProperty('--h',h+'px');started&&send('sheet',{f:$('ui').hidden?0:h/innerHeight})}"),
("store.set('house.seen',1);btns()}","store.set('house.seen',1);btns();if(!$('lp2').hidden)lightUI()}"),
("store.set('house.room',d);btns()};","store.set('house.room',d);btns();if(!$('lp2').hidden)lightUI()};"),
("swap({...s,i:[]})","swap({...s,i:[]})"),
])
s=open('web/index.html').read();s=s.replace(",al=h.parts.map((p,i)=>i);",";").replace("if(dialFor!==selId+d.u)dials(false)","if(dialFor!==d.u){dialFor=d.u;dials(false)}else if(!$('dials').hidden)$('tints').hidden=true").replace("let dialFor='';","").replace("let send=null,","let dialFor='',send=null,");open('web/index.html','w').write(s)
ed('godot/main.gd',[('{"id": it.id, "t": it.t, "k": it.k,','{"u": it.u, "id": it.id, "t": it.t, "k": it.k,')])
