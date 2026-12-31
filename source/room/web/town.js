/* The neighborhood as the page knows it: which lots there are, what stands on them, which stretches of road are built, and the map.
   A house is known by its kind ("vic"); a second one of the same kind is "vic~2", and so on: each has its own things, yard and name. */
window.Town=(()=>{
const M=window.TM,KD=h=>String(h||'').split('~')[0],DOCK=/^D[1-3]$/,near={};
/* a row of houses that stand wall to wall is one long lot, B1L; the places on it are B1L.1, B1L.2 … and RO says where each of them is: how far along, and half its width */
let RO={};const base=k=>String(k||'').split('.')[0],l=k=>M.l[base(k)],isLot=k=>DOCK.test(k)||!!l(k);
for(const[a,b]of M.e){(near[a]=near[a]||[]).push(b);(near[b]=near[b]||[]).push(a)}
/* the pieces of road that have to be built to get from what is there (a Set) to the piece u, in the order they are laid */
const way=(have,u)=>{if(!u||have.has(u))return[];const from=new Map([[u,null]]),Q=[u];for(let i=0;i<Q.length;i++)for(const v of near[Q[i]]||[]){if(from.has(v))continue;from.set(v,Q[i]);if(have.has(v)){const o=[];for(let q=Q[i];q;q=from.get(q))o.push(q);return o}Q.push(v)}return[]};
/* lots in the order they are offered: near the start of the road first */
const rank=(()=>{const d={},Q=[...M.c];for(const u of Q)d[u]=0;for(let i=0;i<Q.length;i++)for(const v of near[Q[i]]||[])if(!(v in d)){d[v]=d[Q[i]]+1;Q.push(v)}return d})(),
 ORDER=Object.keys(M.l).sort((a,b)=>rank[M.l[a][0]]-rank[M.l[b][0]]||(a<b?-1:1));
const at=k=>{if(DOCK.test(k))return[-74,M.p[2]];const[,s,t,x,z,a]=l(k),o=s*({S:16,L:25,X:42,K:42,W:34}[t]||20),q=RO[k]?RO[k][0]:0;return[x+o*Math.cos(a)+q*Math.sin(a),z-o*Math.sin(a)+q*Math.cos(a)]};
/* an address for every lot: odd numbers on the left, even ones on the right */
const ADR=(()=>{const o={},c={};for(const k of Object.keys(M.l).sort((a,b)=>M.l[b][4]-M.l[a][4]||(a<b?-1:1))){if(M.l[k][2]==='W'){o[k]='The waterfront';continue}const st=M.u[M.l[k][0]][1],q=st+M.l[k][1];c[q]=(c[q]||0)+1;o[k]=2*c[q]-(M.l[k][1]<0?1:0)+' '+M.n[st]}return o})();
const name=k=>{const n=+String(k).split('.')[1];return DOCK.test(k)?'The pier':(ADR[base(k)]||'').replace(' ',(n?String.fromCharCode(64+n):'')+' ')};
/* which lots a house of this sort can stand on: f names the sizes it was built for */
const wet=k=>!!(l(k)||[])[6],   // a lot whose back is on the river
 fits=(x,k)=>x.dock?k===x.dock:!DOCK.test(k)&&(!x.w||wet(k))&&!(x.dp>36&&k==='A5R')&&(x.f||'ML').includes(l(k)[2]);
/* room on it? for a row: where along it the next house of this width goes, right beside the others */
const slot=(k,w,L)=>{const q=Object.keys(L).filter(a=>a.startsWith(k+'.')&&RO[a]).map(a=>[RO[a][0]-RO[a][1],RO[a][0]+RO[a][1]]).sort((a,b)=>b[1]-a[1]);let e=28;for(const[a,b]of[...q,[-28.01,-28.01]]){if(e-b>=w-.005)return e-w/2;e=Math.min(e,a)}return null},
 free=(x,k,L)=>fits(x,k)&&(l(k)[2]==='R'?slot(k,x.rw,L)!=null:!L[k]),
 /* puts a house on a lot and answers with the full name of the place */
 put=(q,h,k,x)=>{q.r=q.r||{};for(const a in q.l)if(q.l[a]===h){delete q.l[a];delete q.r[a]}RO=q.r;if(l(k)&&l(k)[2]==='R'&&!k.includes('.')){const o=slot(k,x.rw,q.l);if(o==null)return'';let n=1;while(q.l[k+'.'+n])n++;k+='.'+n;q.r[k]=[+o.toFixed(3),x.rw/2]}q.l[k]=h;return k};
const START={beach:'A1L',vic:'A1R',villa:'A2L',craft:'A2R'};
/* the saved neighborhood: l = what stands on which lot, b = the road built so far. A player from before the river gets every house a lot in the new place */
const load=(store,HS)=>{let q=store.get('house.land',null);
 if(!q||!q.l){const old=store.get('house.lots',{}),seen=['house.seen','house.street','house.lots','house.mine','house.beach'].some(k=>store.get(k,null)!=null),b=new Set(M.c);q={l:{},b:[]};const set=(h,k)=>{if(!k||q.l[k])return;q.l[k]=h;for(const u of way(b,(M.l[k]||[])[0]))b.add(u)};
  if(seen){for(const h in START)set(h,START[h]);const L=Object.entries(old).filter(e=>HS[e[1]]&&!START[e[1]]).sort((x,y)=>x[0].slice(1)-y[0].slice(1)).map(e=>e[1]);for(const h of[...new Set([...L,...store.get('house.mine',[])])])if(HS[h]&&!START[h]&&!Object.values(q.l).includes(h))set(h,HS[h].dock||ORDER.find(k=>l(k)[2]!=='R'&&!q.l[k]&&fits(HS[h],k)))}else set('beach','A1L');
  q.b=[...b];store.set('house.land',q);if(seen)store.set('house.mine',[...new Set([...Object.keys(START),...store.get('house.mine',[])])]);else store.set('house.mine',['beach'])}
 /* the map has changed since: the roads that are always there are there, and a house whose lot is gone or too small now moves to one that suits it */
 const b=new Set([...M.c,...(q.b||[]).filter(u=>M.u[u])]),n0=(q.b||[]).length;let mv=b.size!==n0;RO=q.r||{};
 for(const k of Object.keys(q.l)){const h=q.l[k],x=HS[KD(h)];if(!x||isLot(k)&&fits(x,k))continue;const o={...q.l};delete o[k];
  if(x.w){   // a home with water of its own has to stand on the river: next to where it stood in its row if it can, on a free lot by the water, or it changes places with a house that does not need the water
   const has=a=>b.has(M.l[a][0])?0:1,R=a=>(l(a)[2]==='R')===k.includes('.')?0:1,L=ORDER.filter(a=>fits(x,a)),go=(h,a,x)=>{put(q,h,a,x);for(const u of way(b,M.l[a][0]))b.add(u);mv=true};
   const f=L.filter(a=>free(x,a,o)).sort((a,c)=>R(a)-R(c)||has(a)-has(c))[0];if(f){go(h,f,x);continue}
   let ok=0;for(const a of L.filter(a=>l(a)[2]!=='R')){const h2=q.l[a],y=h2&&HS[KD(h2)];if(!y||y.w)continue;const t=[...(isLot(k)&&l(k)[2]!=='R'?[k]:[]),...ORDER.filter(c=>l(c)[2]!=='R'&&!wet(c)&&!o[c]).sort((c,d)=>has(c)-has(d))].find(c=>fits(y,c));if(!t)continue;delete q.l[k];go(h2,t,y);go(h,a,x);ok=1;break}
   if(!ok){delete q.l[k];mv=true}continue}
  const t=x.dock||ORDER.filter(a=>l(a)[2]!=='R'&&!o[a]&&fits(x,a)).sort((a,c)=>(b.has(M.l[a][0])?0:1)-(b.has(M.l[c][0])?0:1))[0];if(!t||o[t]){if(isLot(k))continue;delete q.l[k];mv=true;continue}
  delete q.l[k];q.l[t]=h;for(const u of way(b,(M.l[t]||[])[0]))b.add(u);mv=true}
 /* a house in a row that has become wider since (the Montreal pair): it takes a new place in a row, or a lot of its own */
 for(const k of Object.keys(RO)){const h=q.l[k],x=h&&HS[KD(h)];if(!x||!x.rw||Math.abs(RO[k][1]-x.rw/2)<.02)continue;const o={...q.l};delete o[k];const near1=a=>(b.has(M.l[a][0])?0:1),t=[base(k),...ORDER.filter(a=>l(a)[2]==='R'),...ORDER.filter(a=>l(a)[2]!=='R')].filter(a=>fits(x,a)&&(l(a)[2]==='R'||!o[a])).sort((a,c)=>near1(a)-near1(c));for(const a of t){delete q.l[k];delete q.r[k];if(put(q,h,a,x)){for(const u of way(b,M.l[a][0]))b.add(u);mv=true;break}}}
 for(const k of Object.keys(RO))if(!q.l[k]){delete RO[k];mv=true}   // a place in a row that nobody stands on any more
 if(mv){q.b=[...b];store.set('house.land',q)}
 return q};
/* the packs come small; the engine wants plain numbers. Opened up here, where that is quick */
const open=u=>{const v=new DataView(u.buffer,u.byteOffset,u.byteLength),hl=v.getUint32(0,true),R=JSON.parse(new TextDecoder().decode(u.subarray(4,4+hl))),o=u.byteOffset+4+hl,J=[];let n=0;
 const src=(T,off,len)=>(o+off)%T.BYTES_PER_ELEMENT?new T(u.buffer.slice(o+off,o+off+len*T.BYTES_PER_ELEMENT)):new T(u.buffer,o+off,len),room=(T,len,f)=>{const a=n;J.push([T,a,len,f]);n+=len*T.BYTES_PER_ELEMENT;n+=(4-n%4)%4;return a},same=(off,len)=>room(Uint8Array,len,d=>d.set(src(Uint8Array,off,len)));
 for(const k of['atlas','glight'])if(R[k])R[k][2]=same(R[k][2],R[k][0]*R[k][1]*3);if(R.gmask)R.gmask[2]=same(R.gmask[2],R.gmask[0]*R.gmask[1]);if(R.bin)for(const k in R.bin)R.bin[k][2]=same(R.bin[k][2],R.bin[k][3]);
 for(const g of R.groups){const c=g.n,P=src(Uint16Array,g.P,c*3),N=src(Int8Array,g.N,c*3),lo=g.lo,sp=g.sp.map(q=>q/65535);
  g.P=room(Float32Array,c*3,d=>{for(let i=0;i<c*3;i+=3){d[i]=lo[0]+P[i]*sp[0];d[i+1]=lo[1]+P[i+1]*sp[1];d[i+2]=lo[2]+P[i+2]*sp[2]}});g.N=room(Float32Array,c*3,d=>{for(let i=0;i<c*3;i++)d[i]=N[i]/127});
  if(g.X!=null){const X=src(Float32Array,g.X,c*4);g.X=room(Float32Array,c*2,d=>{for(let i=0;i<c;i++){d[2*i]=X[4*i];d[2*i+1]=X[4*i+1]}});g.Y=room(Float32Array,c*2,d=>{for(let i=0;i<c;i++){d[2*i]=X[4*i+2];d[2*i+1]=X[4*i+3]}})}
  if(g.C!=null){const C=src(Uint8Array,g.C,c*4);g.C=room(Float32Array,c*4,d=>{for(let i=0;i<c*4;i++)d[i]=C[i]/255})}
  g.I=same(g.I,g.i*4);for(const l of g.l||[])l[1]=same(l[1],l[2]*4)}
 let j=JSON.stringify(R);let e=new TextEncoder().encode(j);const pad=(4-e.length%4)%4,q=new Uint8Array(4+e.length+pad+n);new DataView(q.buffer).setUint32(0,e.length+pad,true);q.set(e,4);q.fill(32,4+e.length,4+e.length+pad);const b=4+e.length+pad;for(const[T,a,len,f]of J)f(new T(q.buffer,b+a,len));return q};
/* the map. on(k) says how a lot looks: {c: class, t: words, p: may be pressed} */
const line=l=>'M'+l.map(p=>p.join(' ')).join('L'),
 map=(have,on,more='')=>{const all=Object.entries(M.u),rd=(c,f)=>`<path class="${c}" d="${all.filter(([u])=>f(u)).flatMap(([,q])=>q[2]).map(line).join('')}"/>`,sh=M.p[1],W=`M-150 -340H${sh}`;
 const lots=Object.entries(M.l).map(([k,[u,s,t,x,z,a]])=>{const q=on(k);if(!q)return'';const w={S:17,L:41,R:56,X:95,K:95,W:24}[t]||26,d={S:19,L:35,R:23,X:69,K:69,W:58}[t]||28;return`<g class="lt ${q.c}" transform="translate(${x} ${z}) rotate(${-a*180/Math.PI})"${q.p?` role="button" tabindex="0" data-k="${k}" aria-label="${q.a||q.t||name(k)}"`:''}><rect x="${s>0?7.5:-7.5-d}" y="${-w/2+.6}" width="${d}" height="${w-1.2}" rx="2.5"/></g>`}).join('');
 const names=Object.keys(M.l).map(k=>{const q=on(k);if(!q||!q.t)return'';const[x,z]=at(k);return`<text x="${x}" y="${z+1.8}">${q.t}</text>`}).join('');
 return`<svg viewBox="-140 -322 630 650" role="group" aria-label="Map of the neighborhood"><rect x="-140" y="-322" width="630" height="650" class="gr"/><path class="sea" d="M-140 -322H-52C-44 -240 -58 -160 -48 -80S-56 80 -46 160S-54 260 -44 328H-140Z"/><path class="riv" d="${line(M.r)}"/><path class="sea" d="${line(M.w)}Z"/>${Object.values(M.t).map(l=>`<path class="trl" d="${line(l)}"/>`).join('')}<path class="pr" d="M${M.p[0]} ${M.p[2]}H${M.p[1]+4}"/>${rd('rno',u=>!have.has(u))}${rd('rda',u=>have.has(u))}${rd('rdc',u=>have.has(u))}${lots}${names}${more}</svg>`};
return{M,KD,DOCK,isLot,l,base,row:k=>RO[k],way,ORDER,at,name,wet,fits,free,put,load,open,map}})();
