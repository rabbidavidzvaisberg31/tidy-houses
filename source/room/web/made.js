// Made-to-measure pieces. A piece whose name ends in ~240x260x35x7 (width, height, depth in cm, rows of shelves) is built here instead of being
// fetched; one that ends in ~h250 is an ordinary piece from the menu stretched to that height, its foot and its top kept as they are.
const MADE=(()=>{
 const K={mk_bk:{d:[180,240,32],n:'Made-to-measure bookcase',m:'white'},mk_sh:{d:[180,220,36],n:'Made-to-measure open shelves',m:'oak'},mk_pp:{d:[180,220,34],n:'Made-to-measure pipe shelves',m:'walnut'},mk_cb:{d:[190,190,36],n:'Made-to-measure cube wall',m:'white'},mk_cl:{d:[240,240,55],n:'Made-to-measure closet',m:'white'},mk_cp:{d:[180,240,45],n:'Made-to-measure cupboards',m:'white'},mk_fl:{d:[120,4,24],n:'Made-to-measure wall shelf',m:'oak',k:'w'}};
for(const[i,[n,m,d]]of Object.entries(DRAPE.K))K[i]={d,n,m,k:'w',dr:1};
 const LIM={w:[30,1200],h:[30,900],d:[15,90]},base=id=>String(id).split('~')[0],var_=id=>String(id).split('~')[1];
 const rows=(b,h)=>DRAPE.of(b)?DRAPE.K[b][2][3]:b==='mk_cb'?Math.max(1,Math.round(h/38)):b==='mk_cl'?2:Math.max(1,Math.round((h-12)/36));
 function dims(id){const b=base(id),q=var_(id),k=K[b];const v=q?q.split('x').map(Number):[...k.d];const d={w:v[0],h:v[1],d:v[2],n:v[3]||rows(b,v[1])};return d}
 const name=(b,d)=>`${b}~${d.w}x${d.h}x${d.d}x${d.n}`;
 function build(id){
  const b=base(id),q=dims(id),W=q.w/100,H=q.h/100,D=q.d/100,M={},lv=[],pg=[];const k=K[b],main=k.m;
  const part=m=>M[m]=M[m]||{P:[],N:[],U:[],C:[],I:[]};
  // a flat piece from corner o along u and v, split up so that the shade in the corners can fade; g: which way the grain runs
  function face(m,o,u,v,occ,g=0,nu=1,nv=1){const p=part(m),s=p.P.length/3,L=a=>Math.hypot(...a),lu=L(u),lvv=L(v),n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],ln=L(n)||1,off=[(o[0]*3.7+o[1]*2.3+o[2])%1,(o[1]*1.9+o[2]*3.1+o[0])%1];
   for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const a=i/nu,c=j/nv;p.P.push(o[0]+u[0]*a+v[0]*c,o[1]+u[1]*a+v[1]*c,o[2]+u[2]*a+v[2]*c);p.N.push(n[0]/ln,n[1]/ln,n[2]/ln);const x=a*lu+off[0],y=c*lvv+off[1];g?p.U.push(y,x):p.U.push(x,y);p.C.push(1,1,1,typeof occ==='function'?occ(a*lu,c*lvv,lu,lvv):occ)}
   for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a=s+j*(nu+1)+i,c=a+nu+1;p.I.push(a,c,a+1,a+1,c,c+1)}}
  // a board from corner to corner; o: shade of [left,right,under,top,back,front]
  function box(m,x0,y0,z0,x1,y1,z1,o=[.8,.8,.7,.95,.7,.97],seg=1){const X=x1-x0,Y=y1-y0,Z=z1-z0,long=X>=Y&&X>=Z?0:Y>=Z?1:2,nx=seg&&X>.5?Math.min(24,Math.ceil(X/.3)):1,ny=seg&&Y>.5?Math.min(16,Math.ceil(Y/.3)):1,nz=seg>1?3:1;
   face(m,[x0,y0,z0],[0,0,Z],[0,Y,0],o[0],long===1,nz,ny);face(m,[x1,y0,z1],[0,0,-Z],[0,Y,0],o[1],long===1,nz,ny);
   face(m,[x0,y0,z0],[X,0,0],[0,0,Z],o[2],long===2,nx,nz);face(m,[x0,y1,z1],[X,0,0],[0,0,-Z],o[3],long===2,nx,nz);
   face(m,[x1,y0,z0],[-X,0,0],[0,Y,0],o[4],long===1,nx,ny);face(m,[x0,y0,z1],[X,0,0],[0,Y,0],o[5],long===1,nx,ny)}
  const cl=(v,a,c)=>Math.max(a,Math.min(c,v)),E=(d,r)=>1-Math.exp(-Math.max(d,0)/r);
  const shelfTop=(hh)=>(x,y)=>cl(.42+.55*E(D-y,.16)*1.0,.38,.95)*(hh<.25?.88:1);   // y runs from the front edge to the back
  function level(y,h,x0,x1,z0,z1,holes=[]){const s=Math.max(.02,Math.max(W,D)/90),nx=Math.max(1,Math.ceil(W/s)),nz=Math.max(1,Math.ceil(D/s)),lx=-W/2,lz=k.k==='w'?0:-D/2,c=new Uint8Array(nx*nz).fill(255);let old=lv.find(l=>Math.abs(l.y-y)<.004);if(!old)lv.push(old={y,h,x:lx,z:lz,s,nx,nz,c});old.h=Math.min(old.h,h);
   for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const X=lx+(i+.5)*s,Z=lz+(j+.5)*s;if(X>x0&&X<x1&&Z>z0&&Z<z1&&!holes.some(o=>X>o[0]&&X<o[1]))old.c[j*nx+i]=0}}
  const zb=-D/2,zf=D/2;
  // boards between two uprights, standing at the heights in ys, with a back panel or none
  function bay(m,x0,x1,ys,top,t,back,zb_=zb,zf_=zf-.004){
   if(back)for(let i=0;i<ys.length;i++){const a=ys[i],c=i+1<ys.length?ys[i+1]-t:top;face(m,[x0,a,zb_+.008],[x1-x0,0,0],[0,c-a,0],(x,y,w,h)=>cl(.30+.62*Math.min(E(x,.10),E(w-x,.10),E(y,.09),E(h-y,.14)),.28,.92),1,4,4)}
   ys.forEach((y,i)=>{const h=(i+1<ys.length?ys[i+1]-t:top)-y;box(m,x0,y-t,zb_+.008,x1,y,zf_,[.6,.6,.5,shelfTop(h),.6,.96],2);level(y,h,x0,x1,zb_+.008,zf_)})}
  const split=(x0,x1,mx)=>{const n=Math.max(1,Math.ceil((x1-x0)/mx-.02));return Array.from({length:n+1},(_,i)=>x0+(x1-x0)*i/n)};
  const side=(z)=>(x,y,w,h)=>.62+.34*cl(x/w,0,1);
  if(k.dr)Object.assign(M,DRAPE.build(b,W,H,q.n));
  else if(b==='mk_bk'||b==='mk_cp'){
   const t=.022,pl=Math.min(.085,H*.12),cr=H>.9?.075:.025,x0=-W/2+.012,x1=W/2-.012,xs=split(x0,x1,b==='mk_cp'?.62:.92),top=H-cr;
   for(const x of xs){const a=x===xs[0]?x:x===xs[xs.length-1]?x-t:x-t/2;box(main,a,0,zb,a+t,top,zf-.012,[x===xs[0]?.85:.62,x===xs[xs.length-1]?.85:.62,.4,.6,.6,.96],2)}
   box(main,x0,0,zb+.02,x1,pl,zf-.03,[.6,.6,.3,.5,.5,.72]);box(main,x0,top-t,zb,x1,top,zf-.012,[.7,.7,.45,.6,.6,.95]);
   // the crown: three steps out, like a simple molding
   [[.0,.35,.004],[.35,.72,.010],[.72,1,.012]].forEach(([p,r,o],i)=>{const e=o*(i+1)/2;box(main,x0-Math.min(e,.012),top+cr*p,zb,x1+Math.min(e,.012),top+cr*r,zf-.014+Math.min(e,.012)+.0,[.85,.85,.6,.96,.6,.93-.05*(2-i)])});
   level(H,3,x0,x1,zb,zf);
   const n=q.n,y0=pl+t,ih=top-t-y0;
   for(let i=0;i<xs.length-1;i++){const a=xs[i]+(i?t/2:t),c=xs[i+1]-(i<xs.length-2?t/2:t);
    if(b==='mk_bk'){bay(main,a,c,Array.from({length:n},(_,j)=>y0+ih*j/n),top-t,t,true,zb,zf-.016);const f=.03;box(main,a-t/2-.006,0,zf-.014,a+.008,top,zf-.002,[.8,.8,.5,.6,.5,.98]);box(main,c-.008,0,zf-.014,c+t/2+.006,top,zf-.002,[.8,.8,.5,.6,.5,.98]);box(main,a,top-t-.028,zf-.015,c,top,zf-.003,[.8,.8,.45,.6,.5,.98]);box(main,a,0,zf-.015,c,pl+t,zf-.003,[.8,.8,.45,.9,.5,.96])}
    else{const hs=H>1.55?[[pl+.006,.84],[.85,top-.008]]:[[pl+.006,top-.008]];if(H>3)hs.splice(1,1,[.85,2.2],[2.21,top-.008]);const g=.003;
     for(const[ya,yb]of hs){const xa=a-t/2+g,xb=c+t/2-g,r=.058,z=zf-.012,F=[.8,.8,.7,.9,.5,.97];box(main,xa,ya,z,xa+r,yb,zf+.0,F);box(main,xb-r,ya,z,xb,yb,zf,F);box(main,xa+r,ya,z,xb-r,ya+r,zf,F);box(main,xa+r,yb-r,z,xb-r,yb,zf,F);face(main,[xa+r,ya+r,zf-.009],[xb-xa-2*r,0,0],[0,yb-ya-2*r,0],(x,y,w,h)=>cl(.62+.34*Math.min(E(x,.02),E(w-x,.02),E(y,.02),E(h-y,.02)),.6,.95),1,6,8);
      const kx=i%2?xa+r/2:xb-r/2,ky=yb<.9?yb-.10:ya+.12;knob(kx,ky,zf)}}}
  }else if(b==='mk_sh'||b==='mk_pp'){
   const pp=b==='mk_pp',t=pp?.034:.026,ps=pp?.024:.036,post=pp?'black':main,xs=split(-W/2,W/2,pp?1.15:.98),n=q.n,ys=[];for(let j=0;j<n;j++)ys.push(n===1?H-.0:(pp?.16:.10)+(H-(pp?.16:.10)-(pp?.10:.0))*j/(n-1));if(!pp)ys[ys.length-1]=H;
   xs.forEach((x,i)=>{const a=cl(x-ps/2,-W/2,W/2-ps);for(const z of[zb,zf-ps])pp?pipe(a+ps/2,z+ps/2,0,H,ps/2):box(post,a,0,z,a+ps,H,z+ps,[.85,.85,.4,.95,.7,.96])});
   ys.forEach((y,i)=>{const h=i+1<n?ys[i+1]-t-y:3;box(main,-W/2+(pp?0:.004),y-t,zb+.003,W/2-(pp?0:.004),y,zf-.003,[.85,.85,.55,i+1<n?((x,yy)=>.72+.22*E(D-yy,.2)):.97,.7,.97],2);level(y,h,-W/2,W/2,zb,zf,i+1<n||pp?xs.map(x=>[cl(x-ps/2,-W/2,W/2-ps)-.002,cl(x-ps/2,-W/2,W/2-ps)+ps+.002]):[]);
    if(pp)for(const x of xs){const a=cl(x,-W/2+ps/2,W/2-ps/2);box('black',a-.008,y-t-.016,zb+ps/2,a+.008,y-t,zf-ps/2,[.8,.8,.7,.5,.5,.8],0)}});
  }else if(b==='mk_cb'){
   const t=.028,nx=Math.max(1,Math.round(W/.38)),ny=q.n,cw=(W-t)/nx,ch=(H-t)/ny;for(let i=0;i<=nx;i++){const x=-W/2+i*cw;box(main,x,0,zb,x+t,H,zf,[i?.66:.88,i<nx?.66:.88,.4,.95,.7,.97],2)}
   for(let j=0;j<=ny;j++)for(let i=0;i<nx;i++){const x=-W/2+i*cw+t,y=j*ch;box(main,x,y,zb,x+cw-t,y+t,zf,[.5,.5,.5,j<ny?((a,d)=>.55+.38*E(D-d,.2)):.97,.7,.97],2)}
   for(let j=0;j<=ny;j++)level(j*ch+t,j<ny?ch-t:3,-W/2,W/2,zb,zf,j<ny?Array.from({length:nx+1},(_,i)=>[-W/2+i*cw-.002,-W/2+i*cw+t+.002]):[]);
  }else if(b==='mk_fl'){const y=H/2;box(main,-W/2,-y,0,W/2,y,D,[.85,.85,.7,(a,d)=>.6+.36*E(D-d,.12),.5,.97],2);level(y,3,-W/2,W/2,0,D)}
  else if(b==='mk_cl'){   // hanging space, drawers and shelves by turns
   const t=.02,xs=split(-W/2,W/2-t,1.0),top=H-.03;xs.forEach((x,i)=>box(main,x,0,zb,x+t,H,zf,[i?.62:.86,i<xs.length-1?.62:.86,.4,.95,.7,.97],2));
   for(let i=0;i<xs.length-1;i++){const a=xs[i]+t,c=xs[i+1],kind=xs.length===2?0:i%3===1?1:i%3===2?2:0,up=H>2.5?Array.from({length:Math.floor((H-2.12)/.40)},(_,j)=>2.12+(H-2.12)*j/Math.floor((H-2.12)/.40)):H>2.18?[2.08]:[Math.max(.4,H-.02)],ys=[.09];const lim=up[0];
    box(main,a,0,zb+.03,c,.07,zf-.05,[.5,.5,.3,.4,.4,.65]);
    const rod=y=>{cyl(a,c,y,0,.0125);for(let x=a+.06;x<c-.04;x+=.065)pg.push(x,y+.0125,0)};
    if(kind===0&&lim>1.75){rod(Math.min(lim-.10,1.92));}
    else if(kind===2&&lim>1.95){rod(lim-.10);rod(.98);ys.push(1.05)}
    else if(kind===0){rod(Math.max(.3,lim-.10))}
    else{const nd=lim>1.5?4:2,dh=.19;for(let j=0;j<nd;j++){const y=.095+j*dh;box(main,a+.002,y,zf-.02,c-.002,y+dh-.005,zf-.002,[.8,.8,.7,.8,.5,.96]);box('brass',(a+c)/2-.06,y+dh*.55,zf-.002,(a+c)/2+.06,y+dh*.55+.010,zf+.0,[.8,.8,.8,.9,.7,.95],0)}const y1=.095+nd*dh+.018,m=Math.max(1,Math.round((lim-y1)/.34));for(let j=0;j<m;j++)ys.push(y1+(lim-y1)*j/m)}
    bay(main,a,c,[...ys.sort((p,r)=>p-r),...up.filter(y=>y>ys[ys.length-1]+.05)],H,t,true,zb,zf-.01)}
   box(main,-W/2,H-.022,zb,W/2,H,zf,[.86,.86,.45,.96,.7,.97],2);level(H,3,-W/2,W/2,zb,zf)
  }
  function ring(x,y,z,ax,r,L,m,o=.9,n=12,cap=1){const p=part(m);let s=p.P.length/3;for(let e=0;e<2;e++)for(let i=0;i<=n;i++){const a=i/n*Math.PI*2,c=Math.cos(a),q=Math.sin(a),v=ax===0?[x+e*L,y+r*c,z+r*q]:ax===1?[x+r*q,y+e*L,z+r*c]:[x+r*c,y+r*q,z+e*L],nn=ax===0?[0,c,q]:ax===1?[q,0,c]:[c,q,0];p.P.push(...v);p.N.push(...nn);p.U.push(i/n*r*6,e*L);p.C.push(1,1,1,o)}
   for(let i=0;i<n;i++)p.I.push(s+i,s+i+n+1,s+i+1,s+i+1,s+i+n+1,s+i+n+2);
   if(cap){s=p.P.length/3;const v=ax===0?[x+L,y,z]:ax===1?[x,y+L,z]:[x,y,z+L],nn=[+(ax===0),+(ax===1),+(ax===2)];p.P.push(...v);p.N.push(...nn);p.U.push(0,0);p.C.push(1,1,1,o);for(let i=0;i<=n;i++){const a=i/n*Math.PI*2,c=Math.cos(a)*r,q=Math.sin(a)*r;p.P.push(...(ax===0?[v[0],y+c,z+q]:ax===1?[x+q,v[1],z+c]:[x+c,y+q,v[2]]));p.N.push(...nn);p.U.push(c,q);p.C.push(1,1,1,o)}for(let i=1;i<=n;i++)p.I.push(s,s+i+1,s+i)}}
  function pipe(x,z,y0,y1,r){ring(x,y0,z,1,r,y1-y0,'black',.85,12);ring(x,y0,z,1,r*2.1,.008,'black',.6,16)}
  function cyl(x0,x1,y,z,r){ring(x0,y,z,0,r,x1-x0,'steel',.8,12,0)}
  function knob(x,y,z){ring(x,y,z,2,.005,.012,'brass',.7,8,0);ring(x,y,z+.012,2,.013,.010,'brass',.95,14)}
  const lo=k.k==='w'?[-W/2,-H/2,0]:[-W/2,0,-D/2];if(b==='mk_cp')lo[2]=-D/2;
  let mn=[9e9,9e9,9e9],mxx=[-9e9,-9e9,-9e9];const parts=Object.entries(M).map(([m,p])=>{for(let i=0;i<p.P.length;i++){const a=i%3;mn[a]=Math.min(mn[a],p.P[i]);mxx[a]=Math.max(mxx[a],p.P[i])}return{m,P:new Float32Array(p.P),N:new Float32Array(p.N),U:new Float32Array(p.U.map((v,i)=>v)),C:new Float32Array(p.C),I:new Uint32Array(p.I)}});
  // the soft shade on the floor under it
  let sh=null,shw=null;if(k.k!=='w'){const pad=.35;shw=[-W/2-pad,-D/2-pad,W+2*pad,D+2*pad];sh=new Uint8Array(48*48);for(let j=0;j<48;j++)for(let i=0;i<48;i++){const x=Math.abs(shw[0]+(i+.5)/48*shw[2])-W/2,z=Math.abs(shw[1]+(j+.5)/48*shw[3])-D/2,d=Math.hypot(Math.max(x,0),Math.max(z,0)),o=x<0&&z<0?.12:1-.62*Math.exp(-d/.10)*Math.min(1,Math.max(0,(pad-d)/pad)*1.6);sh[j*48+i]=Math.round(255*Math.min(1,o))}}
  lv.sort((p,r)=>p.y-r.y);return{parts,levels:lv,lo:mn,sp:mxx.map((v,i)=>v-mn[i]),shw,sh,shr:48,pg:pg.length?pg:null}}
 // an ordinary piece made taller or shorter: only the part between its foot and its top gives
 function stretch(h,raw,H,mask){const y0=h.lo[1],h0=h.sp[1],e=Math.min(.16*h0,.20),mid=h0-2*e,k=Math.max((H-2*e)/mid,.2),f=y=>{y-=y0;return y0+(y<e?y:y<h0-e?e+(y-e)*k:H-(h0-y))};
  for(const p of raw){for(let i=1;i<p.P.length;i+=3)p.P[i]=f(p.P[i])}
  const real=h.levels.map(l=>l.h<2);for(const l of h.levels){const t=f(l.y+l.h);l.y=f(l.y);l.h=Math.max(.02,Math.min(3,t-l.y))}h.sp=[h.sp[0],H,h.sp[2]];
  // a bookcase grown much taller gets more shelves, each like the one below it
  const m=(h.parts.filter(p=>/^(white|oak|walnut|black|enamel|gloss|darkpl|cherry|ebony|greywash|bamboo)$/.test(p.m)).sort((p,q)=>q.i-p.i)[0]||{}).m,L=h.levels.filter((l,i)=>real[i]&&l.h>.62&&l.h<2.9),t=.02,out={P:[],N:[],U:[],C:[],I:[]};if(!m||h.levels.length<4)return null;
  for(const l of L){const c=mask(l),runs=[];let z0=9e9,z1=-1;const col=[];for(let i=0;i<l.nx;i++){let k=0;for(let j=0;j<l.nz;j++)if(c[j*l.nx+i]<8){k++;z0=Math.min(z0,j);z1=Math.max(z1,j)}col.push(k>l.nz*.5)}
   for(let i=0;i<l.nx;i++)if(col[i]&&!col[i-1]){let j=i;while(col[j+1])j++;if((j-i)*l.s>.15)runs.push([l.x+i*l.s-.006,l.x+(j+1)*l.s+.006])}
   if(!runs.length)continue;const n=Math.round(l.h/.38),g=l.h/n,za=l.z+z0*l.s,zb=Math.min(l.z+(z1+1)*l.s,h.lo[2]+h.sp[2]-.004);
   for(let i=1;i<n;i++){const y=l.y+i*g;for(const[a,b]of runs)plank(out,a,y-t,za,b,y,zb);h.levels.push({...l,y,h:g-t,c:c.slice()})}l.h=g-t}
  h.levels.sort((p,q)=>p.y-q.y);return out.I.length?{m,P:new Float32Array(out.P),N:new Float32Array(out.N),U:new Float32Array(out.U),C:new Float32Array(out.C),I:new Uint32Array(out.I)}:null}
 function plank(p,x0,y0,z0,x1,y1,z1){const f=(o,u,v,n,cs)=>{const s=p.P.length/3,lu=Math.hypot(...u),lv=Math.hypot(...v);[[0,0],[1,0],[1,1],[0,1]].forEach(([a,b],i)=>{p.P.push(o[0]+u[0]*a+v[0]*b,o[1]+u[1]*a+v[1]*b,o[2]+u[2]*a+v[2]*b);p.N.push(...n);p.U.push(a*lu+y0,b*lv+y0*3);p.C.push(1,1,1,cs[i])});p.I.push(s,s+2,s+1,s,s+3,s+2)};const X=x1-x0,Y=y1-y0,Z=z1-z0;
  f([x0,y1,z1],[X,0,0],[0,0,-Z],[0,1,0],[.85,.85,.5,.5]);f([x0,y0,z0],[X,0,0],[0,0,Z],[0,-1,0],[.4,.4,.6,.6]);f([x0,y0,z1],[X,0,0],[0,Y,0],[0,0,1],[.94,.94,.94,.94])}
 const can=c=>c&&c.k==='f'&&(c.g==='Storage'||c.g==='Organizers')&&c.s[1]>=.9&&!c.l&&!c.hs&&!c.pg&&!['firepl','rail','wardr','closet','trcan'].includes(c.id);
 function def(t,id){const b=base(id),q=var_(id),c=t[b];if(!c||!q)return;const s=K[b]?(d=>[d.w/100,d.h/100,d.d/100])(dims(id)):[c.s[0],+q.slice(1)/100,c.s[2]];return{...c,id,s,h:1,zs:undefined}}
 return{K,LIM,base,dims,name,rows,build,stretch,can,def,drape:id=>!!(K[base(id)]||{}).dr,of:id=>!!K[base(id)]}})();
