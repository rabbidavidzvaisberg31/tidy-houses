/* keyboard, mouse and trackpad. Keys are remembered by where they sit on the keyboard, except together with Cmd or Ctrl, where the letter counts */
window.Keys=(()=>{
const MAC=/Mac|iP(hone|ad|od)/.test(navigator.platform||''),$=i=>document.getElementById(i);
// name, what it does, its keys to begin with
const A=[['Moving'],
['fwd','Walk forward',['KeyW','ArrowUp']],['back','Walk backward',['KeyS','ArrowDown']],['left','Step to the left',['KeyA']],['right','Step to the right',['KeyD']],
['tl','Turn left',['ArrowLeft']],['tr','Turn right',['ArrowRight']],['up','Look up',['PageUp']],['dn','Look down',['PageDown']],['run','Go faster (hold)',['ShiftLeft','ShiftRight']],
['jump','Jump',['Space']],['low','Crouch',['KeyC']],['sit','Sit down or stand up',['KeyE']],
['Getting around'],
['view','Walk, or look from above',['KeyV']],['places','Places',['KeyM']],['menu','Menu',['KeyQ']],['deco','Decorate, or stop',['KeyF']],['lights','Lights in this room',['KeyL']],['photo','Take a photo',['KeyP']],
['zin','Zoom in',['Equal','Mod+Equal']],['zout','Zoom out',['Minus','Mod+Minus']],
['Decorating'],
['undo','Undo',['Mod+KeyZ']],['redo','Redo',['Mod+Shift+KeyZ','Mod+KeyY']],['cut','Cut',['Mod+KeyX']],['copy','Copy',['Mod+KeyC']],['paste','Paste',['Mod+KeyV']],['dup','Make another',['Mod+KeyD']],['del','Take it away',['Backspace','Delete']],
['rl','Turn the piece left',['BracketLeft']],['rr','Turn the piece right',['BracketRight']],['find','Search the things',['Mod+KeyF']],
['Game'],
['set','Settings',['Mod+Comma']],['help','Help',['Mod+Shift+Slash','Mod+Slash']],['mute','Sound on or off',['Mod+Shift+KeyM']],['save','Save',['Mod+KeyS']]];
const ACT=A.filter(a=>a[2]),MOVE=new Set(['fwd','back','left','right','tl','tr','up','dn','run']);
// these belong to the browser or the computer
const TAKEN=/^(Mod\+(Key[WQTNRHLO]|Tab|Space|Digit\d)|Mod\+Shift\+Key[TNWQR]|Alt\+(F4|Tab)|F5|F11|F12|Tab|Escape|Enter)$/;
let D,map={},by={},hold=new Set(),on=false,wait=null,last=['',0],O={steer:true,speed:1,flip:false,zoom:false};
const load=()=>{const s=D.store.get('house.keys')||{};map={};for(const[a,,k]of ACT)map[a]=[...(s[a]||k)];Object.assign(O,D.store.get('house.mouse')||{});index()},index=()=>{by={};for(const a in map)for(const k of map[a])if(k)by[k]=a},
 keep=()=>{const s={};for(const[a,,k]of ACT)if(JSON.stringify(map[a])!==JSON.stringify(k))s[a]=map[a];D.store.set('house.keys',s);index()};
// one press, written down
const mod=e=>MAC?e.metaKey:e.ctrlKey,name=e=>{let c=e.code;const m=mod(e);if(m&&/^[a-z]$/i.test(e.key))c='Key'+e.key.toUpperCase();return(m?'Mod+':'')+(MAC&&e.ctrlKey?'Ctrl+':'')+(e.altKey?'Alt+':'')+(e.shiftKey&&!/^Shift/.test(c)?'Shift+':'')+c},
 SAY={Mod:MAC?'⌘':'Ctrl',Ctrl:'⌃',Alt:MAC?'⌥':'Alt',Shift:MAC?'⇧':'Shift',ArrowUp:'↑',ArrowDown:'↓',ArrowLeft:'←',ArrowRight:'→',Space:'Space',Backspace:MAC?'⌫':'Backspace',Delete:MAC?'⌦':'Delete',ShiftLeft:MAC?'⇧':'Left Shift',ShiftRight:MAC?'Right ⇧':'Right Shift',ControlLeft:'Left Ctrl',ControlRight:'Right Ctrl',AltLeft:'Left Alt',AltRight:'Right Alt',BracketLeft:'[',BracketRight:']',Comma:',',Period:'.',Slash:'/',Backslash:'\\',Semicolon:';',Quote:'’',Backquote:'`',Minus:'-',Equal:'=',PageUp:'Page Up',PageDown:'Page Down'},
 say=k=>k.split('+').map(p=>SAY[p]||p.replace(/^(Key|Digit)/,'').replace(/^Numpad/,'Number pad ')).join(MAC?' ':' + ');
// where are we
const typing=e=>{const t=e&&e.target&&e.target.closest?e.target:document.activeElement;return!!t&&(/^(TEXTAREA|SELECT)$/.test(t.tagName)||t.tagName==='INPUT'&&!/range|checkbox|radio|button/.test(t.type)||t.isContentEditable)},
 panel=()=>document.querySelector('.panel:not([hidden]),#lkw:not([hidden])'),walking=()=>D.mode()==='walk';
/* ---- moving ---- */
let nud=0,nudT=0,edge=0,pad=null,sent='';
const sum=()=>{const h=a=>hold.has(a)?1:0;return{f:h('back')-h('fwd')||nud,s:h('right')-h('left'),t:h('tr')-h('tl')||edge*.7,v:h('dn')-h('up')}},
 tell=()=>{const q=sum(),run=hold.has('run');let d;
  if(pad){d=pad.d();if(!D.driving()){if(pad.mouse&&walking()){d.t=Math.max(-1,Math.min(1,d.x+q.t));d.x=0}else d.t=q.t;d.v=q.v;d.s=q.s;if(run)d.run=1}}
  else if(D.driving())d={x:Math.max(-1,Math.min(1,q.s+q.t)),y:0,g:-q.f};
  else if(walking())d={x:0,y:q.f,t:q.t,v:q.v,s:q.s,...(run?{run:1}:{})};
  else d={x:q.s,y:q.f,t:q.t};
  const j=JSON.stringify(d);if(j===sent&&!pad)return;sent=j;D.send('stick',d)},
 drop=()=>{if(!hold.size&&!edge&&!nud)return;hold.clear();edge=0;nud=0;far=0;tell()},
 nudge=(y,ms)=>{nud=y;tell();clearTimeout(nudT);nudT=setTimeout(()=>{nud=0;tell()},ms)};
/* ---- looking: the mouse steers while a walking key is down ---- */
let far=0,px=null,seen=false,wseen=false;
const going=()=>['fwd','back','left','right','tl','tr'].some(a=>hold.has(a)),
 steer=(x,y,dx,dy)=>{if(!O.steer||!walking()||D.driving()||!going()||panel()){far=0;if(edge){edge=0;tell()}return}
  far+=Math.hypot(dx,dy);if(far<4)return;D.send('gaze',{x:-dx*.85*O.speed,y:-dy*.5*O.speed});
  const w=innerWidth,was=edge;edge=x<=5&&dx<=0?-1:x>=w-6&&dx>=0?1:x>12&&x<w-13?0:edge;if(edge!==was)tell()},
 over=(x,y)=>{const t=document.elementFromPoint(x,y);return!!t&&t.id==='canvas'},
 pinch=k=>{if(walking())nudge(k<1?-1:1,170);else D.send('zoomby',{k})};
// two fingers on a trackpad, or the wheel of a mouse
let wt=0,pads=false;
const wheel=(dx,dy,tp,pin)=>{if(pin)return pinch(Math.exp(Math.max(-40,Math.min(40,dy))*.011));
  if(tp&&!O.zoom){const s=(O.flip?1:-1)*O.speed*.8;return D.send('gaze',{x:dx*s,y:dy*s})}
  if(walking())nudge(dy<0?-1:1,230);else D.send('zoomby',{k:Math.exp(Math.max(-120,Math.min(120,dy))*.0009)})};
const listen=()=>{
 addEventListener('wheel',e=>{if(e.target.id!=='canvas')return;wseen=true;e.preventDefault();e.stopImmediatePropagation();const u=e.deltaMode===1?20:1;
  if(e.timeStamp-wt>220)pads=e.deltaMode===0&&(Math.abs(e.deltaX)>0||Math.abs(e.deltaY)<40||e.wheelDeltaY===-3*e.deltaY)&&!(Math.abs(e.deltaY)%4.000244140625<1e-6&&!e.deltaX);else if(e.deltaX&&e.deltaMode===0&&!e.shiftKey)pads=true;wt=e.timeStamp;
  wheel(e.deltaX*u,e.deltaY*u,pads,e.ctrlKey)},{capture:true,passive:false});
 let gs=1,tc=0;for(const t of['touchstart','touchend','touchcancel'])addEventListener(t,e=>{tc=e.touches.length},{capture:true,passive:true});addEventListener('gesturestart',e=>{gs=1},true);addEventListener('gesturechange',e=>{if(e.target.id!=='canvas'||tc)return;wseen=true;const k=gs/e.scale;gs=e.scale;if(Math.abs(k-1)>.002)pinch(k)},true);
 addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;if(!e.buttons)seen=true;const d=px?[e.clientX-px[0],e.clientY-px[1]]:[0,0];px=[e.clientX,e.clientY];
  if(e.buttons&2){if(e.target.id==='canvas'||rb)D.send('gaze',{x:d[0],y:d[1]});return}if(!e.buttons)steer(e.clientX,e.clientY,d[0],d[1])},true);
 let rb=false;addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'&&e.button===2&&e.target.id==='canvas')rb=true},true);addEventListener('pointerup',e=>{if(e.button===2)rb=false},true);
 document.documentElement.addEventListener('mouseleave',e=>{if(far>=4&&going()&&O.steer&&walking()&&!D.driving()){const x=e.clientX,w=innerWidth;if(x<=2||x>=w-3){edge=x<=2?-1:1;tell()}}px=null});
 addEventListener('keydown',down,true);addEventListener('keyup',e=>{if(/^(Meta|OS)/.test(e.code))return drop();let hit=false;for(const k of[e.code,'Shift+'+e.code]){const a=by[k];if(MOVE.has(a)&&!map[a].some(b=>b!==k&&b!==e.code&&held.has(b)))hit=hold.delete(a)||hit}held.delete(e.code);if(hit){if(!going()){far=0;edge=0}tell()}},true);
 addEventListener('blur',()=>{held.clear();drop()});document.addEventListener('visibilitychange',()=>{held.clear();drop()})};
