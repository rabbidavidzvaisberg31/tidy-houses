from e1h import sub
sub('street.py',[("show=(16.5,37,-90,","show=(0,77.5,180,"),
("road=unary_union([box(-RW,CZ,RW,88),C])","road=unary_union([box(-RW,CZ,RW,65),box(-27,60.5,70,67.5),C])   # the street, and the road it meets at the far end with the showroom across it\n"),
("back=[(-9.3,57,7.6),(9.3,58,7.5),(-24,60,9),(25,61,9.4),","back=[(-13,51,7.6),(17,54,7.5),(-25,54,9),(28,54,9.4),(-17,82,9),(17,83,9.5),(-6,89,10),(7,90,10),(-28,77,8.4),(30,78,9.6),(43,74,9),(-19,90,9.4),(20,91,10),"),
("for x,z in((-5.9,33),","for x,z in((-7.4,70.2),(7.4,70.2),(-5.9,46),(-5.9,33),"),
("(spot('show',-4.8,5.4),-pi/2),(spot('show',4.8,5.4),-pi/2)","(spot('show',-4.8,5.4),pi),(spot('show',4.8,5.4),pi)")])
s=open('street.py').read();s=s.replace("same end with the showroom across it\n;","");open('street.py','w').write(s)
sub('godot/street.gd',[("p.z < -56 or p.z > 54","p.z < -56 or p.z > 90"),("clampf(gt.z, -45, 32)","clampf(gt.z, -45, 78)")])
