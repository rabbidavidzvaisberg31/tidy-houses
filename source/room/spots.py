# spots round a house in street coordinates: python3 spots.py house "x,z,yaw,pitch[,y];..." (house terms, yaw 0 looks toward the back)
import sys;from math import *
H=dict(beach=(-23.5,11,90),vic=(22.5,12,-90),villa=(-26.5,-21,72),craft=(27,-21,-72),show=(0,-45,0),st=(0,0,0))
h=sys.argv[1];X,Z,a=H[h];r=radians(a);o=[]
for i in sys.argv[2].split(';'):
    x,z,y,p,*e=map(float,i.split(','));o.append(f"{h}:{X+cos(r)*x+sin(r)*z:.2f},{e[0] if e else 1.62},{Z-sin(r)*x+cos(r)*z:.2f},{y+a:.0f},{p}")
print(';'.join(o))