const held=new Set();
/* ---- keys ---- */
const down=e=>{if(wait)return catchKey(e);if(typing(e))return;if(/^(Meta|OS)/.test(e.code))return drop();
 const k=name(e);if(k==='Mod+KeyA'&&!by[k])return e.preventDefault();let a=by[k];if(!a&&!mod(e)&&!e.altKey&&e.shiftKey)a=MOVE.has(by[e.code])?by[e.code]:a;if(!a)return;
 if(MOVE.has(a)){
  if(panel()||e.target.type==='range')return;
  const arrow=/^Arrow/.test(e.code);
  if(arrow&&D.picked()&&D.mode()!=='walk'){e.preventDefault();e.stopPropagation();const s=e.shiftKey?.25:.05;return D.send('nudge',{x:{ArrowLeft:-s,ArrowRight:s}[e.code]||0,y:{ArrowUp:-s,ArrowDown:s}[e.code]||0})}
  if(!walking()&&!D.above())return;
  e.preventDefault();e.stopPropagation();held.add(e.code);if(!hold.has(a)){if(!going()){far=0;edge=0}hold.add(a);tell()}return}
 if(k==='Space'&&e.target.tagName==='BUTTON')return;
 const open=panel();if(open&&!/^(places|menu|set|help|mute|save)$/.test(a))return;
 if(!can(a)&&!/^Mod/.test(k))return;e.preventDefault();e.stopPropagation();if(e.repeat&&!/^(undo|redo|zin|zout|rl|rr)$/.test(a))return;if(last[0]==='p'+k&&performance.now()-last[1]<90)return;last=['k'+k,performance.now()];run(a)};
