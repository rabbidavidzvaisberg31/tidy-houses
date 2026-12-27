shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled, shadows_disabled;
// the room as a drawing: blue paper with a fine grid on walls and floor, flat blue for the things in it.
// The second camera (layer 7) gets, instead of colors, which way each face looks and how far out it lies: lines.gdshader finds the edges in that.
uniform float grid=0.0; uniform float mask=0.0; uniform vec3 col=vec3(0.010,0.062,0.185); uniform vec3 org=vec3(0.0); uniform float unit=0.3048;
varying vec3 wp; varying vec3 wn; varying flat vec3 mo; varying flat float code;
void vertex(){ wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=mat3(MODEL_MATRIX)*NORMAL; mo=MODEL_MATRIX[3].xyz; code=(CAMERA_VISIBLE_LAYERS&64u)!=0u?1.0:0.0; }
float line(vec2 p,float s){ vec2 q=p/s,w=fwidth(q),d=abs(fract(q-0.5)-0.5)/max(w,vec2(1e-5)); vec2 k=(1.0-smoothstep(vec2(0.3),vec2(1.3),d))*clamp(vec2(0.35)/w-1.0,0.0,1.0); return max(k.x,k.y); }
void fragment(){ vec3 n=normalize(wn); if(!FRONT_FACING) n=-n;
	if(code>0.5){ vec3 g=normalize(cross(dFdx(wp),dFdy(wp))); if(dot(g,n)<0.0) g=-g; float o=abs(fract(dot(g,wp-mo)/0.4)-0.5)*2.0; float id=fract(sin(dot(mo,vec3(12.9898,78.233,37.719)))*4375.5453); vec2 e=n.xz/(1.0+abs(n.y)); ALBEDO=mask>0.5?vec3(0.0):vec3(0.1+0.4*(e.x+1.0),0.1+0.4*(e.y+1.0),0.1+0.3*id+0.5*o); }
	else { vec3 a=abs(n); float s=0.5+0.5*dot(n,normalize(vec3(0.45,0.8,0.4))); vec3 c=col*(0.72+0.62*s);
		if(grid>0.5){ vec3 p=wp-org; vec2 q=a.y>0.7?p.xz:a.x>a.z?p.zy:p.xy; c=mix(c,vec3(0.10,0.30,0.62),line(q,unit)*0.42); c=mix(c,vec3(0.17,0.42,0.78),line(q,unit*5.0)*0.45); } else { vec3 v=normalize(CAMERA_POSITION_WORLD-wp); c+=vec3(0.02,0.09,0.20)*pow(1.0-abs(dot(n,v)),2.5); }
		ALBEDO=c; } }
