// The planner behind the builder: where cabinets can go in a room, ready-made set-ups, and the worktops and backsplashes that follow from them.
// Everything here is in centimeters. A piece: {u,b,v,w,s,o,y,t,f}: base, sizes and choices, the wall it stands on, how far from the wall's left end, how far out, how high.
const Planner=(()=>{
const isW=b=>CAB.K[b]&&CAB.K[b].k==='w',tallB=['cb_t','cb_f'],hit=(a,b,c,d)=>a<d-.5&&c<b-.5;
// ---- the room: four walls seen from inside, each measured from its left end
function room(d,ctx,by,o={}){const lo=d.lo,hi=d.hi,F=[];
 for(let w=0;w<4;w++){const q=d.w[w],L=Math.floor((q.b-q.a)*100),f={w,L,yaw:[0,Math.PI/2,Math.PI,-Math.PI/2][w],ok:q.ok,holes:[],top:[]};
  if(w===0)Object.assign(f,{ox:q.a,oz:q.at,sx:1,sz:0,ix:0,iz:1});if(w===1)Object.assign(f,{ox:q.at,oz:q.b,sx:0,sz:-1,ix:1,iz:0});if(w===2)Object.assign(f,{ox:q.b,oz:q.at,sx:-1,sz:0,ix:0,iz:-1});if(w===3)Object.assign(f,{ox:q.at,oz:q.a,sx:0,sz:1,ix:-1,iz:0});
  const rev=w===1||w===2;for(const[a,b,y0,y1,t]of q.holes){const p=rev?q.b-b:a-q.a,r=rev?q.b-a:b-q.a;f.holes.push({a:p*100,b:r*100,y0:y0*100,y1:y1*100,door:t!==1||y0<.12,win:t===1})}
  f.top=q.top.map(x=>x*100);if(rev)f.top.reverse();F.push(f)}
 const Rm={r:d.r,lo,hi,H:Math.round((hi[1]-lo[1])*100),F,X:(hi[0]-lo[0])*100,Z:(hi[2]-lo[2])*100,wells:d.wells||[],stairs:(o.stairs||[]).filter(s=>s.a===d.r||s.b===d.r).map(s=>[s.x0,s.x1,s.z0,s.z1]),keep:[]};
 return Rm}
const L_=w=>[1,2,3,0][w],R_=w=>[3,0,1,2][w];   // the wall to the left, the wall to the right
// footprint in the room, meters: [x0,x1,z0,z1]
function foot(F,p){const f=F[p.w],a=p.s/100,b=(p.s+p.v[0])/100,c=(p.o||0)/100,d=c+p.v[2]/100,X=[f.ox+f.sx*a+f.ix*c,f.ox+f.sx*b+f.ix*d],Z=[f.oz+f.sz*a+f.iz*c,f.oz+f.sz*b+f.iz*d];return[Math.min(...X),Math.max(...X),Math.min(...Z),Math.max(...Z)]}
const over=(a,b,g=0)=>a[0]<b[1]+g&&a[1]>b[0]-g&&a[2]<b[3]+g&&a[3]>b[2]-g;
function toWall(f,r){const s=[(r[0]-f.ox)*f.sx+(r[2]-f.oz)*f.sz,(r[1]-f.ox)*f.sx+(r[3]-f.oz)*f.sz].map(x=>x*100),d=[(r[0]-f.ox)*f.ix+(r[2]-f.oz)*f.iz,(r[1]-f.ox)*f.ix+(r[3]-f.oz)*f.iz].map(x=>x*100);return[Math.min(...s),Math.max(...s),Math.min(...d),Math.max(...d)]}
// the parts of a wall that cannot be used between two heights and out to a depth
function blocked(Rm,w,y0,y1,d){const f=Rm.F[w],B=[];if(!f||w>3)return B;for(const h of f.holes){if(h.y0<y1-1&&h.y1>y0+1){const m=h.door?(h.y0<12?9:7):6;B.push([h.a-m,h.b+m])}}
 for(let i=0;i<f.top.length;i++)if(f.top[i]<y1+1){const u=f.L/(f.top.length-1);B.push([(i-1)*u,(i+1)*u])}
 for(const k of Rm.keep){const q=toWall(f,k.r);if(q[2]<d&&k.y0*100<y1&&k.y1*100>y0)B.push([q[0]-3,q[1]+3])}
 for(const r of[...Rm.wells.map(z=>[z[0],z[1],z[2],z[3]]),...Rm.stairs]){const q=toWall(f,r);if(q[2]<d&&q[3]>0)B.push([q[0]-60,q[1]+4])}
 // a door round the corner needs room to pass
 if(y0<200){const l=Rm.F[L_(w)],r=Rm.F[R_(w)];if(l.holes.some(h=>h.door&&h.y1>y0&&h.b>l.L-d-2)||!l.ok&&0)B.push([-9,85]);if(r.holes.some(h=>h.door&&h.y1>y0&&h.a<d+2))B.push([f.L-85,f.L+9])}
 return B}
function free(Rm,w,y0,y1,d){const f=Rm.F[w];if(!f||!f.ok)return[];let I=[[0,f.L]];for(const[a,b]of blocked(Rm,w,y0,y1,d))I=I.flatMap(([p,q])=>b<=p||a>=q?[[p,q]]:[[p,a],[b,q]]).filter(([p,q])=>q-p>2);return I.map(([a,b])=>[Math.ceil(a),Math.floor(b)]).filter(q=>q[1]-q[0]>=10)}
const cut=(I,a,b)=>I.flatMap(([p,q])=>b<=p||a>=q?[[p,q]]:[[p,a],[b,q]]).filter(([p,q])=>q-p>.5),len=q=>q[1]-q[0],sum=I=>I.reduce((a,q)=>a+len(q),0);
const inside=(I,a,b)=>I.some(([p,q])=>a>=p-.5&&b<=q+.5);
// even cabinets over a length
const share=(l,ideal,max=100)=>{let n=Math.max(1,Math.round(l/ideal));while(l/n>max)n++;const w=Math.floor(l/n),o=Array(n).fill(w);for(let i=0,r=Math.round(l-w*n);i<r;i++)o[i]++;return o};
const sinkW=(t,W)=>t===3?Math.min(42,W-10):t===1?Math.min(78,W-8):t===2?W-3.6:Math.min(74,W-8);
const BH=87,TOP=91,UP=137;

// ---- ready-made set-ups. St: the look (door style, handles and so on); returns a list of {n, P}
// a set-up whose own pieces would run into each other is not offered
const tangled=(Rm,q)=>{const F=q.F?[...Rm.F.slice(0,4),...q.F]:Rm.F,A=q.P.filter(p=>!['gap','cb_c','cb_e'].includes(p.b)&&F[p.w]).map(p=>({f:foot(F,p),a:p.y,b:p.y+p.v[1]}));return A.some((s,i)=>A.slice(i+1).some(t=>s.a<t.b-.6&&t.a<s.b-.6&&over(s.f,t.f,-.022)))};
function ideas(kind,Rm,St){const G={Kitchen:kitchen,Pantry:pantry,Laundry:laundry,Closet:closet,Bookcase:books,Study:study,Workshop:workshop,Bathroom:bath}[kind],out=[],seen=new Set();for(const q of G(Rm,St)){if(!q||!q.P.length)continue;if(tangled(Rm,q))continue;const I=[...new Set(q.P.filter(p=>p.w>3).map(p=>p.w))];if(q.F===undefined){q.F=I.map((w,k)=>({...Rm.F[w],w:4+k}));for(const p of q.P)if(p.w>3)p.w=4+I.indexOf(p.w)}const k=JSON.stringify(q.P.map(p=>[p.b,p.v[0],p.v[1],p.v[4],p.w,p.s]));if(seen.has(k))continue;seen.add(k);out.push(q)}return out}
const mk=(b,o,w,s,St,y=0,off=0)=>{const v=[...CAB.K[b].d];if(['cb_b','cb_n','cb_u','cb_t','cb_c','cb_e'].includes(b)){v[3]=St.s;v[5]=St.h}if(b==='cb_d'){v[4]=St.s;v[5]=St.h}for(const k in o)v[k]=o[k];if(v[3]===9&&'cb_b cb_n cb_u cb_t cb_c cb_e'.includes(b))v[5]=0;return{b,v,w,s:Math.round(s),o:off,y}};

function kitchen(Rm,St){const fr=[0,1,2,3].map(w=>free(Rm,w,0,90,64)),big=[0,1,2,3].map(w=>[w,Math.max(0,...fr[w].map(len))]).filter(q=>q[1]>=120).sort((a,b)=>b[1]-a[1]),winW=w=>Rm.F[w].holes.some(h=>h.win&&h.y0>=88)?60:0,rank=big.map(([w,l])=>[w,l+winW(w)]).sort((a,b)=>b[1]-a[1]).map(q=>q[0]),C=[];
 const reach=(w,e)=>fr[w].some(q=>e?q[1]>=Rm.F[w].L-1&&len(q)>=150:q[0]<=1&&len(q)>=150),pair=(l,r)=>reach(l,1)&&reach(r,0);
 const Ls=[];for(const r of[0,1,2,3])if(pair(L_(r),r))Ls.push([L_(r),r]);Ls.sort((a,b)=>Math.min(rank.indexOf(a[0]),rank.indexOf(a[1]))-Math.min(rank.indexOf(b[0]),rank.indexOf(b[1])));
 const Us=[];for(const m of[0,1,2,3])if(pair(L_(m),m)&&pair(m,R_(m))&&Rm.F[m].L>=230)Us.push([L_(m),m,R_(m)]);
 const gal=[];for(const[a,b]of[[0,2],[1,3]])if(rank.includes(a)&&rank.includes(b)&&(a===0?Rm.Z:Rm.X)>=230)gal.push([a,b]);
 const add=(n,W,o)=>{const q=kit(Rm,St,W,fr,o);if(q){const isl=o.isl&&q.some(p=>p.w>3);if(o.isl&&!isl)return;C.push({n:n+(isl?' with an island':''),P:q})}};
 for(const isl of[1,0]){for(const W of Ls)add('L shape',W,{isl});if(rank.length)add('One wall',[rank[0]],{isl});for(const W of Us)add('U shape',W,{isl});for(const W of gal)add('Two walls',W,{isl});if(rank[1]!==undefined)add('One wall',[rank[1]],{isl})}
 for(const W of Ls)for(const flip of[1])add('L shape, turned round',W,{flip,isl:1});for(const W of Ls)add('L shape, open shelves',W,{up:'open',isl:1}),add('L shape, tall and roomy',W,{up:'ceil',tall:2,flip:1});
 if(rank.length){add('One wall, open shelves',[rank[0]],{up:'open',isl:1});add('One wall, open shelves',[rank[0]],{up:'open'});add('One wall, no wall cabinets',[rank[0]],{up:'none',isl:1});add('One wall, up to the ceiling',[rank[0]],{up:'ceil',tall:2,flip:1});add('One wall, turned round',[rank[0]],{flip:1})}
 for(const W of Us)add('U shape, open shelves',W,{up:'open',flip:1});for(const W of gal)add('Two walls, up to the ceiling',W,{up:'ceil',tall:2});
 return C}
// one kitchen on the given walls
function kit(Rm,St,Ws,fr,o){const P=[],base={},tall={},T=Math.min(Rm.H-4,220);for(const w of Ws){base[w]=fr[w].map(q=>[...q]);tall[w]=free(Rm,w,0,T,68)}const got=[];
 for(let i=0;i<Ws.length;i++)for(let j=0;j<Ws.length;j++)if(L_(Ws[j])===Ws[i]){const l=Ws[i],r=Ws[j],Ll=Rm.F[l].L;if(base[l].some(q=>q[1]>=Ll-1&&len(q)>=150)&&base[r].some(q=>q[0]<=1&&len(q)>=150)){P.push(mk('cb_c',{},r,0,St));base[l]=cut(base[l],Ll-95,Ll);base[r]=cut(base[r],0,95);tall[l]=cut(tall[l],Ll-95,Ll);tall[r]=cut(tall[r],0,95);got.push([l,r])}else{base[l]=cut(base[l],Ll-66,Ll);tall[l]=cut(tall[l],Ll-66,Ll)}}
 for(const w of Ws)base[w]=base[w].filter(q=>len(q)>=30);const all=()=>Ws.flatMap(w=>base[w].map(q=>({w,a:q[0],b:q[1]}))),tot=Ws.reduce((a,w)=>a+sum(base[w]),0);if(tot<170)return null;
 const take=(p)=>{P.push(p);if(!isW(p.b)){base[p.w]=cut(base[p.w],p.s,p.s+p.v[0]);tall[p.w]=cut(tall[p.w],p.s,p.s+p.v[0])}return p},winAt=(w,a,b,y0,y1)=>Rm.F[w].holes.some(h=>h.win&&hit(h.a,h.b,a,b)&&h.y0<y1&&h.y1>y0);
 // the refrigerator at an end that is not a corner, and something tall beside it
 const fw=tot>360?91:tot>260?76:60,ends=[];for(const w of Ws)for(const q of tall[w]){if(len(q)<fw)continue;const B=base[w].find(z=>z[0]<=q[0]+1&&z[1]>=q[1]-1);if(!B)continue;const cl=got.some(g=>g[1]===w)&&B[0]<=96,cr=got.some(g=>g[0]===w)&&B[1]>=Rm.F[w].L-96;ends.push({w,s:q[0],d:1,g:(cl&&q[0]-B[0]<2?-300:0)-(q[0]-B[0])+len(q)/9});ends.push({w,s:q[1]-fw,d:-1,g:(cr&&B[1]-q[1]<2?-300:0)-(B[1]-q[1])+len(q)/9+1})}
 ends.sort((a,b)=>b.g-a.g);const nice=ends.filter(e=>e.g>-120),E=(nice.length?nice:ends)[o.flip&&nice.length>1?1:0];if(!E)return null;
 take(mk('cb_f',{0:fw,1:fw>80?178:170,3:fw>80?St.fr:fw>70?(St.fr===3?3:2):St.fr===3?3:2},E.w,E.s,St));
 const nt=Math.min(o.tall||1,Math.floor((tot-fw-260)/62));let tp=E.d>0?E.s+fw:E.s-60;for(let i=0;i<nt;i++){if(!inside(tall[E.w],tp,tp+60))break;take(mk('cb_t',{0:60,1:T,4:[[2,0],[8,2],[1,4]][(o.flip?1:0)+(tot>620?0:0)][i]??0},E.w,tp,St));tp+=60*E.d}
 const ovenIn=P.some(p=>p.b==='cb_t'&&[1,2,3].includes(p.v[4]));
 // the sink, under a window when there is one
 const segs=all();if(!segs.length)return null;const sw=segs.some(q=>q.b-q.a>=200)?(St.sk===1||St.sk===2?90:80):60;let best=null;for(const q of segs){if(q.b-q.a<sw)continue;for(let s=q.a;s<=q.b-sw;s+=Math.max(1,Math.min(5,q.b-sw-s||1))){const h=Rm.F[q.w].holes.find(h=>h.win&&h.y0>=88&&h.y0<150&&hit(h.a,h.b,s,s+sw)),mid=s+sw/2;let g=h?200-Math.abs((h.a+h.b)/2-mid):60-Math.abs((q.a+q.b)/2-mid)*.3;if(!h&&q.b-q.a>250)g-=Math.abs(Math.min(mid-q.a,q.b-mid)-100)*.4;const lf=s-q.a,rt=q.b-s-sw;if(lf>0&&lf<30||rt>0&&rt<30)g-=25;if(o.flip&&!h&&q.w!==segs[0].w)g+=40;if(!best||g>best.g)best={g,w:q.w,s,q}}}
 if(!best)return null;take(mk('cb_n',{0:sw,4:sw<70?0:St.sk,6:St.fa},best.w,best.s,St));
 if(tot>=230){const r=[best.s+sw,best.s-60].filter(s=>inside(base[best.w],s,s+60));const s=r[o.flip&&r[1]!==undefined?1:0];if(s!==undefined)take(mk('cb_d',{3:St.dw},best.w,s,St))}
 // the range, with working space on both sides
 let rw=tot>640&&St.big?120:tot>480&&St.big?91:76,rg=null;for(const w0 of[rw,76,60]){if(rg)break;rw=w0;for(const q of all()){if(q.b-q.a<rw)continue;for(let s=q.a;s<=q.b-rw;s+=Math.max(1,Math.min(5,q.b-rw-s||1))){let g=winAt(q.w,s-5,s+rw+5,95,175)?-160:0;const lf=s-q.a,rt=q.b-rw-s;g+=Math.min(lf,60)+Math.min(rt,60)-Math.abs(lf-rt)*.15;if(lf>0&&lf<20||rt>0&&rt<20)g-=30;if(q.w!==best.w)g+=45;const cn=P.find(p=>p.w===q.w&&(p.b==='cb_n'));if(cn&&Math.abs(cn.s+cn.v[0]/2-s-rw/2)<120)g-=40;const cr=P.find(p=>p.w===q.w&&tallB.includes(p.b));if(cr&&(Math.abs(cr.s+cr.v[0]-s)<3||Math.abs(s+rw-cr.s)<3))g-=60;if(!rg||g>rg.g)rg={g,w:q.w,s}}}}
 if(rg){if(ovenIn&&St.ct!==undefined&&rw<=76){const p=take(mk('cb_b',{0:rw,4:4},rg.w,rg.s,St));P.push(mk('cb_k',{0:rw-4,3:St.ra===0?0:1},rg.w,rg.s+2,St,TOP,5))}else take(mk('cb_r',{0:rw,3:rw>85&&St.ra===1?2:St.ra},rg.w,rg.s,St))}
 // cabinets in what is left
 const cyc=o.flip?[1,3,1,2]:[1,2,1,3];let ci=0,bins=0;for(const w of Ws)for(const q of base[w]){if(len(q)<15){P.push(mk('cb_p',{0:Math.round(len(q)),3:0},w,q[0],St));continue}let x=q[0];const L=share(len(q),58,100);L.forEach((c,i)=>{const nr=rg&&rg.w===w&&(Math.abs(x+c-rg.s)<2||Math.abs(x-rg.s-rw)<2),ns=best.w===w&&(Math.abs(x+c-best.s)<2||Math.abs(x-best.s-sw)<2);let y=c<28?(c<18?0:7):nr&&c>=40?4:ns&&!bins&&c>=30&&c<=62?(bins=1,6):cyc[ci++%4];P.push(mk('cb_b',{0:c,4:y},w,x,St));x+=c})}
 // what hangs on the wall
 const mode=o.up||'std',Rg=P.find(p=>p.b==='cb_k')||P.find(p=>p.b==='cb_r');let hood=null;if(Rg){const hw=Math.max(Rg.v[0],St.ho===3?60:76),hs=(x=>{for(const p of P)if(p.w===Rg.w&&(tallB.includes(p.b))){if(p.s<Rg.s)x=Math.max(x,p.s+p.v[0]);else x=Math.min(x,p.s-hw)}return x})(Math.round(Rg.s+Rg.v[0]/2-hw/2)),hy=mode==='std'&&St.ho===3?165:162,lim=Math.min(...Rm.F[Rg.w].top.filter((_,i,a)=>{const x=i*Rm.F[Rg.w].L/(a.length-1);return x>hs-20&&x<hs+hw+20}),Rm.H),hh=St.ho===3?20:Math.min(110,lim-hy-1);if(hh>=20&&inside(free(Rm,Rg.w,hy,hy+hh,50),hs,hs+hw))P.push(hood=mk('cb_h',{0:hw,1:Math.round(hh),2:48,3:hh<45?3:St.ho},Rg.w,hs,St,hy))}
 if(mode!=='none'){const uh=mode==='ceil'?Math.max(60,Math.min(120,Rm.H-UP-3)):Math.min(St.uh||76,Rm.H-UP-3);for(const w of Ws){const f=Rm.F[w];let I=mode==='open'?free(Rm,w,UP,UP+45,30):free(Rm,w,UP,UP+uh,37);for(const p of P){if(p.w!==w)continue;if(tallB.includes(p.b))I=cut(I,p.s,p.s+p.v[0]);if(p.b==='cb_h'||p===Rg)I=cut(I,p.s,p.s+p.v[0])}
   const on=P.filter(p=>p.w===w&&!isW(p.b)&&!tallB.includes(p.b)).map(p=>[p.s,p.s+p.v[0]]);const lf=got.find(g=>g[0]===w),rt=got.find(g=>g[1]===w);if(lf)on.push([f.L-95,f.L]);I=I.flatMap(q=>on.map(z=>[Math.max(q[0],z[0]),Math.min(q[1],z[1])])).filter(q=>len(q)>0).sort((a,b)=>a[0]-b[0]).reduce((a,q)=>{const l=a[a.length-1];l&&q[0]-l[1]<2?l[1]=Math.max(l[1],q[1]):a.push([...q]);return a},[]);
   if(mode==='open'){if(rt)I=I.map(q=>q[0]<30?[30,q[1]]:q);for(const q of I)if(len(q)>=40)for(const y of[UP+3,UP+39])if(y+4<Rm.H-20)P.push(mk('cb_l',{0:Math.round(len(q)),3:St.lf||0},w,q[0],St,y));continue}
   if(rt&&I.some(q=>q[0]<1&&len(q)>=60)&&P.uc!==0){const l=rt[0],Fl=free(Rm,l,UP,UP+uh,37);if(Fl.some(q=>q[1]>=Rm.F[l].L-1&&len(q)>=60)&&!P.some(p=>p.w===l&&(tallB.includes(p.b)||p.b==='cb_h')&&p.s+p.v[0]>Rm.F[l].L-60)){P.push(mk('cb_e',{1:Math.round(uh)},w,0,St,UP));I=cut(I,0,60);(P.cu=P.cu||[]).push(l)}else I=cut(I,0,36)}else if(rt)I=cut(I,0,36);
   P.wI=P.wI||{};P.wI[w]=I}
  for(const w in P.wI||{}){let I=P.wI[w];if((P.cu||[]).includes(+w))I=cut(I,Rm.F[w].L-60,Rm.F[w].L);let k=0;for(const q of I){if(len(q)<20)continue;let x=q[0];share(len(q),62,95).forEach(c=>{const gl=St.gl&&(k++%3===1);P.push(mk('cb_u',{0:c,1:Math.round(uh),4:gl?2:0},+w,x,St,UP));x+=c})}}
  // over the refrigerator
  for(const p of P.filter(p=>p.b==='cb_f')){const y=p.v[1]+3,h=Math.min((mode==='ceil'?Rm.H-3:Math.max(UP+uh,T))-y,60);if(h>=30&&St.fr!==3&&inside(free(Rm,p.w,y,y+h,60),p.s,p.s+p.v[0]))P.push(mk('cb_u',{0:p.v[0],1:Math.round(h),2:58,4:0},p.w,p.s,St,y))}}
 delete P.wI;delete P.cu;if(o.isl)island(Rm,St,P,Ws[Ws.length>2?1:0]);return P}
// an island, wherever there is room to walk all the way round
function doorsteps(Rm){const Z=[];for(let w=0;w<4;w++)for(const h of Rm.F[w].holes)if(h.door&&h.y0<12)Z.push(foot(Rm.F,{w,s:h.a,o:0,v:[h.b-h.a,0,95]}));for(const z of Rm.wells)Z.push([z[0]-.5,z[1]+.5,z[2]-.5,z[3]+.5]);for(const z of Rm.stairs)Z.push([z[0]-.5,z[1]+.5,z[2]-.5,z[3]+.5]);return Z}
function island(Rm,St,P,w,L0=0){const f=Rm.F[w],deep=w%2?Rm.X:Rm.Z,bad=[...doorsteps(Rm)],B=P.filter(p=>!isW(p.b)&&p.b!=='cb_k').map(p=>foot(Rm.F,p));let best=null;for(const D of[90,63])for(let L=Math.min(L0||240,Math.floor(f.L-170));L>=120;L-=20){for(const g of[108,118,98,130])for(let k=0;k<9;k++){const s=Math.round((f.L-L)/2+(k%2?-1:1)*Math.ceil(k/2)*30),o=64+g;if(s<75||s+L>f.L-75||o+D+75>deep)continue;const r=foot(Rm.F,{w,s,o,v:[L,0,D]});if(bad.some(z=>over(r,z,.02))||B.some(z=>over(r,z,.88))||Rm.keep.some(z=>z.y1>.25&&over(r,z.r,.62)))continue;if(!best||L+D*2-k*4>best.g)best={g:L+D*2-k*4,L,D,s,o,r}}if(best)break}
 if(!best)return;const{L,D,s,o}=best,i=Rm.F.length,q=Rm.F[w],ex=(o+D)/100,e=(s+L)/100;   // it faces the wall it works with
 Rm.F.push({w:i,L,isl:1,yaw:f.yaw+Math.PI,ox:q.ox+q.sx*e+q.ix*ex,oz:q.oz+q.sz*e+q.iz*ex,sx:-q.sx,sz:-q.sz,ix:-q.ix,iz:-q.iz,holes:[],top:[Rm.H,Rm.H],ok:true,over:D>80?30:3});
 const ov=D>80?30:3;let x=0;const c=share(L,62,95);c.forEach((n,k)=>{P.push(mk('cb_b',{0:n,4:[2,1,4,5][(k+(c.length>3?3:0))%4]===5&&St.s>4?1:[2,1,4,5][k%4]},i,x,St,0,ov));x+=n});P.push(mk('cb_p',{0:L,2:3,3:1+[1,2,3,0,4,1,1,1,8,0][St.s]},i,0,St,0,ov-3))}
const along=(Rm,y1,d,min=60)=>[0,1,2,3].flatMap(w=>free(Rm,w,0,y1,d).filter(q=>len(q)>=min).map(q=>({w,a:q[0],b:q[1]}))).sort((a,b)=>(b.b-b.a)-(a.b-a.a));
function run(P,St,b,w,a,l,ideal,vs,o={}){let x=a;share(l,ideal,o.max||100).forEach((c,i)=>{P.push(mk(b,{0:c,...(o.v||{}),4:vs[i%vs.length]},w,x,St,o.y||0));x+=c})}
function row_(Rm,St,ideal,sets,o={}){const T=Math.min(Rm.H-4,o.T||240),C=[],Q=along(Rm,T,o.d||60);for(const[n,vs]of sets){for(const q of Q.slice(0,3)){const P=[];run(P,St,'cb_t',q.w,q.a,q.b-q.a,ideal,vs,{v:{1:T,2:o.d||60}});C.push({n,P})}for(let i=0;i<Q.length;i++)for(let j=0;j<Q.length;j++){const p=Q[i],q=Q[j];if(L_(q.w)===p.w&&p.b>=Rm.F[p.w].L-1&&q.a<=1){const P=[],g=(o.d||60)+2;run(P,St,'cb_t',q.w,0,q.b,ideal,vs,{v:{1:T,2:o.d||60}});if(p.b-p.a-g>=40){run(P,St,'cb_t',p.w,p.a,p.b-p.a-g,ideal,[...vs].reverse(),{v:{1:T,2:o.d||60}});C.push({n:n+', round the corner',P})}}}}return C}
function closet(Rm,St){return[...row_(Rm,St,80,[['Hanging and shelves',[6,5,11,4]],['Hanging and drawers',[4,6,6,11]],['Mostly hanging',[6,11]],['Mostly shelves',[5,4,6]],['Shoes and hanging',[11,5,6]]]),...row_(Rm,St,60,[['Narrow units',[6,4,5]]])]}
function pantry(Rm,St){return[...row_(Rm,St,60,[['Doors and drawers',[4,0,4]],['Open shelves',[5]],['Shelves over doors',[10]],['Doors all along',[0]],['With a broom closet',[7,4,5,0]]]),...counter(Rm,St,'Shelves over a counter',{base:[1,3,5,9],open:3})]}
function books(Rm,St){return[...row_(Rm,St,82,[['Wall of books',[5]],['Books over cabinets',[10]],['Books and drawers',[10,5,10]]],{d:32,T:240}),...row_(Rm,St,60,[['Narrow bookcases',[5]]],{d:30,T:210}),...counter(Rm,St,'Low bookcases',{base:[5],H:60,open:0,d:34})]}
// a counter along a wall, with things above it
function counter(Rm,St,n,o){const C=[],H=o.H||BH,d=o.d||60;for(const q of along(Rm,H+6,d+4,80).slice(0,3)){const P=[];run(P,St,'cb_b',q.w,q.a,q.b-q.a,60,o.base,{v:{1:H,2:d}});above(Rm,St,P,q.w,q.a,q.b,o);C.push({n,P})}return C}
function above(Rm,St,P,w,a,b,o){if(o.open)for(let i=0;i<o.open;i++){const y=(o.uy||UP)+i*34;for(const q of free(Rm,w,y,y+20,30)){const p=Math.max(q[0],a),r=Math.min(q[1],b);if(r-p>=40&&y<Rm.H-25)P.push(mk('cb_l',{0:r-p,3:St.lf||0},w,p,St,y))}}
 if(o.up){const h=Math.min(o.uh||72,Rm.H-UP-3);for(const q of free(Rm,w,UP,UP+h,37)){const p=Math.max(q[0],a),r=Math.min(q[1],b);if(r-p>=30)run(P,St,'cb_u',w,p,r-p,62,[0,St.gl?2:0],{y:UP,v:{1:h}})}}}
function study(Rm,St){const C=[];for(const q of along(Rm,80,62,150).slice(0,3)){const l=q.b-q.a;for(const m of[0,1,2]){const P=[],sd={...St},T=Math.min(Rm.H-4,230),bw=m===1?0:Math.min(90,Math.floor((l-150)/2));let a=q.a,b=q.b;const tl=bw>=45&&inside(free(Rm,q.w,0,T,60),a,a+bw)&&inside(free(Rm,q.w,0,T,60),b-bw,b);if(tl&&m===0){for(const s of[a,b-bw])P.push(mk('cb_t',{0:bw,1:T,2:36,4:10},q.w,s,sd));a+=bw;b-=bw}else if(tl){P.push(mk('cb_t',{0:bw,1:T,2:36,4:5},q.w,m===2?a:b-bw,sd));m===2?a+=bw:b-=bw}
   b=Math.min(b,a+300);const k=b-a,c=Math.min(50,Math.floor((k-75)/2));if(c<30){const e=Math.min(50,k-75);if(e<30)continue;P.push(mk('cb_b',{0:e,1:71,2:58,4:2},q.w,a,sd));P.push({b:'gap',v:[k-e-3,71,58],w:q.w,s:a+e,o:0,y:0});P.push(mk('cb_p',{0:3,1:71,2:58},q.w,b-3,sd))}else{P.push(mk('cb_b',{0:c,1:71,2:58,4:2},q.w,a,sd));P.push({b:'gap',v:[k-2*c,71,58],w:q.w,s:a+c,o:0,y:0});P.push(mk('cb_b',{0:c,1:71,2:58,4:m?1:2},q.w,b-c,sd))}
   above(Rm,St,P,q.w,a,b,m===2?{up:1}:{open:2,uy:125});C.push({n:['Desk between bookcases','Desk with shelves','Desk and one bookcase'][tl||m===1?m:1],P})}}return C}
function laundry(Rm,St){const C=[];for(const q of along(Rm,92,64,125).slice(0,3))for(const m of[0,1,2]){const P=[],l=q.b-q.a;let a=q.a,b=q.b;const T=Math.min(Rm.H-4,220);if(l>=255&&m<2&&inside(free(Rm,q.w,0,T,62),m?b-60:a,m?b:a+60)){P.push(mk('cb_t',{0:60,1:T,4:7},q.w,m?b-60:a,St));m?b-=60:a+=60}
  const W=[mk('cb_d',{3:4},q.w,a,St),mk('cb_d',{3:5},q.w,a+60,St)];if(m===1){W[0].s=b-120;W[1].s=b-60;b-=120}else a+=120;P.push(...W);if(b-a>=60){const s=Math.min(80,b-a);P.push(mk('cb_n',{0:s,4:St.sk===2?2:0,6:St.fa},q.w,m===1?b-s:a,St));m===1?b-=s:a+=s}if(b-a>=20)run(P,St,'cb_b',q.w,a,b-a,60,[9,2,1]);else if(b-a>1)P.push(mk('cb_p',{0:b-a,3:0},q.w,a,St));
  const t=P.find(p=>p.b==='cb_t');let x0=q.a,x1=q.b;if(t)t.s===q.a?x0+=60:x1-=60;above(Rm,St,P,q.w,x0,x1,m===2?{open:2}:{up:1});C.push({n:['Washer, dryer and sink','Turned round','With open shelves'][m],P})}return C}
function workshop(Rm,St){const C=[];for(const q of along(Rm,95,64,120).slice(0,3))for(const m of[0,1,2]){const P=[],l=q.b-q.a;let a=q.a,b=q.b;const T=Math.min(Rm.H-4,210);if(m!==1&&l>=260&&inside(free(Rm,q.w,0,T,62),m?b-80:a,m?b:a+80)){P.push(mk('cb_t',{0:80,1:T,4:m?5:0},q.w,m?b-80:a,St));m?b-=80:a+=80}
  if(m===2&&b-a>=230){const k=Math.floor((b-a-120)/2);P.push(mk('cb_b',{0:Math.min(k,90),4:3},q.w,a,St));const c=Math.min(k,90);P.push({b:'gap',v:[b-a-2*c,87,60],w:q.w,s:a+c,o:0,y:0});P.push(mk('cb_b',{0:c,4:2},q.w,b-c,St))}else run(P,St,'cb_b',q.w,a,b-a,62,m?[2,5,3]:[3,1,2,5]);
  above(Rm,St,P,q.w,a,b,{open:1,uy:Math.min(188,Rm.H-35)});P.st=2;C.push({n:['Bench and a tall cabinet','Bench along the wall','Bench with room for a stool'][m],P})}return C}
function bath(Rm,St){const C=[];for(const q of along(Rm,92,56,60).slice(0,3))for(const m of[0,1,2]){const P=[],l=Math.min(q.b-q.a,m===1?240:180),two=m===1&&l>=150,a=Math.round(q.a+(q.b-q.a-l)/2);if(two){const e=Math.min(80,Math.floor(l/2)),r=l-2*e;P.push(mk('cb_n',{0:e,2:52,4:4,6:St.fa},q.w,a,St));if(r>=15)P.push(mk('cb_b',{0:r,2:52,4:2},q.w,a+e,St));P.push(mk('cb_n',{0:e,2:52,4:4,6:St.fa},q.w,a+l-e,St));if(r>0&&r<15)P.push(mk('cb_p',{0:r,2:52},q.w,a+e,St))}else{const e=Math.min(80,l);if(e<45)continue;let x=a;if(l-e>=30){const c=l-e;P.push(mk('cb_b',{0:c,2:52,4:m?3:2},q.w,m?a+e:a,St));x=m?a:a+c}P.push(mk('cb_n',{0:e,2:52,4:4,6:St.fa},q.w,x,St))}
  if(m===2&&q.b-a-l>=40&&inside(free(Rm,q.w,0,200,45),a+l,a+l+40))P.push(mk('cb_t',{0:40,1:Math.min(Rm.H-4,200),2:40,4:0},q.w,a+l,St));P.lowsplash=1;C.push({n:['Vanity with drawers','Two sinks','Vanity and a linen cabinet'][m],P})}return C}

// ---- worktops, backsplashes: worked out anew after every change. St.tf top, St.te edge, St.st kind of splash, St.sm how high
function derive(Rm,P,St){const D=[],F=Rm.F;for(const f of F){const w=f.w,B=[];for(const p of P){if(p.w!==w)continue;if(['cb_b','cb_n','gap'].includes(p.b)||p.b==='cb_d'&&p.v[1]>=80)B.push({a:p.s,b:p.s+p.v[0],H:p.v[1],D:p.v[2],o:p.o||0,p});if(p.b==='cb_c')B.push({a:p.s,b:p.s+p.v[0],H:p.v[1],D:60,o:0,p,c:1});if(p.b==='cb_p'&&p.v[0]<16&&p.v[2]>=45&&p.v[1]>=60&&p.v[1]<105)B.push({a:p.s,b:p.s+p.v[0],H:p.v[1],D:p.v[2],o:p.o||0,p})}
  if(w<4){const r=P.find(p=>p.b==='cb_c'&&L_(p.w)===w&&p.s<2);if(r)B.push({a:f.L-r.v[2],b:f.L-63,H:r.v[1],D:60,o:0,p:r,c:2})}
  B.sort((a,b)=>a.a-b.a);const runs=[];for(const q of B){const l=runs[runs.length-1];if(l&&q.a-l.b<1.6&&q.H===l.H&&Math.abs(q.o-l.o)<1){l.b=Math.max(l.b,q.b);l.D=Math.max(l.D,q.D);l.L.push(q)}else runs.push({a:q.a,b:q.b,H:q.H,D:q.D,o:q.o,L:[q]})}
  const solid=P.filter(p=>p.w===w&&!isW(p.b)&&!['cb_k','gap'].includes(p.b)&&p.v[1]>50);
  for(const r of runs){if(r.H>112||r.b-r.a<5)continue;const near=(x,sd)=>solid.some(p=>sd<0?Math.abs(p.s+p.v[0]-x)<4&&!r.L.some(q=>q.p===p):Math.abs(p.s-x)<4&&!r.L.some(q=>q.p===p))||w<4&&(sd<0?x<4:x>f.L-4)||r.L.some(q=>q.c===2)&&sd>0,ea=f.isl?1.5:near(r.a,-1)?0:1.5,eb=f.isl?1.5:near(r.b,1)?0:1.5,a=r.a-ea,b=r.b+eb,cuts=r.L.filter(q=>q.p.b==='cb_n').slice(0,2).map(q=>[Math.round(q.p.s+q.p.v[0]/2-(a+b)/2),Math.round(sinkW(q.p.v[4],q.p.v[0])),q.p.v[4]]),ov=f.isl&&!cuts.length?Math.max(0,r.o-(f.over>5?0:0)):0,ap=cuts.some(c=>c[2]===2);
   const back=f.isl?(cuts.length?r.o:0):r.o;D.push({b:'cb_w',v:[Math.round(b-a),4,Math.round(r.o-back+r.D+3),ap?2:St.te||0,...cuts.flatMap(c=>[c[0],c[1]]),...Array(4-2*cuts.length).fill(0)],w,s:a,o:back,y:r.H,auto:1});r.A=a;r.B=b}
  if(w>3||!St.sm)continue;
  const I=[...runs.filter(r=>r.H<=112&&r.H>=60).map(r=>[r.A,r.B,r.H+4]),...P.filter(p=>p.w===w&&p.b==='cb_r').map(p=>[p.s,p.s+p.v[0],p.v[1]])];if(!I.length)continue;const cut_=P.find(p=>p.b==='cb_c'&&L_(p.w)===w&&p.s<2);if(cut_)I.push([f.L-63,f.L,cut_.v[1]+4]);
  I.sort((a,b)=>a[0]-b[0]);const J=[];for(const q of I){const l=J[J.length-1];if(l&&q[0]-l[1]<2){l[1]=Math.max(l[1],q[1]);l[2]=Math.min(l[2],q[2])}else J.push([...q])}
  const O=P.filter(p=>p.w===w&&isW(p.b)&&p.b!=='cb_l');for(const[a,b,y]of J){const X=new Set([a,b]);for(const p of O)for(const x of[p.s,p.s+p.v[0]])if(x>a&&x<b)X.add(x);for(const h of f.holes)for(const x of[h.a-6,h.b+6])if(x>a&&x<b)X.add(x);if(St.sm===3)for(let i=0;i<f.top.length;i++){const x=i*f.L/(f.top.length-1);if(x>a&&x<b&&f.top[i]<Rm.H-2)X.add(x)}
   const xs=[...X].sort((p,q)=>p-q),S=[];for(let i=0;i<xs.length-1;i++){const p=xs[i],q=xs[i+1],m=(p+q)/2;if(q-p<1)continue;let t=St.sm===1?y+10:St.sm===2?UP:Rm.H-1;if(St.sm===3)for(let k=0;k<f.top.length;k++){const x=k*f.L/(f.top.length-1);if(x>p-f.L/24&&x<q+f.L/24)t=Math.min(t,f.top[k]-1)}const hd=O.find(z=>z.b==='cb_h'&&m>z.s&&m<z.s+z.v[0]);if(hd&&St.sm>1)t=hd.y+4;for(const z of O)if(z!==hd&&m>z.s&&m<z.s+z.v[0]&&z.y>y)t=Math.min(t,z.y);for(const h of f.holes)if(m>h.a-6&&m<h.b+6&&h.y1>y)t=Math.min(t,h.y0-6);t=Math.round(t);const l=S[S.length-1];if(l&&l.t===t)l.b=q;else S.push({a:p,b:q,t})}
   for(const s of S)if(s.t-y>=5&&s.b-s.a>=5)D.push({b:'cb_s',v:[Math.round(s.b-s.a),Math.round(s.t-y),1,St.st],w,s:s.a,o:0,y,auto:1})}}
 return D}

// ---- hand changes: put a piece where it was dropped and move its neighbors along. Returns an error word or nothing
function settle(Rm,P,p){const f=Rm.F[p.w],band=isW(p.b)?'w':'f',Y0=p.y,Y1=p.y+p.v[1];if(p.b==='cb_k'||p.b==='gap')return;const same=P.filter(q=>q!==p&&q.w===p.w&&q.b!=='cb_k'&&!(q.b==='cb_p'&&q.v[2]<8)&&hit(q.y,q.y+q.v[1],Y0,Y1)&&hit(q.o||0,(q.o||0)+q.v[2],p.o||0,(p.o||0)+p.v[2])),B=w=>blocked(Rm,p.w,Y0+(Y0?0:0),Y1,(p.o||0)+p.v[2]);
 const hi=f.isl?1e4:f.L,lo=f.isl?-1e4:0;p.s=cl(p.s,lo,hi-p.v[0]);
 // close to a neighbor, a corner or an edge: snap to it
 const E=[...(f.isl?[]:[0,f.L-p.v[0]]),...same.flatMap(q=>[q.s+q.v[0],q.s-p.v[0]]),...B().flatMap(([a,b])=>[Math.ceil(b),Math.floor(a-p.v[0])])];const sn=E.map(x=>[Math.abs(x-p.s),x]).sort((a,b)=>a[0]-b[0])[0];if(sn&&sn[0]<11)p.s=sn[1];p.s=Math.round(cl(p.s,lo,hi-p.v[0]));
 const old=same.map(q=>q.s),bk=()=>{same.forEach((q,i)=>q.s=old[i])},cp=p.s+p.v[0]/2;same.sort((a,b)=>a.s+a.v[0]/2-b.s-b.v[0]/2);old.length=0;same.forEach(q=>old.push(q.s));const L=same.filter(q=>q.s+q.v[0]/2<cp),R=same.filter(q=>q.s+q.v[0]/2>=cp);
 const push=()=>{let x=p.s;for(let i=L.length-1;i>=0;i--){const q=L[i];if(q.s+q.v[0]>x){q.s=x-q.v[0]}x=q.s}let y=p.s+p.v[0];for(const q of R){if(q.s<y)q.s=y;y=q.s+q.v[0]}return[L.length?Math.min(p.s,L[0].s):p.s,R.length?R[R.length-1].s+R[R.length-1].v[0]:p.s+p.v[0]]};
 let[a,b]=push();if(a<lo){p.s+=lo-a;bk();[a,b]=push();if(a<lo){for(const q of L)q.s-=0;}}if(b>hi){p.s-=b-hi;bk();[a,b]=push()}
 if(a<lo-1||b>hi+1){bk();return'full'}
 const bl=B();for(const q of[p,...same]){if(q!==p&&old[same.indexOf(q)]===q.s)continue;if(bl.some(([c,d])=>hit(q.s,q.s+q.v[0],c+1,d-1))){bk();return'blocked'}}
 if(same.some(q=>q.b==='cb_c'&&q.s>1&&!f.isl)){bk();return'corner'}}
const cl=(v,a,b)=>Math.max(a,Math.min(b,v));
// is there somewhere on this wall for a new piece? the nearest place to s
function spot(Rm,P,b,v,w,y,s){const f=Rm.F[w];if(!f||!f.ok)return null;let I=f.isl?[[0,f.L]]:free(Rm,w,y,y+v[1],v[2]);for(const q of P)if(q.w===w&&q.b!=='cb_k'&&hit(q.y,q.y+q.v[1],y,y+v[1])&&hit(q.o||0,(q.o||0)+q.v[2],0,v[2]))I=cut(I,q.s,q.s+q.v[0]);if(!f.isl){const c=P.find(p=>(p.b==='cb_c'||p.b==='cb_e')&&L_(p.w)===w&&hit(p.y,p.y+p.v[1],y,y+v[1]));if(c)I=cut(I,f.L-c.v[2],f.L);for(const p of P)if(p.w<4&&p.w!==w&&!['cb_c','cb_e'].includes(p.b)&&hit(p.y,p.y+p.v[1],y,y+v[1])){if(L_(w)===p.w&&p.s+p.v[0]>Rm.F[p.w].L-v[2])I=cut(I,0,p.v[2]+(p.o||0)+2);if(R_(w)===p.w&&p.s<v[2])I=cut(I,f.L-p.v[2]-2,f.L)}}
 let best=null;for(const[a,c]of I){if(c-a<v[0]-.6)continue;const x=cl(s-v[0]/2,a,c-v[0]),d=Math.abs(x-s+v[0]/2);if(!best||d<best.d)best={d,s:x-a<12?a:c-v[0]-x<12?c-v[0]:x}}return best&&Math.round(best.s)}
return{room,foot,over,toWall,blocked,free,ideas,derive,settle,spot,L_,R_,share,mk,isW,TOP,UP,BH,doorsteps,island}})();