const can=a=>/^(cut|copy|paste|dup|del|rl|rr)$/.test(a)?D.editing()&&(a==='paste'||D.picked()):/^(jump|low|sit)$/.test(a)?walking()&&!D.driving():a==='lights'?D.inside():true,
 run=a=>{if(!can(a))return;const F={jump:()=>D.pose('pjmp'),low:()=>D.pose('pcro'),sit:()=>D.pose('sit'),view:()=>$(walking()?'abv':'walk').click(),places:()=>$('plc').click(),menu:()=>$('room').click(),deco:()=>$('dco').disabled||$('dco').click(),
  lights:()=>D.send('switch',{r:D.here()}),photo:()=>$('pho').click(),zin:()=>walking()?nudge(-1,200):D.send('zoomby',{k:.87}),zout:()=>walking()?nudge(1,200):D.send('zoomby',{k:1.15}),
  undo:()=>$('undo').click(),redo:()=>$('redo').click(),copy:()=>D.copy(),cut:()=>{D.copy();setTimeout(()=>$('rm').click(),40)},paste:()=>D.paste(),dup:()=>$('cp').click(),del:()=>$('rm').click(),
  rl:()=>D.send('turn',{a:Math.PI/12}),rr:()=>D.send('turn',{a:-Math.PI/12}),find:()=>D.find(),set:()=>$('set').hidden?$('gear').click():$('setx').click(),help:()=>$('help').click(),mute:()=>$('snd').click(),save:()=>D.hint('Everything saves by itself.',2500)};F[a]&&F[a]()};
// the Mac app's own menus send their keys here
const press=(k,text)=>{if(last[0]==='k'+k&&performance.now()-last[1]<90)return;last=['p'+k,performance.now()];
 if(typing()){const c={'Mod+KeyZ':'undo','Mod+Shift+KeyZ':'redo','Mod+KeyX':'cut','Mod+KeyC':'copy','Mod+KeyA':'selectAll'}[k];if(c)return document.execCommand(c);if(k==='Mod+KeyV')return text?document.execCommand('insertText',false,text):'text'}
 const a=by[k];if(a&&!wait)run(a)};
