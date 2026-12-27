// a patterned rug in another color: the main color of its pattern (rgs, in Oklab) becomes the picked one (rgt), the other colors stay
uniform vec3 rgs=vec3(-1.0); uniform vec3 rgt=vec3(0.0);
vec3 recolor(vec3 c){ const mat3 A=mat3(vec3(0.4122214708,0.2119034982,0.0883024619),vec3(0.5363325363,0.6806995451,0.2817188376),vec3(0.0514459929,0.1073969566,0.6299787005)),B=mat3(vec3(0.2104542553,1.9779984951,0.0259040371),vec3(0.7936177850,-2.4285922050,0.7827717662),vec3(-0.0040720468,0.4505937099,-0.8086757660));
	vec3 q=B*pow(max(A*c,vec3(0.0)),vec3(0.3333333)); float cc=length(q.yz),cs=length(rgs.yz),w; vec2 ab=q.yz;
	if(cs<0.07){ w=1.0-smoothstep(0.13,0.30,length(vec3(1.0,2.0,2.0)*(q-rgs))); ab+=(rgt.yz-rgs.yz)*w; }
	else { vec2 u=rgs.yz/cs; float h=abs(atan(u.x*q.z-u.y*q.y,dot(u,q.yz))); w=(1.0-smoothstep(0.45,0.95,h))*smoothstep(0.25,0.60,cc/cs); float ct=max(length(rgt.yz),1e-4); vec2 tt=rgt.yz/ct,rr=vec2(dot(u,tt),u.x*tt.y-u.y*tt.x); ab=mix(ab,vec2(ab.x*rr.x-ab.y*rr.y,ab.x*rr.y+ab.y*rr.x)*min(ct/cs,2.2)*0.84,w); }
	float d=rgt.x-rgs.x,L=q.x+d*w*(d>0.0?(1.0-q.x)/(1.0-rgs.x):q.x/rgs.x); ab*=clamp((1.0-L)/0.14,0.0,1.0);
	vec3 l=vec3(L+0.3963377774*ab.x+0.2158037573*ab.y,L-0.1055613458*ab.x-0.0638541728*ab.y,L-0.0894841775*ab.x-1.2914855480*ab.y); l=l*l*l;
	return clamp(vec3(4.0767416621*l.x-3.3077115913*l.y+0.2309699292*l.z,-1.2684380046*l.x+2.6097574011*l.y-0.3413193965*l.z,-0.0041960863*l.x-0.7034186147*l.y+1.7076147010*l.z),0.0,1.0); }
