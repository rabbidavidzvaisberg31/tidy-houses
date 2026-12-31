/* the tour: a picture of the game for every step, with a cartoon hand showing what to do. Short and full, as often as you like */
window.Tour=(()=>{
const C={
look:['Look around','Drag a wall or the floor to turn. Pinch with two fingers to come closer.','Drag a wall or the floor to turn. Roll the mouse wheel to come closer.'],
rooms:['Go to another room','Tap Places. Then tap a room on the plan or in the list.'],
deco:['Decorate','Tap Decorate. The tray with things, paint and cabinets opens. Done puts it away.'],
cats:['The menu of things','Tap a kind of thing, such as Furniture, then a smaller kind, such as Seating. See all makes the menu bigger.'],
search:['Search','Type what you want, such as lamp or blue chair.'],
filter:['Filter','Tap Filter to see only some things: by size, color, style, what they are made of and more. You can choose several.'],
add:['Put something in the room','Tap a picture. The thing appears in the room.'],
move:['Move it','Drag it where you want it. It can go on a table, on a shelf or on another thing.'],
tools:['Change it','Tap a thing once and its buttons appear: turn it, give it another color, copy it or remove it.'],
tip:['Turn it any way','Tap More, then Rotate. Slide the dials to spin it, tip it or roll it. Straighten sets it upright again.'],
size:['Change the size','Some things come in sizes. The plus and minus make these shelves wider, higher or deeper. Wall to wall does it in one tap.'],
open:['Open and close','Doors, drawers and cupboards open: tap one, then tap Open. Windows open with a single tap.'],
lock:['Lock it','Tap More, then Lock, and a thing stays where it is until you unlock it.'],
undo:['Changed your mind?','After a change, an arrow at the top takes it back. The other one puts it back again. You can’t break anything.'],
paint:['Paint','Tap Decorate, then Paint. Choose a color, paper, tile or wood, then tap a wall, the floor or a thing.'],
light:['Light and weather','Tap Menu for day, sunset or night. Weather, lamps and more has the rest.'],
pile:['Something to organize','Drop a pile puts a heap of things on the floor. Find a place for each one.'],
more:['Menu','Here you can lock a whole room, empty it, or start again with the furniture it came with. Help is at the top.'],
gear:['Settings','Settings are in the Menu too: picture quality, sound, these tours and starting over.'],
walk:['Walk','Tap Walk, then push the round pad. Drag anywhere else to look. Doors open as you reach them. From above takes you back up.'],
street:['Your houses','Tap Places, then My houses. Go inside a house, or tap a spot on the map to go there.'],
yard:['Decorate the yard','Tap Decorate the yard. Trees, pools, cars and lights can go on the lawn, the driveway and the roof.'],
cart:['Drive','Step up to any car, truck, motorcycle or boat and tap Drive. On foot, the Menu also brings you a golf cart. Steer with the round pad.'],
shop:['More houses','Tap Places, then Showroom. Look inside any house, then put it on your street.']};
const T={short:['look','rooms','deco','add','move','tools','undo','paint','walk','street'],full:['look','rooms','deco','cats','search','filter','add','move','tools','tip','size','open','lock','undo','paint','light','pile','more','gear','walk','street','yard','cart','shop']};
const HAND='<g class="hd"><path d="M-1.500 1.500c-2-.6-3.800 1.500-2.600 3.200L1.800 14l-3.400-1.300c-2.400-.8-4 2-2 3.500l7.800 6.100c1.700 1.300 3.700 1.900 5.700 1.700l2.800-.2c3.300-.3 6-2.800 6.500-6l.8-5.500c.3-2.100-2.600-3.200-3.800-1.500.1-2.200-3-3.100-4.200-1.200-.2-2-3.200-2.600-4.200-.7L2.500 2.600C1.600 1.200-.2 1-1.500 1.500z" fill="#ffd23f" stroke="#1d1b18" stroke-width="1.300" stroke-linejoin="round" transform="translate(1.500 -1)"/></g>';
let P=null,L=[],i=0,kind='',J=null,done=null;const $=s=>P.querySelector(s);
const draw=(m,h)=>m.map(([k,x,y,a,b])=>{x=+x;y=y*h/100;if(b!==undefined)b=b*h/100;
 if(k==='tap')return`<g transform="translate(${x} ${y})"><circle class="rp" r="3"/><circle class="rp r2" r="3"/><g class="tp">${HAND}</g></g>`;
 if(k==='drag'){const mx=(x+a)/2,my=(y+b)/2-Math.abs(a-x)*.12;return`<path class="tr" d="M${x} ${y}Q${mx} ${my} ${a} ${b}"/><g class="dg" style="offset-path:path('M${x} ${y}Q${mx} ${my} ${a} ${b}')">${HAND}</g>`}
 if(k==='ring')return`<rect class="rg" x="${x}" y="${y}" width="${a-x}" height="${b-y}" rx="${Math.min(4,(b-y)/2)}"/>`;
 if(k==='pinch')return`<g transform="translate(${x} ${y})"><g class="p1">${HAND}</g><g class="p2"><g transform="scale(-1 1)">${HAND}</g></g></g>`;
 return''}).join('');
function show(){const id=L[i],c=C[id],q=(J||{})[id]||{w:560,h:420,m:[]},desk=matchMedia('(hover:hover) and (pointer:fine)').matches,h=100*q.h/q.w;
 $('.ti').src='tut/'+id+'.jpg?v='+window.VER;$('.ti').alt='';$('.tb').style.aspectRatio=q.w+'/'+q.h;$('.tm').setAttribute('viewBox','0 0 100 '+h);$('.tm').innerHTML=draw(q.m.filter(m=>!(desk&&m[0]==='pinch')),h);
 $('h2').textContent=c[0];$('.tx').textContent=(desk&&c[2])||(desk?c[1].replace(/\bTap\b/g,'Click').replace(/\btap\b/g,'click'):c[1]);$('.tn').textContent=`${i+1} of ${L.length}`;$('.bk').disabled=!i;$('.nx').textContent=i===L.length-1?'Start playing':'Next';$('.pg i').style.width=100*(i+1)/L.length+'%';
 const n=L[i+1];if(n)new Image().src='tut/'+n+'.jpg?v='+window.VER}
function close(){P.hidden=true;$('.tm').innerHTML='';if(done){const f=done;done=null;f()}}
function make(){P=document.createElement('div');P.className='panel';P.id='tour';P.hidden=true;P.innerHTML=`<div role="dialog" aria-label="Tour"><button class="px" aria-label="Close"><svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button><h2></h2><div class="tb"><img class="ti"><svg class="tm" aria-hidden="true"></svg></div><p class="tx" aria-live="polite"></p><div class="pg"><i></i></div><div class="te"><button class="alt bk">Back</button><span class="tn"></span><button class="go nx">Next</button></div></div>`;document.body.append(P);
 $('.px').onclick=close;P.onclick=e=>{e.stopPropagation()};$('.bk').onclick=()=>{if(i){i--;show()}};$('.nx').onclick=()=>{if(i<L.length-1){i++;show()}else close()};
 let x0=null;$('.tb').onpointerdown=e=>x0=e.clientX;$('.tb').onpointerup=e=>{if(x0===null)return;const d=e.clientX-x0;x0=null;if(d<-40)i<L.length-1&&$('.nx').click();else if(d>40)$('.bk').click()};
 addEventListener('keydown',e=>{if(P.hidden)return;if(e.key==='Escape'){e.stopImmediatePropagation();close()}else if(e.key==='ArrowRight'&&i<L.length-1)$('.nx').click();else if(e.key==='ArrowLeft')$('.bk').click()},true)}
return{C,T,async start(k,then){kind=k;L=T[k];i=0;done=then||null;if(!P)make();show();P.hidden=false;P.firstElementChild.scrollTop=0;if(!J)try{J=await(await fetch('tut/tut.json?v='+window.VER)).json();if(!P.hidden)show()}catch(e){}}}})();