/* ---- the page in Settings ---- */
const row=([a,t])=>`<div class="kr"><span>${t}</span>${[0,1].map(i=>{const k=map[a][i];return`<button class="alt" data-a="${a}" data-i="${i}" aria-label="${t}: ${k?say(k).replace('⌘','Command').replace('⇧','Shift'):'no key'}. Change">${k?say(k):'–'}</button>`}).join('')}</div>`,
 draw=()=>{$('kyl').innerHTML=A.map(a=>a[2]?row(a):`<h3>${a[0]}</h3>`).join('')},
 note=t=>{$('kyn').textContent=t||NOTE},NOTE='Choose a key to change it. Each thing can have two.',
 ends=()=>{wait=null;draw()},
 open=()=>{$('set').hidden=true;$('kys').hidden=false;note();draw();$('kst').setAttribute('aria-pressed',O.steer);$('kst').textContent='Steer with the mouse while walking: '+(O.steer?'on':'off');$('kfl').setAttribute('aria-pressed',O.flip);$('kfl').textContent='Look the other way with two fingers: '+(O.flip?'on':'off');$('kzm').setAttribute('aria-pressed',O.zoom);$('kzm').textContent='Two fingers or the wheel: '+(O.zoom?'step closer or back':'look around');$('kfl').hidden=O.zoom;$('ksp').value=O.speed},
 catchKey=e=>{e.preventDefault();e.stopImmediatePropagation();if(e.repeat)return;if(e.code==='Escape'){note();return ends()}
  if(/^(Meta|OS|Control|Alt|Shift)/.test(e.code)){wait.m=e.code;return}
  wait.m='';put(name(e))},
 put=k=>{const{a,i}=wait;if(TAKEN.test(k)){note(say(k)+' belongs to the browser or the computer. Choose another one.');return}
  const b=by[k];let t='';if(b){map[b]=map[b].filter(q=>q!==k);if(b!==a)t=`${say(k)} was “${ACT.find(q=>q[0]===b)[1]}”. ${map[b].length?'That still has '+say(map[b][0])+'.':'That has no key now.'}`}
  map[a][Math.min(i,map[a].length)]=k;keep();note(t);ends();held.clear();drop()},
 panelUp=()=>{$('kyb').onclick=open;$('kyx').onclick=()=>{wait=null;$('kys').hidden=true};
  $('kyl').onclick=e=>{const b=e.target.closest('button');if(!b)return;const a=b.dataset.a,i=+b.dataset.i;if(wait&&wait.a===a&&wait.i===i){map[a].splice(i,1);keep();note();return ends()}wait={a,i};draw();const n=$('kyl').querySelector(`[data-a="${a}"][data-i="${i}"]`);n.textContent='Press a key';n.classList.add('wt');n.focus({preventScroll:true});note(map[a][i]?'Press the new key. Press this button again for no key, or Esc to leave it.':'Press a key, or Esc to leave it.')};
  // a lone Shift, Ctrl or Alt counts once it is let go
  addEventListener('keyup',e=>{if(wait&&wait.m===e.code&&!/^(Meta|OS)/.test(e.code))put(e.code)},true);
  $('kyr').onclick=()=>{D.store.set('house.keys',{});D.store.set('house.mouse',{});O={steer:true,speed:1,flip:false,zoom:false};load();open();note('Every key is back to how it came.')};
  const sv=()=>D.store.set('house.mouse',O);$('kst').onclick=()=>{O.steer=!O.steer;sv();open()};$('kzm').onclick=()=>{O.zoom=!O.zoom;sv();open()};$('kfl').onclick=()=>{O.flip=!O.flip;sv();open()};$('ksp').oninput=()=>{O.speed=+$('ksp').value;sv()}};
return{init(d){D=d;load();listen();panelUp()},press,open,say,key:a=>map[a]&&map[a][0]?say(map[a][0]):'',how:t=>matchMedia('(any-hover:hover) and (any-pointer:fine)').matches?`Hold ${map.fwd&&map.fwd[0]?say(map.fwd[0]):'W'} to walk, and steer with the mouse or trackpad.`:t,mac:MAC,
 stick(p){pad=p;sent='';tell()},drop,
 // from the app on a Mac or an iPad, where the page itself may not hear the trackpad
 wheel(dx,dy,x,y,k){if(wseen||!over(x,y))return;if(k)pinch(k);else wheel(dx,dy,true,false)},
 hover(x,y){if(seen)return;const d=px?[x-px[0],y-px[1]]:[0,0];px=[x,y];steer(x,y,d[0],d[1])}}})();
