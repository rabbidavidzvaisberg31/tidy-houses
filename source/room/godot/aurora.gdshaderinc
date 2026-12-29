// northern lights, for the sky over the street and the one seen from indoors
vec3 aurora(vec3 d, vec2 fc){   // folded curtains of light, looked up through layer by layer: green below, violet where they thin out
	vec2 e=vec2(d.z*0.94+d.x*0.34,d.x*0.94-d.z*0.34)/(max(d.y,0.0)+0.09); float tm=TIME*0.05; float j=fract(52.9829189*fract(dot(fc,vec2(0.06711056,0.00583715)))); vec3 s=vec3(0.0);
	for(int i=0;i<13;i++){ float h=(float(i)+j)/13.0; vec2 p=e*(0.62+0.50*h); float x=p.x; float v=p.y*0.36+0.80*wn_(vec2(x*0.42+tm*0.5,1.7))+0.30*wn_(vec2(x*1.35-tm*0.8,5.3))+0.05*wn_(vec2(x*5.0+tm*2.0,2.2)); float q=abs(fract(v+0.13)-0.5); float b=smoothstep(0.17,0.0,q); b*=b; b=b*(0.40+0.95*wn_(vec2(x*7.5+tm*1.2,floor(v+0.13)*3.1))); b*=smoothstep(0.26,0.66,wn_(vec2(x*0.30-tm*0.35,floor(v+0.13)*7.0+tm*0.3))); s+=b*smoothstep(0.0,0.10,h)*exp(-h*2.6)*mix(vec3(0.10,1.00,0.42),vec3(0.46,0.16,0.85),smoothstep(0.18,0.85,h)); }
	return s/13.0*2.6*smoothstep(0.015,0.16,d.y); }
