// light sliders on the street, by touch: node yd.js url w h run vic lt.js
const ok=(n,c,x='')=>console.log(c?'ok  ':'FAIL',n,c?'':JSON.stringify(x));
await settle();ok('light button on the street',await p.isVisible('#light'));await p.evaluate(()=>G.call('st',{yview:{yaw:-.5,pitch:.28,dist:34,t:[8,2,8]}}));await p.tap('#light');await W(500);ok('sliders open',await p.isVisible('#lp2')&&await p.isVisible('#l_t'));await shot('l0');
for(const [n,t] of [['0','l1'],['0.62','l2'],['1','l4']]){await p.tap(`#tod [data-t="${n}"]`);await W(900);await shot(t);}
ok('lamp button there',await p.isVisible('#lall'));const s0=await p.textContent('#lall');await p.tap('#lall');await W(900);await settle();const s1=await p.textContent('#lall');ok('lamps switched',s0!==s1,[s0,s1]);await shot('l5');
await p.evaluate(()=>{const e=document.getElementById('l_t');e.value=.75;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))});await W(800);await shot('l3');
await p.reload();while(!await p.evaluate(()=>window.READY))await W(200);await W(800);await p.tap('#light');await W(500);ok('time kept',Math.abs(await p.evaluate(()=>+document.getElementById('l_t').value)-.75)<.02);await p.tap('#lx');await W(300);ok('closed',!await p.isVisible('#lp2'));
