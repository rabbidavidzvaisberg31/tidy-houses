# a showroom house on its own piece of land, laid down between the sidewalk and the back of an empty lot; run by street.py --lot <house>
from ext import unit
import importlib
W_=[1.70,1.0]
# off: how far the house stands along the lot so that its drive (local x of dx) meets the driveway; D: from the middle of the road to the middle of the house
LOTS=dict(
 ranch=dict(n='Desert ranch',D=20.0,gy=.30,dx=9.17,px=2.67,front=(2.33,5.62),drive=(7.15,1.68),ground='desert',lab=5.6,letter='mblue',
  body=[(-9.74,7.34,-4.54,3.74)],flat=[(.9,4.5,3.7,5.2),(-3.74,7.34,-7.9,-4.5),(7.3,11.0,-4.54,4.6)],step=[(1.55,3.10,5.2,5.56,-.02,-.30),(-.9,1.5,-8.28,-7.9,-.30,-.02),(7.5,10.86,4.6,7.2,0,-.26)],
  low=[(.9,1.05,5.0,5.2,0,2.4),(3.24,4.5,5.02,5.2,0,2.4),(-3.35,.85,3.7,4.7,-.3,.25),(10.8,11.0,-4.5,-1.5,0,2.4),(7.55,10.95,-4.55,-4.36,0,2.4)]+[(10.85,10.95,z-.05,z+.05,0,2.6) for z in(4.2,1.45)]+[(x-.05,x+.05,-7.77,-7.67,0,2.4) for x in(2.3,4.75,7.2)],
  path=[(2.33,4.9),(2.68,4.3)],back=[(.3,-8.7),(.3,-7.4),(.25,-5.3)],wstep=[(1.45,3.2,5.2,5.6),(-1.0,1.6,-8.3,-7.9),(7.4,11,4.6,7.3)],edge=[(-9.74,7.34,-4.54,3.74),(7.3,11.0,-4.54,4.6),(.9,4.5,3.7,5.2),(-3.74,7.34,-7.9,-4.5),(-3.3,.8,3.7,4.7)],
  lamps=[(2.7,4.3,2.2,.7),(9.2,1.0,2.4,.7),(0,-6.0,2.4,.7)],park=[('car_classic',9.2,.6,'#2f7f8f',pi*0,.0)]),
 tiny=dict(n='Tiny house',D=18.6,gy=.62,dx=6.9,px=.8,front=(.8,7.15),drive=(-1.6,1.45),ground='meadow',lab=6.6,letter='mterra',
  body=[(-1.64,1.64,-4.34,4.34)],flat=[(-1.64,1.64,4.3,6.1)],step=[(.28,1.32,6.1,7.05,-.02,-.62)],
  low=[(-1.64,.28,5.94,6.1,0,1.0),(1.32,1.64,5.94,6.1,0,1.0),(-1.64,-1.44,4.34,6.1,0,1.0),(1.44,1.64,4.34,6.1,0,1.0),(-.2,.2,-5.5,-4.34,-.6,0)],
  path=[(.8,6.4),(.8,5.0)],back=[],wstep=[(.2,1.4,6.1,7.1)],edge=[(-1.64,1.64,-4.34,6.1)],
  lamps=[(.8,5.1,1.95,.6)],park=[('car_hatch',6.9,1.2,'#d8a23a',pi*0,.0)]),
 church=dict(n='Converted church',D=22.6,gy=.75,dx=10.0,px=0,front=(0,12.75),drive=(-1.2,1.45),ground='lawn',lab=8.4,letter='white',
  body=[(-4.4,4.4,-9.54,7.34),(-1.6,1.6,7.34,10.34)],flat=[(-1.57,1.57,10.3,11.6),(4.34,8.0,1.0,6.8)],step=[(-1.2,1.2,11.6,12.6,-.02,-.75),(5.35,6.85,6.8,7.8,-.02,-.75)],
  low=[(4.36,8.0,1.0,1.24,0,.8),(7.76,8.0,1.24,6.8,0,.8),(4.36,5.3,6.56,6.8,0,.8),(6.9,7.76,6.56,6.8,0,.8),(-1.57,-1.27,10.34,11.6,0,.7),(1.27,1.57,10.34,11.6,0,.7)],
  path=[(0,12.0),(0,10.9)],back=[(6.1,8.4),(6.1,7.3),(6.1,5.4),(4.9,3.45)],wstep=[(-1.3,1.3,11.6,12.7),(5.25,6.95,6.8,7.9)],edge=[(-4.95,4.95,-10.1,7.9),(-2.1,2.1,7.3,11.6),(4.3,8.0,1.0,6.8)],
  lamps=[(0,10.95,2.9,.6),(6.0,3.6,2.4,.6)],park=[('car_suv',10.0,1.0,'#3f5a4a',pi*0,.0)]),
 lodge=dict(n='Mountain lodge',D=26.1,gy=4.3,dx=11.07,px=1.72,front=(1.72,8.0),drive=(0,1.35),ground='mountain',lab=9.6,letter='mgreen',
  body=[(-6.5,6.5,-4.3,4.3),(-7.12,-6.5,-1.05,1.05)],flat=[(-6.5,6.5,4.26,6.7),(6.46,7.95,-1.5,.1),(-6.2,.2,-7.2,-4.26)],step=[(.92,2.52,6.7,7.4,-.02,-.5),(6.75,7.85,.1,.8,-.02,-.5),(-1.6,0,-7.9,-7.2,-.5,-.02)],
  low=[(-6.5,.62,6.5,6.7,0,1.),(2.72,6.5,6.5,6.7,0,1.),(-6.5,-6.3,4.3,6.7,0,1.),(6.3,6.5,4.3,6.7,0,1.),(7.76,7.95,-1.5,.1,0,1.),(6.5,7.95,-1.5,-1.34,0,1.),(-6.65,-6.35,4.8,5.12,0,2.4),(0,.28,4.8,5.12,0,2.4),(3.33,3.57,6.4,6.7,0,2.4)],
  path=[(1.72,7.1),(1.72,5.4)],back=[(-.8,-8.7),(-.8,-7.0),(-3.1,-5.4)],wstep=[(.8,2.64,6.7,7.5),(6.6,8.0,.1,.9),(-1.7,.1,-8.0,-7.2)],edge=[(-6.5,6.5,-4.3,6.7),(6.5,7.95,-1.5,.1),(-6.2,.2,-7.2,-4.3),(-7.12,-6.5,-1.05,1.05)],
  lamps=[(1.7,5.6,2.3,.6),(7.2,-.6,2.2,.5),(-1.8,-4.9,2.1,.6)],park=[('car_pickup',11.0,.6,'#7a2f28',pi*0,3.8)],
  road=[(6.6,8.57),(8.2,8.5),(9.9,7.4),(10.7,5.2),(11.2,0),(11.6,-5),(12.2,-8.2),(13.6,-10.1),(15.4,-10.3),(16.7,-8.8),(16.95,-6),(16.9,-1),(16.95,3),(17.9,5.9),(20.0,7.7),(22.5,8.1)],top=3.8,rise=(1.2,31.),level=[(18.6,32.9,-9.15,5.6),(17.8,27.6,5.4,10.1),(32.8,34.0,-4.4,-1.9)],apron=(19.4,27.2,5.75,9.95),
  bumps=[(32.9,7.2,4.4,1.9,3.0),(34.2,-10.2,2.6,1.6,2.2),(30.2,12.0,1.4,2.2,1.0)]),
 school=dict(n='Old schoolhouse',D=19.6,gy=.9,dx=10.2,px=0,front=(0,9.25),drive=(-1.4,1.45),ground='lawn',yard='school',lab=11.4,letter='mred',
  body=[(-6.64,6.64,-5.14,5.14),(-1.52,1.52,5.14,6.04)],flat=[(-1.55,1.55,6.0,7.6),(-2.2,3.2,-7.7,-5.1)],step=[(-1.08,1.08,7.6,9.1,-.02,-.9),(-.9,1.1,-9.2,-7.7,-.9,-.02)],
  low=[(-1.58,-1.10,6.2,9.3,-.9,.7),(1.10,1.58,6.2,9.3,-.9,.7),(-2.2,-1.96,-7.7,-5.1,0,.7),(2.96,3.2,-7.7,-5.1,0,.7),(-1.96,-1.0,-7.7,-7.46,0,.7),(1.2,2.96,-7.7,-7.46,0,.7)],
  path=[(0,8.6),(0,6.9)],back=[(.1,-10.1),(.1,-8.2),(-.1,-6.3)],wstep=[(-1.2,1.2,7.6,9.2),(-1.0,1.2,-9.3,-7.7)],edge=[(-6.64,6.64,-5.14,5.14),(-1.6,1.6,5.1,7.6),(-2.2,3.2,-7.7,-5.1)],
  lamps=[(-1.32,9.0,1.3,.55),(1.32,9.0,1.3,.55),(0,6.5,2.9,.6),(.4,-5.6,2.4,.6)],park=[('car_sedan' if 0 else 'car_minivan',10.2,1.2,'#d9a12c',pi*0,.0)],court=(-7.0,5.2,-15.3,-9.9)),
 factory=dict(n='Factory lofts',D=19.8,gy=.9,dx=10.6,px=0,front=(0,9.55),drive=(-1.6,1.45),ground='lawn',yard='mill',lab=11.6,letter='mslate',
  body=[(-8.8,8.8,-5.9,5.9)],flat=[(-5.2,5.2,5.86,7.9),(-1.55,1.55,-7.3,-5.86)],step=[(-1.2,1.2,7.9,9.4,-.02,-.9),(-1.25,-.05,-8.8,-7.3,-.9,-.02)],
  low=[(-5.2,-1.35,7.78,7.9,0,1.),(1.35,5.2,7.78,7.9,0,1.),(-5.2,-5.08,5.9,7.9,0,1.),(5.08,5.2,5.9,7.9,0,1.),(.10,1.55,-7.3,-7.18,0,1.),(-1.55,-1.43,-7.3,-5.9,0,1.),(1.43,1.55,-7.3,-5.9,0,1.),(4.1,5.9,-7.95,-5.9,-.9,12.)],
  path=[(0,8.9),(0,7.2)],back=[(-.65,-9.7),(-.65,-7.9),(-.8,-6.4)],wstep=[(-1.3,1.3,7.9,9.5),(-1.35,.05,-8.9,-7.3)],edge=[(-8.8,8.8,-5.9,5.9),(-5.2,5.2,5.9,7.9),(-1.55,1.55,-7.3,-5.9),(4.1,5.9,-7.95,-5.9)],
  lamps=[(-1.75,6.3,2.6,.6),(1.75,6.3,2.6,.6),(-.8,-6.2,2.3,.6)],park=[('car_hatch',10.6,1.0,'#4d5a55',pi*0,.0)],court=(-7.6,3.6,-15.2,-9.7)),
 deco=dict(n='Streamline house',D=19.6,gy=.45,dx=11.1,px=0,front=(0,8.55),drive=(-1.5,1.4),ground='lawn',yard='deco',lab=9.2,letter='mterra',
  body=[(-9.0,9.0,-6.1,6.1)],flat=[(-1.7,1.7,6.05,7.8),(1.87,7.0,-8.6,-6.05)],step=[(-1.5,1.5,7.7,8.35,-.02,-.45),(3.0,5.4,-9.25,-8.6,-.45,-.02)],
  low=[(-1.8,-.80,5.95,6.42,-.45,7.),(.80,1.8,5.95,6.42,-.45,7.),(1.87,2.11,-8.45,-6.1,0,.6),(6.76,7.0,-8.45,-6.1,0,.6),(-1.38,-1.26,7.03,7.15,0,2.4),(1.26,1.38,7.03,7.15,0,2.4)],
  path=[(0,8.1),(0,6.9)],back=[(4.2,-9.9),(4.2,-8.4),(4.2,-6.4)],wstep=[(-1.6,1.6,7.7,8.5),(2.9,5.5,-9.4,-8.6)],edge=[(-9.05,9.05,-6.15,6.15),(-1.8,1.8,6.1,7.8),(1.8,7.05,-8.65,-6.1)],
  lamps=[(-1.02,6.7,2.0,.6),(1.02,6.7,2.0,.6),(4.2,-6.5,2.4,.6)],park=[('car_classic',11.1,.6,'#5f7f78',pi*0,.0)],court=(-6.4,6.8,-14.6,-9.9)),
 shot=dict(n='New Orleans cottage',D=19.0,gy=.75,dx=7.2,px=-1.85,front=(-1.85,9.55),drive=(1.2,1.4),ground='lawn',yard='shot',lab=7.2,letter='mterra',
  body=[(-2.82,2.82,-8.22,6.62)],flat=[(-2.82,2.82,6.5,8.55),(-2.82,2.82,-10.25,-8.1)],step=[(-2.5,-1.2,8.5,9.42,-.02,-.75),(-2.45,-.5,-11.12,-10.2,-.75,-.02)],
  low=[(-1.12,2.74,8.26,8.46,0,1.),(2.5,2.74,6.6,8.4,0,1.),(-2.74,-2.5,6.6,8.4,0,1.),(-.4,2.66,-10.18,-9.98,0,1.),(2.5,2.74,-10.1,-8.2,0,1.),(-2.74,-2.5,-10.1,-8.2,0,1.),(-2.70,-2.52,8.5,9.6,-.75,.4),(-1.20,-1.04,8.5,9.6,-.75,.4)],
  path=[(-1.85,8.9),(-1.85,7.2)],back=[(-1.8,-11.8),(-1.8,-10.4),(-1.8,-8.8)],wstep=[(-2.6,-1.1,8.5,9.6),(-2.6,-.4,-11.3,-10.2)],edge=[(-2.86,2.86,-10.3,8.6)],
  lamps=[(-1.05,6.85,2.1,.6),(-1.8,-8.4,2.3,.5)],park=[('car_classic',7.2,1.6,'#7fa9a4',pi*0,.0)],court=(-9.8,-5.0,-8.6,-3.2)),
 prair=dict(n='Prairie house',D=18.8,gy=.45,dx=11.2,px=3.95,front=(3.95,5.85),drive=(-1.6,1.4),ground='lawn',yard='prair',lab=8.0,letter='mblack',
  body=[(-8.34,2.84,-4.54,5.14),(2.8,8.34,-4.54,2.74)],flat=[(-8.34,2.84,5.1,7.6),(2.8,8.34,2.7,5.14),(2.84,8.34,-7.0,-4.5)],step=[(3.10,4.80,5.10,5.80,-.02,-.45),(4.75,6.45,-7.66,-6.96,-.45,-.02)],
  low=[(-8.34,2.84,7.32,7.6,0,.7),(-8.34,-8.06,5.14,7.4,0,.7),(2.56,2.84,5.14,7.4,0,.7),(7.72,8.34,4.52,5.14,-.45,2.6),(2.84,4.7,-7.0,-6.72,0,.7),(6.5,8.34,-7.0,-6.72,0,.7),(2.84,3.12,-6.9,-4.6,0,.7),(8.06,8.34,-6.9,-4.6,0,.7),(-8.37,-7.7,6.96,7.63,0,1.2),(2.2,2.87,6.96,7.63,0,1.2)],
  path=[(3.95,5.4),(3.5,3.6)],back=[(5.6,-8.2),(5.6,-6.9),(6.75,-5.4)],wstep=[(3.0,4.9,5.10,5.95),(4.65,6.55,-7.8,-6.95)],edge=[(-8.36,2.86,-4.56,7.62),(2.8,8.36,-7.02,5.16)],
  lamps=[(3.5,3.9,2.4,.8),(5.6,-5.4,2.3,.5)],park=[('car_classic',11.2,1.0,'#5a3d2a',pi*0,.0)]),
 kyoto=dict(n='Kyoto townhouse',D=17.6,gy=.35,dx=7.4,px=3.05,front=(3.05,8.6),drive=(-1.6,1.4),ground='lawn',yard='kyoto',lab=8.6,letter='mblack',
  body=[(-4.34,4.34,-.74,6.54),(1.76,4.34,-3.76,-.7),(-4.34,1.76,-11.04,-3.6),(1.7,4.34,-11.04,-3.7),(-4.36,-4.18,-3.62,-.72)],flat=[(-5.9,-4.3,-.74,6.54),(1.76,4.34,6.5,7.5)],step=[(2.2,3.9,7.45,7.95,-.02,-.35),(-6.35,-5.86,.4,1.8,-.35,-.02)],
  low=[],
  path=[(3.05,8.2),(3.05,7.0)],back=[(-6.9,1.1),(-5.5,1.1),(-4.6,1.1)],wstep=[(2.1,4.0,7.4,8.1),(-6.5,-5.8,.3,1.9)],edge=[(-4.36,4.36,-11.06,6.56),(-5.95,-4.3,-.8,6.6),(1.7,4.4,6.5,7.55)],
  lamps=[(3.05,7.0,2.3,.6),(-5.1,2.9,2.2,.6)],park=[('car_classic',7.4,1.0,'#2f3a44',pi*0,.0)]),
 vien=dict(n='Vienna apartment house',D=17.6,gy=.45,dx=10.9,px=0,front=(0,7.4),drive=(-1.6,1.4),ground='lawn',yard='vien',lab=11.6,letter='mblack',
  body=[(-7.54,7.54,-5.44,5.44)],flat=[(-1.9,1.9,5.4,6.7),(-4.4,4.4,-8.6,-5.4)],step=[(-1.45,1.45,6.66,7.34,-.02,-.45),(-1.6,1.6,-9.24,-8.56,-.45,-.02)],
  low=[(-4.4,-4.2,-8.6,-5.4,0,1.1),(4.2,4.4,-8.6,-5.4,0,1.1)],
  path=[(0,7.0),(0,5.9)],back=[(0,-9.9),(0,-8.4),(0,-6.4)],wstep=[(-1.6,1.6,6.65,7.5),(-1.75,1.75,-9.4,-8.55)],edge=[(-7.56,7.56,-5.46,5.46),(-1.95,1.95,5.4,6.75),(-4.45,4.45,-8.65,-5.4)],
  lamps=[(0,6.1,2.7,.8),(0,-5.9,2.4,.6)],park=[('car_classic',10.9,.6,'#2f4a43',pi*0,.0)]),
 brown=dict(n='Brooklyn brownstone',D=20.2,gy=2.6,dx=12.6,px=1.95,front=(1.95,12.3),drive=(-1.6,1.4),ground='lawn',yard='brown',lab=11.6,letter='mblack',
  body=[(-3.3,3.3,-6.74,6.74)],flat=[(1.0,2.9,6.6,7.88),(-3.24,-.12,-8.7,-6.6)],step=[(1.0,2.9,7.84,11.76,-.02,-2.6)],
  low=[(.86,1.16,6.7,12.0,-2.6,1.0),(2.74,3.04,6.7,12.0,-2.6,1.0),(-3.3,-3.14,-8.72,-6.7,0,1.1),(-3.3,-.06,-8.74,-8.58,0,1.1),(-.24,-.06,-8.72,-6.7,0,1.1)]+[(x-.09,x+.09,-8.71,-8.53,-2.6,-.1) for x in(-3.18,-1.68,-.18)],
  path=[(1.95,7.7),(1.95,7.0)],back=[(.55,-10.4,-2.6),(.55,-7.2,-2.6)],wstep=[(.8,3.1,7.8,12.3),(-.1,3.4,-9.9,-6.7)],edge=[(-3.3,3.3,-6.7,6.7),(.9,3.0,6.6,12.0),(-.05,3.3,-9.75,-6.7)],
  lamps=[(1.95,7.1,2.9,.8),(.6,-7.2,-.5,.5)],park=[('car_classic',12.6,.6,'#3a2a24',pi*0,.0)]),
 chalet=dict(n='Swiss chalet',D=18.4,gy=.45,dx=9.4,px=.2,front=(.2,6.75),drive=(-1.6,1.4),ground='lawn',yard='chalet',lab=9.4,letter='mred',
  body=[(-5.7,5.7,-4.9,4.9)],flat=[(-1.1,1.5,4.7,6.0),(-5.4,-1.0,-7.6,-4.7)],step=[(-.6,1.0,5.95,6.65,-.02,-.45),(-3.9,-2.5,-8.25,-7.55,-.45,-.02)],low=[],
  path=[(.2,6.8),(.2,5.5)],back=[(-3.2,-9.0),(-3.2,-7.6),(-3.2,-6.2)],wstep=[(-.75,1.15,5.95,6.8),(-4.05,-2.35,-8.4,-7.5)],edge=[(-5.7,5.7,-4.9,4.9),(-1.2,1.6,4.7,6.1),(-5.5,-.9,-7.7,-4.7)],
  lamps=[(-.62,5.0,1.75,.6),(1.02,5.0,1.75,.6),(-3.72,-5.0,1.75,.5)],park=[('car_pickup',9.4,.6,'#7a2f28',pi*0,.0)]),
 spanish=dict(n='Spanish Revival house',D=18.4,gy=.45,dx=10.6,px=0,front=(0,6.15),drive=(-1.5,1.5),ground='lawn',yard='spanish',lab=9.2,letter='mblack',
  body=[(-7.02,-1.42,-5.12,5.02),(-1.42,7.02,-5.12,3.52),(-1.42,1.42,3.5,4.02),(-7.5,-7.0,1.8,2.6)],flat=[(-1.3,1.3,4.0,5.3),(1.44,7.16,3.5,5.62),(-1.0,6.0,-8.0,-5.1)],step=[(-.85,.85,5.25,5.95,-.02,-.45),(2.2,4.0,-8.65,-7.95,-.45,-.02)],
  low=[(1.44,1.80,5.2,5.62,0,2.4),(3.1,3.46,5.25,5.6,0,2.4),(5.0,5.36,5.25,5.6,0,2.4),(6.8,7.16,5.2,5.62,0,2.4)],
  path=[(0,6.1),(0,4.8)],back=[(3.1,-9.5),(3.1,-8.0),(3.1,-6.4)],wstep=[(-1.0,1.0,5.25,6.1),(2.05,4.15,-8.8,-7.9)],edge=[(-7.5,-1.3,-5.12,5.02),(-1.42,7.16,-5.12,5.62),(-1.1,6.1,-8.1,-5.1)],
  lamps=[(-.95,4.3,1.85,.7),(.95,4.3,1.85,.7),(4.3,4.6,2.5,.6),(4.05,-5.4,1.85,.6)],park=[('car_classic',10.6,.6,'#d8c7a0',pi*0,.0)]),
 finca=dict(n='Coffee farmhouse',D=18.4,gy=.45,dx=10.0,px=0,front=(0,5.85),drive=(-1.5,1.5),ground='lawn',yard='finca',lab=9.4,letter='mred',
  body=[(-6.54,6.54,-4.34,3.14)],flat=[(-6.54,6.54,3.1,4.92),(-6.4,1.0,-8.0,-4.3),(2.4,4.4,-5.5,-4.3)],step=[(-.9,.9,4.88,5.6,-.02,-.45),(-3.3,-1.9,-8.65,-7.95,-.45,-.02),(2.8,4.0,-6.15,-5.45,-.45,-.02)],
  low=[(-6.54,-2.0,4.74,4.92,0,1.),(2.0,6.54,4.74,4.92,0,1.),(-6.54,-6.38,3.1,4.92,0,1.),(6.38,6.54,3.1,4.92,0,1.)],
  path=[(0,5.7),(0,4.3)],back=[(-2.6,-9.4),(-2.6,-8.0),(-2.6,-6.2)],wstep=[(-1.05,1.05,4.88,5.75),(-3.45,-1.75,-8.8,-7.9),(2.65,4.15,-6.3,-5.4)],edge=[(-6.54,6.54,-4.34,4.92),(-6.5,1.1,-8.1,-4.3),(2.3,4.5,-5.6,-4.3)],
  lamps=[(-.78,3.4,1.75,.6),(.78,3.4,1.75,.6),(.10,-4.6,1.75,.5)],park=[('car_classic',10.0,.6,'#a8503f',pi*0,.0)]),
 palaf=dict(n='Stilt house',D=19.2,gy=1.35,dx=8.6,px=2.65,front=(2.65,8.05),drive=(-1.6,1.4),ground='lawn',yard='palaf',lab=9.6,letter="mblue",bb=[-6.1,4.9,-8.5,8.2],
  body=[(-4.84,4.84,-5.34,4.34)],flat=[(-6.05,4.84,-8.4,-5.3),(-6.05,-4.8,-8.4,-1.2),(1.4,3.9,4.3,5.9)],step=[(1.5,3.8,5.85,8.0,-.02,-1.35)],
  low=[(-6.05,4.84,-8.4,-8.25,0,1.),(4.70,4.84,-8.4,-5.3,0,1.),(-6.05,-5.9,-8.4,-1.2,0,1.),(-6.05,-4.8,-1.35,-1.2,0,1.),(1.4,1.54,4.3,5.9,0,1.),(3.76,3.9,4.3,5.9,0,1.)],
  path=[(2.65,8.2),(2.65,5.2)],back=[],wstep=[(1.4,3.9,5.85,8.15)],edge=[],
  lamps=[(1.95,4.6,1.75,.6),(3.42,4.6,1.75,.6),(-1.85,-5.6,1.75,.5)],park=[('car_classic',9.0,.6,'#4f7d9c',pi*0,.0)]),
 swah=dict(n='Swahili town house',D=20.2,gy=.45,dx=9.2,px=0,front=(0,10.35),drive=(-1.5,1.4),ground='desert',yard='swah',lab=9.6,letter='mdoor' if 0 else 'mterra',
  body=[(-5.74,5.74,-6.54,7.64)],flat=[(-2.14,2.14,7.6,9.3)],step=[(-1.2,1.2,9.26,9.98,-.02,-.45)],
  low=[],
  path=[(0,10.2),(0,8.6)],back=[],wstep=[(-1.35,1.35,9.26,10.15)],edge=[(-5.74,5.74,-6.54,7.64),(-2.2,2.2,7.6,9.3)],
  lamps=[(-1.36,7.85,2.1,.6),(1.36,7.85,2.1,.6)],park=[]),
 bauh=dict(n='Bauhaus house',D=18.0,gy=.45,dx=9.8,px=-.4,front=(-.4,6.4),drive=(-1.5,1.5),ground='lawn',yard='bauh',lab=9.2,letter='mdoor' if 0 else 'mblue',
  body=[(-6.14,-1.44,-3.14,4.34),(-1.44,6.14,-4.94,4.34)],flat=[(-1.5,1.7,4.3,5.7),(-1.2,6.14,-7.4,-4.9)],step=[(-1.1,.7,5.66,6.36,-.02,-.45),(1.8,4.6,-8.05,-7.35,-.45,-.02)],
  low=[],path=[(-.2,6.5),(-.2,5.2)],back=[(3.2,-8.8),(3.2,-7.4),(3.0,-5.6)],wstep=[(-1.25,.85,5.66,6.5),(1.65,4.75,-8.2,-7.3)],edge=[(-6.14,-1.44,-3.14,4.34),(-1.44,6.14,-4.94,4.34),(-1.6,1.8,4.3,5.8),(-1.3,6.2,-7.5,-4.9)],
  lamps=[(-1.12,4.55,2.05,.6)],park=[('car_classic',9.8,.6,'#2f3133',pi*0,.0)]),
 lhouse=dict(n='Lighthouse keeper’s house',D=18.4,gy=.60,dx=9.75,px=-2.26,front=(-2.26,6.85),drive=(-1.6,1.4),ground='lawn',yard='lhouse',lab=18.6,letter='mblack',
  body=[(-6.34,3.26,-4.54,4.04),(3.16,7.54,-.44,4.64)],flat=[(-6.24,3.12,3.9,5.84),(-1.0,2.66,-6.44,-4.4)],step=[(-2.90,-1.62,5.80,6.72,-.02,-.60),(1.0,2.2,-7.36,-6.40,-.60,-.02)],
  low=[(-6.18,-2.96,5.54,5.70,0,1.),(-1.56,3.12,5.54,5.70,0,1.),(-6.18,-6.02,4.0,5.7,0,1.),(-1.04,.92,-6.42,-6.26,0,1.),(-1.06,-.90,-6.4,-4.54,0,1.),(2.50,2.66,-6.4,-4.54,0,1.)],
  path=[(-2.26,6.6),(-2.26,4.9)],back=[(1.6,-8.0),(1.6,-6.8),(1.6,-5.3)],wstep=[(-3.0,-1.5,5.80,6.85),(.9,2.3,-7.5,-6.40)],edge=[(-6.34,3.26,-4.54,5.84),(3.16,7.54,-.44,4.64),(-1.0,2.66,-6.44,-4.4)],
  lamps=[(-3.08,4.3,2.2,.6),(-1.44,4.3,2.2,.6),(.82,-4.8,2.2,.5),(5.35,2.1,12.7,1.5)],park=[('car_classic',9.75,1.6,'#8fa9ad',pi*0,.0)]),
 paris=dict(n='Paris apartment house',D=18.4,gy=.45,dx=9.0,px=0,front=(0,7.0),drive=(-1.6,1.4),ground='lawn',yard='paris',lab=14.2,letter='mblack',
  body=[(-5.7,5.7,-6.5,5.7)],flat=[(-1.15,1.15,5.5,6.32),(-5.0,1.4,-9.2,-6.4)],step=[(-1.15,1.15,6.28,6.95,-.02,-.45),(-2.6,-.6,-9.85,-9.16,-.45,-.02)],low=[],
  path=[(0,6.8),(0,5.8)],back=[(-1.6,-10.2),(-1.0,-8.2),(-1.0,-5.6)],wstep=[(-1.2,1.2,6.28,7.05),(-2.7,-.5,-9.95,-9.16)],edge=[(-5.8,5.8,-6.5,5.8),(-1.2,1.2,5.5,6.9),(-5.0,1.4,-9.3,-6.4)],
  lamps=[(-1.42,5.8,2.1,.7),(1.42,5.8,2.1,.7),(-.45,-6.6,2.1,.5)],park=[('car_classic',9.0,.6,'#2c3a34',pi*0,.0)]),
 castle=dict(n='Storybook castle',D=18.35,gy=.45,dx=11.3,px=0,front=(0,6.75),drive=(-1.6,1.4),ground='lawn',yard='castle',lab=15.6,letter='mblack',
  body=[(-7.74,3.74,-5.94,-.58),(3.6,7.14,-5.94,.10),(-7.74,3.74,-.6,4.74),(3.58,8.04,.06,5.04),(-8.95,-7.6,4.2,5.9),(7.7,9.5,4.7,6.4)],flat=[(-1.15,1.15,4.7,6.12),(-3.62,.92,-8.6,-5.9)],step=[(-1.15,1.15,6.08,6.8,-.02,-.45),(-1.30,-.20,-9.25,-8.56,-.45,-.02)],
  low=[(-1.50,-1.10,4.78,6.05,0,.8),(1.10,1.50,4.78,6.05,0,.8),(-3.62,-3.32,-8.6,-5.94,0,.95),(.62,.92,-8.6,-5.94,0,.95),(-3.32,-1.35,-8.62,-8.34,0,.95),(-.15,.62,-8.62,-8.34,0,.95)],
  path=[(0,6.5),(0,5.4)],back=[(-.75,-9.5),(-.75,-7.6),(-.45,-5.0)],wstep=[(-1.25,1.25,6.08,6.9),(-1.4,-.1,-9.35,-8.56)],edge=[(-7.74,3.74,-5.94,4.74),(3.6,7.14,-5.94,.10),(3.58,8.04,.06,5.04),(-1.5,1.5,4.7,6.12),(-3.62,.92,-8.62,-5.9)],
  lamps=[(0,5.0,2.2,.8),(.35,-6.2,2.1,.5)],park=[('car_classic',11.3,.6,'#7a2430',pi*0,.0)],court=(-4.3,2.8,-16.2,-9.6)),
 seven=dict(n='Cedar house of 1974',D=18.6,gy=.45,dx=10.1,px=-1.12,front=(-1.12,6.9),drive=(-1.6,1.4),ground='lawn',yard='seven',lab=10.6,letter='mblack',
  body=[(-7.04,7.04,-4.54,4.54),(-9.74,-7.0,-4.54,1.74),(7.0,7.66,-.55,.55)],flat=[(-2.24,.54,4.5,6.2),(.27,6.93,-7.8,-4.5)],step=[(-1.95,-.30,6.2,6.85,-.02,-.45),(1.0,2.7,-8.45,-7.8,-.45,-.02)],
  low=[(.40,.54,4.5,6.1,-.45,2.62),(-2.2,-2.04,6.0,6.16,0,2.4),(3.62,3.78,-7.78,-7.58,0,2.4),(6.72,6.88,-7.78,-7.58,0,2.4),(3.74,6.76,-7.64,-7.16,0,.45)],
  path=[(-1.12,6.6),(-1.12,5.4)],back=[(1.85,-9.2),(1.85,-7.2),(3.1,-5.2)],wstep=[(-2.05,-.2,6.2,7.0),(.9,2.8,-8.6,-7.8)],edge=[(-7.04,7.04,-4.54,4.54),(-9.74,-7.0,-4.54,1.74),(-2.26,.56,4.5,6.24),(.25,6.95,-7.84,-4.5),(7.0,7.66,-.55,.55)],
  lamps=[(-.42,5.0,1.9,.7),(1.3,-4.9,1.9,.5),(4.9,-4.9,1.9,.5)],park=[('car_hatch',10.1,.6,'#b98a2a',pi*0,.0)],court=(-6.6,-2.2,-11.9,-7.7)),
 treeh=dict(n='Treehouse',D=19.6,gy=3.0,dx=8.9,px=0,front=(0,10.4),drive=(-1.6,1.4),ground='lawn',yard='treeh',lab=10.3,letter='mgreen',bb=[-4.9,5.5,-14.9,9.9],
  body=[],flat=[(-4.74,5.34,3.2,5.76),(-1.0,.2,-10.4,-3.2)],step=[(-.62,.62,5.72,9.86,-.02,-3.0)],
  low=[(-4.74,5.34,-3.34,3.34,-.55,5.4),(-2.74,1.54,-14.74,-10.26,-.55,5.2),(-4.74,-.68,5.62,5.74,-.2,1.05),(.68,5.34,5.62,5.74,-.2,1.05),(-4.74,-4.62,3.34,5.74,-.2,1.05),(5.22,5.34,3.34,5.74,-.2,1.05)]+[(s*.68-.05,s*.68+.05,z,z+1.03,-3.0-(z-5.74)*-0+0,1.05-(z-5.74)*.70) for s in(-1,1) for z in(5.74,6.77,7.80,8.83)]+[(x-.05,x+.05,-10.26,-3.34,-.4,1.1) for x in(-1.02,.22)]+[(x-.18,x+.18,z-.18,z+.18,-3.0,-.5) for x in(-4.1,-.9,1.9,4.7) for z in(-2.7,.3,2.9,5.2)]+[(x-.18,x+.18,z-.18,z+.18,-3.0,-.5) for x in(-2.2,.95) for z in(-14.1,-10.95)]+[(x-.14,x+.14,-6.94,-6.66,-3.0,-.4) for x in(-.95,.15)],
  path=[(0,5.4),(-.49,4.1)],back=[],wstep=[(-.8,.8,5.7,10.4)],edge=[(-.8,.8,9.75,10.35)],
  lamps=[(.42,3.6,1.75,.7),(.42,-3.6,1.75,.6),(-1.25,-10.0,1.75,.6)],park=[('car_sedan',8.9,.6,'#4f7a6a',pi*0,.0)]),
 tudor=dict(n='Tudor cottage',D=18.4,gy=.45,dx=9.7,px=.02,front=(.02,6.9),drive=(-1.6,1.4),ground='lawn',yard='tudor',lab=12.2,letter='mblack',
  body=[(-7.14,1.48,-4.14,3.54),(1.48,7.14,-6.74,5.40),(-1.44,1.48,3.54,5.04),(-3.60,-1.96,3.5,4.34)],flat=[(-1.44,1.48,5.0,6.3),(-7.14,1.48,-7.2,-4.1)],step=[(-1.22,1.38,6.26,6.95,-.02,-.45),(-1.6,-.3,-7.85,-7.16,-.45,-.02)],
  low=[(-7.14,-1.70,-7.2,-6.9,0,.55),(-7.14,-6.84,-7.2,-4.14,0,.55),(-.20,1.48,-7.2,-6.9,0,.55)]+[(x-.09,x+.09,-6.81,-6.63,0,2.4) for x in(-6.75,-4.95,-3.15)],
  path=[(.02,6.6),(.02,5.5)],back=[(-.95,-8.7),(-.95,-6.5),(-.6,-4.9)],wstep=[(-1.3,1.5,6.26,7.05),(-1.7,-.2,-7.95,-7.16)],edge=[(-7.14,1.48,-4.14,3.54),(1.44,7.14,-6.74,5.40),(-1.44,1.48,3.5,6.32),(-7.14,1.48,-7.22,-4.1),(-3.6,-1.96,3.5,4.34)],
  lamps=[(.02,5.4,2.6,.8),(-.6,-4.5,2.2,.6)],park=[('car_classic',9.7,.6,'#2c4a3a',pi*0,.0)],court=(-8.4,1.0,-16.0,-7.95)),
 cargo=dict(n='Container house',D=17.6,gy=.45,dx=8.9,px=-.3,front=(-.3,6.6),drive=(-1.6,1.4),ground='lawn',yard='cargo',lab=8.4,letter='mblack',
  body=[(-6.12,6.12,-2.46,2.46)],flat=[(-6.1,1.4,2.4,5.2),(-1.08,1.4,5.1,6.0),(-1.08,1.4,-6.0,-2.4)],step=[(-.95,1.27,5.95,6.7,-.02,-.45),(-4.9,-2.3,5.15,5.9,-.02,-.45),(-.94,1.26,-6.7,-5.95,-.45,-.02)],
  low=[(q*.88+.16-.06,q*.88+.16+.06,z-.06,z+.06,-.45,2.7) for q in(-1,1) for z in(-5.78,5.78)],
  path=[(-.3,6.3),(-.3,5.2),(-.35,3.0)],back=[(.0,-7.6),(0,-5.6),(-.35,-3.0)],wstep=[(-1.0,1.4,5.95,6.85),(-5.0,-2.2,5.15,6.0),(-1.0,1.35,-6.85,-5.95)],edge=[(-6.12,6.12,-2.46,2.46),(-6.12,-1.0,2.4,5.24),(-1.12,1.44,2.4,6.05),(-1.12,1.44,-6.05,-2.4)],
  lamps=[(.4,2.9,2.0,.6),(-5.4,2.9,2.0,.6),(.4,-2.9,2.0,.6)],park=[('car_hatch',8.9,.4,'#e0a52c',pi*0,.0)],court=(-7.4,7.2,-13.4,-7.0)),
 riad=dict(n='Moroccan courtyard house',D=19.2,gy=.30,dx=9.7,px=0,front=(0,9.05),drive=(-1.6,1.4),ground='desert',yard='riad',lab=10.4,letter='mterra',
  body=[(-7.14,7.14,-8.44,7.54)],flat=[(-1.7,1.7,7.5,8.5)],step=[(-1.3,1.3,8.45,8.85,-.02,-.30)],low=[],
  path=[(0,8.6),(0,7.9)],back=[],wstep=[(-1.75,1.75,7.5,8.95)],edge=[(-7.16,7.16,-8.46,7.56),(-1.75,1.75,7.5,8.6)],
  lamps=[(-1.62,7.85,2.17,.6),(1.62,7.85,2.17,.6)],park=[('car_classic',9.7,.6,'#3f6b5c',pi*0,.0)],court=(-6.6,6.8,-13.9,-9.3)),
 pomo=dict(n='Postmodern house',D=18.5,gy=.45,dx=10.4,px=0,front=(0,6.35),drive=(-1.5,1.4),ground='lawn',yard='pomo',lab=9.6,letter='mterra',
  body=[(-7.42,7.42,-4.82,3.82),(1.82,7.42,-7.22,-4.8)],flat=[(-2.3,2.3,3.7,5.7),(-7.34,1.8,-7.3,-4.7)],step=[(-1.2,1.2,5.65,6.3,-.02,-.45),(-1.8,1.3,-7.95,-7.25,-.45,-.02)],
  low=[(x-.38,x+.38,4.90,5.66,0,3.) for x in(-1.78,1.78)]+[(-7.36,-2.0,-7.32,-7.06,0,.5),(1.3,1.8,-7.32,-6.94,0,.6)],
  path=[(0,6.1),(0,4.6)],back=[(-.3,-8.7),(-.3,-7.0),(-.95,-5.5)],wstep=[(-1.3,1.3,5.65,6.5),(-1.9,1.4,-8.1,-7.25)],edge=[(-7.36,7.36,-4.76,3.76),(1.88,7.36,-7.16,-4.7),(-2.35,2.35,3.7,5.75),(-7.38,1.9,-7.36,-4.7)],
  lamps=[(0,4.5,2.5,.6),(-.95,-4.95,2.4,.6)],park=[('car_hatch',10.4,.4,'#c9483c',pi*0,.0)],court=(-7.0,4.4,-14.8,-9.4)),
 glas=dict(n='Glasgow house',D=18.3,gy=.45,dx=10.9,px=-1.0,front=(-1.0,6.75),drive=(-1.5,1.4),ground='lawn',yard='glas',lab=11.4,letter='mslate',
  body=[(-8.12,1.9,-4.72,3.72),(1.9,8.12,-7.52,5.62),(-8.76,-8.1,-.65,1.05)],flat=[(-8.0,.25,3.7,5.9),(-8.0,1.7,-7.6,-4.7)],step=[(-1.95,-.05,5.85,6.5,-.02,-.45),(-1.75,-.30,-8.2,-7.55,-.45,-.02)],
  low=[(.10,1.95,3.7,5.55,-.45,7.),(-8.02,-2.0,5.62,5.92,0,.6),(-8.02,-7.72,3.7,5.9,0,.6),(-.03,.27,5.6,5.94,0,.8),(-8.02,-1.95,-7.62,-7.32,0,.6),(-8.02,-7.72,-7.6,-4.7,0,.6),(-.12,1.72,-7.62,-7.32,0,.6),(1.42,1.72,-7.6,-4.7,0,.6),(-2.25,-2.05,5.2,5.4,0,2.6),(0,.2,5.2,5.4,0,2.6)],
  path=[(-1.0,6.3),(-1.0,4.6)],back=[(-1.0,-8.9),(-1.0,-7.2),(-1.0,-5.6)],wstep=[(-2.05,.05,5.85,6.7),(-1.85,-.2,-8.35,-7.5)],edge=[(-8.14,1.92,-4.74,3.74),(1.88,8.14,-7.54,5.64),(-8.8,-8.1,-.7,1.1),(-8.05,.3,3.7,5.95),(-8.05,1.75,-7.65,-4.7)],
  lamps=[(-.95,4.4,2.5,.6),(-.95,-4.9,2.4,.6)],park=[('car_classic',10.9,.4,'#3f4a5a',pi*0,.0)],court=(-7.2,4.6,-14.6,-9.2)),
 greek=dict(n='Greek Revival house',D=19.9,gy=.62,dx=10.3,px=0,front=(0,9.45),drive=(-1.5,1.4),ground='lawn',yard='greek',lab=11.9,letter='mgreen',
  body=[(-6.64,6.64,-5.2,5.2),(-5.04,5.04,-10.54,-5.2)],flat=[(-6.64,6.64,5.16,8.3),(-4.0,-1.4,-12.3,-10.5)],step=[(-1.55,1.55,8.25,9.2,-.02,-.62),(-3.5,-1.9,-13.2,-12.25,-.62,-.02)],
  low=[(-2.1,-1.58,8.3,9.45,-.62,.05),(1.58,2.1,8.3,9.45,-.62,.05),(-4.0,-3.82,-12.3,-10.55,0,1.),(-1.58,-1.4,-12.3,-10.55,0,1.),(-4.0,-3.55,-12.3,-12.1,0,1.),(-1.85,-1.4,-12.3,-12.1,0,1.)]+[(x-.36,x+.36,7.54,8.26,0,6.) for x in(-6.22,-3.73,-1.24,1.24,3.73,6.22)],
  path=[(0,8.9),(0,7.0)],back=[(-2.7,-13.8),(-2.7,-11.9),(-2.7,-10.9)],wstep=[(-1.65,1.65,8.2,9.35),(-3.6,-1.8,-13.35,-12.2)],edge=[(-6.66,6.66,-5.2,8.35),(-5.06,5.06,-10.56,-5.2),(-4.05,-1.35,-12.35,-10.5)],
  lamps=[(0,6.6,5.5,.9),(-2.7,-10.8,2.4,.6)],park=[('car_sedan',10.3,.6,'#3f5a4a',pi*0,.0)],court=(-.3,6.2,-14.4,-10.9)),
 barca=dict(n='Barcelona apartment house',D=19.8,gy=.45,dx=11.2,px=0,front=(0,8.35),drive=(-1.5,1.4),ground='lawn',yard='barca',lab=12.4,letter='mred',
  body=[(-9.15,9.15,-6.25,6.25)],flat=[(-1.7,1.7,6.2,7.6)],step=[(-1.5,1.5,7.5,8.15,-.02,-.45)],low=[],
  path=[(0,7.9),(0,6.8)],back=[],wstep=[(-1.6,1.6,7.5,8.3)],edge=[(-9.3,9.3,-6.6,6.6),(-1.8,1.8,6.5,7.6)],
  lamps=[(-1.62,6.6,2.0,.6),(1.62,6.6,2.0,.6)],park=[('car_sedan',11.2,.6,'#8a3f3a',pi*0,.0)],court=(-6.4,6.4,-13.6,-8.4)))
Q=LOTS[LOT];OFF=DRV-Q['dx'];Z0_=SIDE*OFF   # the lot runs along the road; the house's own x runs the same way on the right and the other way on the left
H=dict({LOT:(SIDE*Q['D'],Z0_,-SIDE*90,Q['n'])});GY[LOT]=Q['gy'];FRONT[LOT]=Q['front'];HALF=13.32;IN,BK=6.83,35.4
LOTI=dict(yard=[-HALF-OFF+.4,HALF-OFF-.4,Q['D']-BK+.4,Q['D']-IN],fence=[-HALF-OFF+.8,HALF-OFF-.8,Q['D']-BK+.8,Q['D']-IN-.5,Q['px'],Q['dx'],2.0],bb=[*Q['bb'],Q['lab']] if 'bb' in Q else [min(e_[0] for e_ in Q['edge']),max(e_[1] for e_ in Q['edge']),min(e_[2] for e_ in Q['edge']),max(e_[3] for e_ in Q['edge']),Q['lab']]);at(LOT);d=pickle.load(open(S+f'ext_{LOT}.pkl','rb'))
for p in d['planes']:plane(*p[:9],step=.07)
for mt,P,N,F,C_ in d['trim']:
    if C_ is None:verts(mt,P,N,F,{'ext':'ext.4','skin':'ext.0','trenc':'ext.1'}.get(mt,''));continue
    P,N,F=map(np.asarray,(P,N,F));c_=np.asarray(C_,float)[:,:3][F].mean(1);k_=min(7,len(np.unique((c_*12).round(),axis=0)));lb,ct=cv2.kmeans(c_.astype('f4'),k_,None,(3,40,1e-4),4,cv2.KMEANS_PP_CENTERS)[1:]   # painted ornament: a few flat colors
    for j in range(k_):
        u_,v_=np.unique(F[lb[:,0]==j],return_inverse=True)
        if len(u_):verts('#%02x%02x%02x'%tuple(int(round(v*255)) for v in np.clip(ct[j],0,1)),P[u_],N[u_],v_.reshape(-1,3))
for g in d['glass']:wpane(*[int(g[0]),*map(float,g[1:])])
_CAT={e['id']:e for e in json.load(open('site/catalog.json'))};_DR=[r for r in json.load(open(f'site/start_{LOT}.json'))['i'] if r[1].startswith('dr')]
for w,a,b,lo,hi,z in d['xd']:   # each front door in the kind and color of the one that hangs there
    r_=next((r for r in _DR if abs(r[3][0 if w in(0,2) else 2]-(a+b)/2)<.35 and abs(r[3][2 if w in(0,2) else 0]-z)<.45 and abs(r[3][1]-lo)<.5),None);leaf(w,a,b,lo,hi,z,('#d9562f' if r_[1].startswith('drcn') and not r_[2] else '#54331d' if r_[1].startswith('drtu') and not r_[2] else '#5b3620' if r_[1].startswith('drbst') and not r_[2] else '#6f4128' if r_[1].startswith('drria') and not r_[2] else r_[2] or _CAT[r_[1]].get('t',['#8a6446'])[0]) if r_ else 'doorw',glass=(r_[1][:5] in('drgla','drvnd','drsho','drtug','drbrn','dramb','drcsg','drpgl','drlhg') or r_[1][:6]=='drbstw') if r_ else b-a>1.3)
for w,a,b,lo,hi,z in d['xw']:frame(w,a,b,lo,hi,z,.13)
# ---------- the land
wob=lambda t,k:.55*sin(t*.55+k)+.35*sin(t*1.27+2.1*k)+.18*sin(t*2.9+k*3.3)
ts=np.linspace(0,1,60);xs=IN+.15+(BK-IN-.9)*ts;zs=np.linspace(-HALF+.9,HALF-.9,60)
ring=[(SIDE*x,-HALF+.95+wob(x,1.)) for x in xs]+[(SIDE*(BK-.9+.8*wob(z,2.)),z) for z in zs]+[(SIDE*x,HALF-.95+wob(x,3.)) for x in xs[::-1]]+[(SIDE*IN,z) for z in(HALF-1.2,-HALF+1.2)]
LAND=Polygon(ring).buffer(0);GR=(min(SIDE*(IN-.4),SIDE*(BK+.6)),-HALF-.4,max(SIDE*(IN-.4),SIDE*(BK+.6)),HALF+.4)
R_=rot(H[LOT][2]);w2=lambda x,z:(R_@[x,0,z])[[0,2]]+[H[LOT][0],H[LOT][1]]
quad_=lambda x0,x1,z0,z1:Polygon([w2(a,b) for a,b in((x0,z0),(x1,z0),(x1,z1),(x0,z1))])
f=w2(*Q['front']);e=np.array([SIDE*IN,f[1]]);PTHL=LineString([f+(f-e)/np.linalg.norm(f-e)*.25,(f[0]*.45+e[0]*.55,f[1]*.5+e[1]*.5),e]) if abs(f[1]-e[1])>.8 else LineString([f+(f-e)/np.linalg.norm(f-e)*.25,e])
HILL=None
if 'road' in Q:   # land that rises: a height for every half meter, the winding road and the level places cut into it (u: away from the street, v: along it)
    from scipy.interpolate import CubicSpline
    p=np.array(Q['road'],float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];RS=np.linspace(0,t[-1],160);RD=np.c_[CubicSpline(t,p[:,0])(RS),CubicSpline(t,p[:,1])(RS)];RS=np.r_[0,np.cumsum(np.linalg.norm(np.diff(RD,axis=0),axis=1))];q_=np.clip((RS-Q['rise'][0])/(Q['rise'][1]-Q['rise'][0]),0,1);RH=Q['top']*(.75*q_+.25*q_*q_*(3-2*q_))
    st_=.25;HU=np.arange(IN-.33,BK+.42,st_);HV=np.arange(-HALF-.1,HALF+.12,st_);UU,VV=np.meshgrid(HU,HV);dd=np.hypot(UU[...,None]-RD[:,0],VV[...,None]-RD[:,1]);k_=dd.argmin(-1);dr=dd.min(-1);fix=np.full(UU.shape,np.nan);fix[dr<1.75]=RH[k_][dr<1.75]
    lv=np.zeros(UU.shape,bool)
    for a,b,c,d_ in Q['level']:lv|=(UU>a)&(UU<b)&(VV>c)&(VV<d_)
    fix[lv&~(dr<1.75)]=Q['top'];fix[(UU<IN+.35)|(UU>BK-.1)|(abs(VV)>HALF-.35)]=0
    hh=np.where(np.isnan(fix),1.5,fix)
    for _ in range(6000):m=(np.roll(hh,1,0)+np.roll(hh,-1,0)+np.roll(hh,1,1)+np.roll(hh,-1,1))/4;hh=np.where(np.isnan(fix),m,fix)
    from scipy.ndimage import distance_transform_edt,gaussian_filter as gf_
    away=np.clip(distance_transform_edt(np.isnan(fix))*st_/1.6,0,1);n_=gf_(np.random.default_rng(4).normal(size=hh.shape),5);n_/=n_.std();hh+=away*n_*.13
    for a,b,h_,sa,sb in Q['bumps']:hh+=away*h_*np.exp(-((UU-a)/sa)**2-((VV-b)/sb)**2)
    hh=np.where(np.isnan(fix),hh,gf_(hh,.8));hh=np.where((UU<IN+.35)|(UU>BK-.1)|(abs(VV)>HALF-.35),-.08,hh)
    from scipy.interpolate import RegularGridInterpolator
    HF=RegularGridInterpolator((HV[::2],HU[::2]),hh[::2,::2],bounds_error=False,fill_value=None);HILL=lambda x,z:HF(np.stack([np.clip(SIDE*np.asarray(z,float),HV[0],HV[::2][-1]),np.clip(SIDE*np.asarray(x,float),HU[0],HU[::2][-1])],-1))
    f=np.array([SIDE*(Q['D']-Q['front'][1]),f[1]])
HY=lambda x,z:float(np.ravel(HILL(x,z))[0]) if HILL else 0.
def on(x,z,fn,*a,**k):   # whatever fn makes at ground level goes up to where the land is
    n={q:len(v) for q,v in VT.items()};fn(x,z,*a,**k);y=HY(x,z)
    for q,v in VT.items():
        for i in range(n.get(q,0),len(v)):P=np.array(v[i][0],float);P[:,1]+=y;v[i]=(P,*v[i][1:])
pads=[PTHL.buffer(.8,cap_style=2,join_style=1)];st0=[q for q in Q['step'] if q[0]-.1<Q['front'][0]<q[1]+.1 and abs(q[3]-Q['front'][1])<.8]
if st0 and 'road' not in Q:a,b,_,c=st0[0][:4];pads.append(quad_(a-.12,b+.12,c-.25,max(c+1.0,Q['front'][1]+.55)))   # a landing as wide as the steps
dz,dw=Q['drive'];a=w2(Q['dx'],dz-.12);drives=[LineString([a,(SIDE*IN,SIDE*DRV)]).buffer(dw,cap_style=2)]
if HILL:a,b,c,d_=Q['apron'];drives=[LineString([(SIDE*u,SIDE*v) for u,v in RD]).buffer(dw,cap_style=2),Polygon([(SIDE*u,SIDE*v) for u,v in((a,c),(b,c),(b,d_),(a,d_))])]
DOOR[LOT]=[float(f[0]),float(f[1])];c=loc((0,0,0));LAB[LOT]=[float(c[0]),Q['lab']+GY[LOT],float(c[2])]
WK_STEP={LOT:Q['wstep']};g=unary_union([quad_(*r) for r in Q['edge']]);EDGE={LOT:(g,g.buffer(.42,join_style=2).difference(g.buffer(-.3)))}
pv=unary_union([*pads,*drives]);edge=EDGE[LOT][1].difference(pv);NOG=unary_union([LAND,pv,edge]) if Q['ground']!='meadow' else unary_union([pv,edge,g])
cur[:]=['',np.eye(3),np.zeros(3)]
if not HILL:flat(Q['ground'],LAND.difference(g.buffer(-.4)),.022);flat('bed',edge,.04) if Q['ground']!='desert' else None;flat('walk',unary_union(pads),.055);flat('drive',unary_union(drives),.05)
clear=unary_union([pv.buffer(.5),g.buffer(.55)]+[quad_(s[0]-.35,s[1]+.35,s[2]-.8,s[3]+.8) for s in Q['wstep']])
free=lambda x,z,r:LAND.contains(Point(x,z).buffer(r*.6)) and not clear.intersects(Point(x,z).buffer(r))
TK=[]   # what is taken
def place(n,r,x0=IN,x1=BK,tries=60,test=lambda x,z:True):
    out=[]
    for _ in range(n*tries):
        if len(out)>=n:break
        x=SIDE*rnd.uniform(x0,x1);z=rnd.uniform(-HALF,HALF)
        if free(x,z,r) and test(x,z) and all(np.hypot(x-a,z-b)>r+c for a,b,c in TK):out.append((x,z));TK.append((x,z,r))
    return out
def tris(m,P,N,F,t=None):verts(m,P,N,F,'',t,False,'')
def rib(m,pts,n=9,k=.16):   # a ribbed column: every other line of the tube stands out
    P=[];N=[];F=[];pts=np.array(pts,float);q=2*n
    for i,p in enumerate(pts):
        d_=pts[min(i+1,len(pts)-1),:3]-pts[max(i-1,0),:3];d_/=np.linalg.norm(d_);u=np.cross(d_,[0,0,1] if abs(d_[2])<.9 else [1,0,0]);u/=np.linalg.norm(u);v=np.cross(d_,u)
        for j in range(q):t=2*pi*j/q;o=u*cos(t)+v*sin(t);P.append(p[:3]+o*p[3]*(1 if j%2 else 1-k));N.append(o)
    for i in range(len(pts)-1):
        for j in range(q):a=i*q+j;b=i*q+(j+1)%q;F+=[[a,b,b+q],[a,b+q,a+q]]
    m0=len(P);P.append(pts[-1,:3]+(pts[-1,:3]-pts[-2,:3])*.25);N.append([0,1,0]);F+=[[m0-q+j,m0-q+(j+1)%q,m0] for j in range(q)];P,N,F=map(np.array,(P,N,F));T=np.where(np.arange(len(P))%2,.75,.35)
    a=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=np.where(((a*N[F].mean(1)).sum(1)<0)[:,None],F[:,::-1],F);tris(m,P,N,F,T)
def saguaro(x,z,h_=4.2,arms=2):
    r=.20+.018*h_;ys=np.array([0,.08,.5,.8,.93,1.])*h_;rs_=np.array([.82,.9,1.,.95,.72,.34])*r;rib('cactus',[(x,y-.05,z,q) for y,q in zip(ys,rs_)],11);SOL.append(['c',x,z,r])
    for i in range(arms):
        a=rnd.uniform(0,.9)+i*pi*(1.0 if arms<3 else .7);y0=h_*rnd.uniform(.32,.5);l=.42+.1*rnd.random();up=h_*rnd.uniform(.22,.38);c,s=cos(a),sin(a);w=r*.68
        rib('cactus',[(x+c*r*.6,y0,z+s*r*.6,w*.8),(x+c*(r+l*.5),y0+.02,z+s*(r+l*.5),w),(x+c*(r+l*.9),y0+.14,z+s*(r+l*.9),w),(x+c*(r+l),y0+.42,z+s*(r+l),w),(x+c*(r+l),y0+.3+up*.8,z+s*(r+l),w*.94),(x+c*(r+l),y0+.36+up,z+s*(r+l),w*.45)],9)
def barrel(x,z,r=.26):
    rib('cactus',[(x,-.03,z,r*.72),(x,r*.35,z,r*.98),(x,r*.9,z,r*1.02),(x,r*1.45,z,r*.78),(x,r*1.65,z,r*.34)],11,.12)
    for i in range(7):a=i*.9;leaves('leafC',(x+cos(a)*r*.2,r*1.72,z+sin(a)*r*.2),(.03,.02,.03),2,.035,h='')
def agave(x,z,s=.55,m='agave'):
    P=[];N=[];F=[];T=[]
    for i in range(30):
        a=i*2.39996;e=.25+1.0*(1-i/30)**1.2*.95;o=np.array([cos(a)*sin(e),cos(e),sin(a)*sin(e)]);sd=np.array([-sin(a),0,cos(a)]);L_=s*(.75+.4*(1-i/40));w=L_*.13;b=np.array([x,.02,z]);k=len(P);n_=np.cross(sd,o);n_*=np.sign(n_[1]) or 1
        P+=[b-sd*w*.6,b+sd*w*.6,b+o*L_*.45+sd*w-n_*w*.12,b+o*L_*.45-n_*w*.45,b+o*L_*.45-sd*w-n_*w*.12,b+o*L_+n_*L_*.05];N+=[n_-sd*.4,n_+sd*.4,n_+sd*.5,n_,n_-sd*.5,n_];F+=[[k,k+1,k+3],[k+1,k+2,k+3],[k,k+3,k+4],[k+4,k+3,k+5],[k+3,k+2,k+5]];T+=[.3,.3,.5,.4,.5,.9]
    P,N,F=np.array(P),np.array(N),np.array(F);F=np.r_[F,F[:,::-1]+len(P)];tris(m,np.r_[P,P],np.r_[N,-N*.6],F,np.r_[T,T])
def pear(x,z,s=.24):   # prickly pear: flat pads one on another
    def pad(c,a,tilt,r,lv):
        u=np.array([cos(a),0,sin(a)]);n_=np.array([-sin(a),0,cos(a)]);up=np.array([0,cos(tilt),0])+u*sin(tilt);wd=np.cross(up,n_);P=[];N=[];m_=12
        for q in(1,-1):
            k0=len(P);P.append(c+up*r+n_*q*r*.16);N.append(n_*q)
            for j in range(m_):t=2*pi*j/m_;P.append(c+up*r*(1+cos(t))+wd*sin(t)*r*.72);N.append(n_*q*.6+up*cos(t)*.6+wd*sin(t)*.6)
        F=[]
        for q in(0,1):
            for j in range(m_):f_=[q*(m_+1),q*(m_+1)+1+j,q*(m_+1)+1+(j+1)%m_];F.append(f_)
        P=np.array(P);N=np.array(N);F=np.array(F);v=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=np.where(((v*N[F].mean(1)).sum(1)<0)[:,None],F[:,::-1],F);tris('pearc',P,N,F,np.full(len(P),.35+.2*lv))
        if lv<2:
            for j in range(2 if lv else 3):pad(c+up*r*1.8+wd*r*(j-.8)*.45,a+rnd.uniform(-.9,.9),tilt+rnd.uniform(-.5,.5),r*rnd.uniform(.72,.9),lv+1)
        elif rnd.random()<.6:leaves('leafC',c+up*r*2.03,(.02,.02,.02),2,.045,h='')
    for i in range(4):a=rnd.uniform(0,2*pi);pad(np.array([x+cos(a)*s*.8,-.05,z+sin(a)*s*.8]),rnd.uniform(0,pi),rnd.uniform(-.25,.25),s*rnd.uniform(.6,.8),0)
def ocotillo(x,z,h_=2.6):
    for i in range(12):
        a=i*2*pi/12+rnd.uniform(-.2,.2);l=rnd.uniform(.5,.95);hh=h_*rnd.uniform(.8,1.05);pts=[(x+cos(a)*l*t**1.3,hh*t-.03,z+sin(a)*l*t**1.3,.017*(1-.55*t)) for t in np.linspace(0,1,5)];cyl('ocot',pts,5,local=False,h='');p=pts[-1];leaves('leafC',(p[0],p[1]+.05,p[2]),(.03,.11,.03),7,.05,h='')
        for q in pts[1:4]:leaves('leafA',q[:3],(.05,.24,.05),6,.035,h='')
def rock(x,z,r,y=0.,sq=.62,m='rock'):   # a boulder
    n=9 if m!='granr' else 9+int(r*5);P=[];k=rnd.uniform(0,9,3);a=rnd.uniform(0,pi);cut=[]
    if m=='granr':v_=rnd.normal(size=(11,3));v_/=np.linalg.norm(v_,axis=1,keepdims=True);cut=list(zip(v_,rnd.uniform(.66,.98,11)))
    for i in range(n+1):
        for j in range(2*n):
            t=pi*i/n;p=2*pi*j/(2*n);q=np.array([sin(t)*cos(p),cos(t),sin(t)*sin(p)]);q=np.sign(q)*np.abs(q)**.82;f_=1+.16*sin(q[0]*3.1+k[0])+.13*sin(q[2]*4.3+k[1])+.10*sin(q[1]*5+k[2])
            if cut:e_=q/np.linalg.norm(q);f_=min([1.12]+[d_/(e_@v_) for v_,d_ in cut if e_@v_>.2])/np.linalg.norm(q)*(1+.025*sin(e_[0]*13+k[0])+.02*sin(e_[1]*17+k[1]))
            P.append(q*r*f_*[1.15,sq,.9])
    P=np.array(P)@rot(a*180/pi).T+[x,y+r*sq*.45,z];F=[]
    for i in range(n):
        for j in range(2*n):b=i*2*n+j;c=i*2*n+(j+1)%(2*n);F+=[[b,c+2*n,b+2*n],[b,c,c+2*n]]
    F=np.array(F);N=np.zeros_like(P);v=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);[np.add.at(N,F[:,i],v) for i in range(3)];c=P.mean(0);N*=np.where(((P-c)*N).sum(1)<0,-1,1)[:,None];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;F=np.where(((v*N[F].mean(1)).sum(1)<0)[:,None],F[:,::-1],F);tris(m,P,N,F,.5)
    if r>.3:SOL.append(['c',x,z,r*.9])
def paloverde(x,z,hh=4.2):
    for k in range(5):
        a=k*2*pi/5+rnd.uniform(-.3,.3);l=hh*.34;p=[(x,-.05,z,.10),(x+cos(a)*l*.22,hh*.24,z+sin(a)*l*.22,.075),(x+cos(a)*l*.6,hh*.52,z+sin(a)*l*.6,.05),(x+cos(a)*l,hh*.74,z+sin(a)*l,.022)];cyl('verde',p,7,local=False,h='');leaves('leafY',(x+cos(a)*l*.95,hh*.76,z+sin(a)*l*.95),(hh*.20,hh*.13,hh*.20),150,.13,h='')
    leaves('leafY',(x,hh*.86,z),(hh*.24,hh*.14,hh*.24),170,.13,h='');SOL.append(['c',x,z,.3])
def desert():
    front=lambda x,z:abs(x)<Q['D']-6
    paloverde(*[p for p in place(1,1.6,9.5,13,test=lambda x,z:abs(z)<11 and SIDE*z<0)][0],4.3)
    for x,z in place(1,1.6,27,32):paloverde(x,z,4.6)
    for h_,k,a,b in((4.4,3,8.5,12.5),(3.0,1,8.5,13),(4.9,2,28,34),(3.6,2,28,34),(2.2,0,27,34)):
        for x,z in place(1,.8,a,b):saguaro(x,z,h_,k)
    for x,z in place(3,.75,8,13)+place(3,.75,27,34):ocotillo(x,z,rnd.uniform(2.0,2.7))
    for x,z in place(9,.42,7.6,14)+place(9,.42,26,34):agave(x,z,rnd.uniform(.42,.68))
    for x,z in place(6,.36,7.6,14)+place(6,.36,26,34):barrel(x,z,rnd.uniform(.18,.30))
    for x,z in place(4,.6,7.8,14)+place(5,.6,26,34):pear(x,z,rnd.uniform(.20,.28))
    for x,z in place(5,.8,8,14)+place(6,.9,26,34):r=rnd.uniform(.35,.62);rock(x,z,r);rock(x+r*1.1,z+r*.5,r*.5);rock(x-r*.5,z+r*.95,r*.34)
    for i in range(170):   # small stones along the ragged edge of the desert, and a few within
        if i<120:p=LAND.exterior.interpolate(rnd.uniform(0,LAND.exterior.length));x,z=p.x+rnd.uniform(-.25,.25),p.y+rnd.uniform(-.25,.25)
        else:x,z=SIDE*rnd.uniform(IN+1,BK-1),rnd.uniform(-HALF+1.5,HALF-1.5)
        if SIDE*x<IN+.25 or pv.buffer(.1).contains(Point(x,z)) or g.buffer(.3).contains(Point(x,z)):continue
        rock(x,z,rnd.uniform(.06,.17),0,.7)
    P=EDGE[LOT][0].buffer(.18,join_style=2).exterior
    at(LOT)
    for x in np.arange(-2.75,.5,.62):p=loc((x,.16,4.2));k=len(VT);agave(p[0],p[2],.34);v=VT[('','','agave')][-1];v[0][:,1]+=p[1]-.02   # the planter
    cur[:]=['',np.eye(3),np.zeros(3)]
def fan(m,P,F,N,t=.5):P,F,N=np.array(P,float),np.array(F),np.array(N,float);F=np.r_[F,F[:,::-1]+len(P)];tris(m,np.r_[P,P],np.r_[N,N],F,np.r_[t,t] if np.ndim(t) else t)
def tuft(x,z,h_=.5,n=13,m='mgrass'):   # a clump of long grass
    P=[];N=[];F=[];T=[]
    for i in range(n):
        a=rnd.uniform(0,2*pi);l=h_*rnd.uniform(.65,1.15);b=rnd.uniform(.25,.6)*l;o=np.array([cos(a),0,sin(a)]);sd=np.array([-sin(a),0,cos(a)])*.013;c=np.array([x,-.01,z])+o*rnd.uniform(0,.09);k=len(P);P+=[c-sd,c+sd,c+o*b*.35+[0,l*.62,0]+sd*.8,c+o*b*.35+[0,l*.62,0]-sd*.8,c+o*b+[0,l,0]];N+=[[0,1,0]]*5;F+=[[k,k+1,k+2],[k,k+2,k+3],[k+3,k+2,k+4]];T+=[.2,.2,.6,.6,1.]
    fan(m,P,F,N,np.array(T))
def flower(x,z,h_,m,r=.035):
    w=rnd.uniform(-.06,.06,2);c=np.array([x+w[0],h_,z+w[1]]);fan('mgrass',[(x-.006,0,z),(x+.006,0,z),tuple(c)],[[0,1,2]],[[0,1,0]]*3);n=6;P=[c+[0,-.006,0]];tl=rnd.uniform(-.35,.35,2)
    for j in range(2*n):t=pi*j/n;q=r*(1 if j%2 else .45);P.append(c+[cos(t)*q,.010+(cos(t)*tl[0]+sin(t)*tl[1])*q,sin(t)*q])
    fan(m,P,[[0,1+j,1+(j+1)%(2*n)] for j in range(2*n)],[[0,1,0]]*len(P));P=[c+[0,.022,0]]+[c+[cos(j*pi/2.5)*r*.3,.008,sin(j*pi/2.5)*r*.3] for j in range(5)];tris('flowY',np.array(P),np.array([[0,1.,0]]*6),np.array([[0,1+(j+1)%5,1+j] for j in range(5)]),.5)
def birch(x,z,hh=6.4):
    y=hh*.4;w=rnd.uniform(-.2,.2,2);cyl('birch',[(x,-.1,z,.12),(x+w[0]*.5,y,z+w[1]*.5,.095),(x+w[0],hh*.75,z+w[1],.05),(x+w[0],hh*.97,z+w[1],.015)],9,local=False,h='')
    for i in range(11):q=rnd.uniform(.05,.72)*hh;a=rnd.uniform(0,2*pi);r=.118-.06*q/hh;B('black',.012,.018,.07*rnd.uniform(.6,1.4),(x+w[0]*q/hh*.9+cos(a)*r,q,z+w[1]*q/hh*.9+sin(a)*r),ry=-a)
    for k in range(9):
        a=k*2.4;f=.34+.065*k;l=hh*.20*(1.25-f*.75);c=(x+w[0]*f+cos(a)*l,hh*f+l*.45,z+w[1]*f+sin(a)*l);cyl('birch',[(x+w[0]*f,hh*f-.1,z+w[1]*f,.028),(*c,.01)],5,local=False,h='');leaves('leafY' if k%4==3 else 'leafA',c,(l*.62,l*.75,l*.62),62,.16,h='')
    leaves('leafA',(x+w[0],hh*.95,z+w[1]),(hh*.07,hh*.09,hh*.07),60,.15,h='');SOL.append(['c',x,z,.22])
def meadow():
    for x,z in [p for p in place(2,1.8,24,33)]+place(1,1.6,9.5,14,test=lambda x,z:SIDE*z<-3)+place(2,1.5,15,24,test=lambda x,z:abs(z)>7.5):birch(x,z,rnd.uniform(5.6,7.4))
    # a ring of stones for the fire, with stumps to sit on
    fx=place(1,2.3,24.5,29,test=lambda x,z:abs(z)<8)
    for x,z in fx:
        for i in range(10):a=i*2*pi/10;rock(x+cos(a)*.52,z+sin(a)*.52,.13,0,.8,'stonec')
        for i in range(3):a=i*2.1;cyl('bark',[(x+cos(a)*.30,.06,z+sin(a)*.30,.05),(x-cos(a)*.18,.24,z-sin(a)*.18,.045)],7,local=False,h='')
        for i in range(5):a=.4+i*2*pi/5;p=(x+cos(a)*1.55,z+sin(a)*1.55);cyl('bark',[(p[0],-.02,p[1],.21),(p[0],.40,p[1],.19)],11,local=False,h='');B('cedarc',.25,.012,.25,(p[0],.405,p[1]),ry=a);SOL.append(['c',*p,.22])
        SOL.append(['c',x,z,.6])
    CLR=clear.buffer(-.1);dens=lambda x,z:sin(x*.55+1.3)+sin(z*.48+.4)+.6*sin(x*1.3-z*.9)   # it grows in drifts
    for i in range(2600):
        x,z=SIDE*rnd.uniform(IN+.3,BK-1.2),rnd.uniform(-HALF+1,HALF-1);q=dens(x,z)
        if q<-.5+rnd.uniform(-.5,.5) or not LAND.contains(Point(x,z)) or CLR.contains(Point(x,z)) or any(np.hypot(x-a,z-b)<2.0 for a,b in fx):continue
        if i%3==0:tuft(x,z,rnd.uniform(.32,.66),9)
        elif q>.0 or i%4==0:
            m=('flowW','flowB','flowR','flowY','flowW','flowB')[int(sin(x*.4)*1.5+cos(z*.5)*1.5+3+rnd.uniform(-.8,.8))%6]   # each kind mostly in its own patch
            for _ in range(int(rnd.integers(2,5))):flower(x+rnd.normal()*.22,z+rnd.normal()*.22,rnd.uniform(.26,.52),m,rnd.uniform(.042,.068))
    for x,z in place(5,.7,8,33):r=rnd.uniform(.22,.42);rock(x,z,r,0,.6,'stonec')
    at(LOT)   # pots and herbs by the steps, a stack of firewood along the side
    for i in range(4):
        for j in range(9-i):p=loc((1.86,-.62+.075+.125*i,-3.9+.145*j+.07*i));e=loc((2.24,-.62+.075+.125*i,-3.9+.145*j+.07*i));cyl('bark',[(*p,.062),(*e,.062)],7,local=False,h='')
    cur[:]=['',np.eye(3),np.zeros(3)]
def churchyard():
    # a low wall of field stones along the sidewalk, open at the path and the drive
    gaps=[(min(a,b),max(a,b)) for a,b in((PTHL.coords[-1][1]-1.25,PTHL.coords[-1][1]+1.25),(SIDE*DRV-1.95,SIDE*DRV+1.95))];x=SIDE*(IN+.75);z=-HALF+1.3;row=0
    while z<HALF-1.3:
        l=rnd.uniform(.34,.62)
        if not any(a<z+l and z<b for a,b in gaps):
            for j in range(3):h=.19;w=l*rnd.uniform(.94,1.0);B('stonec',.40+rnd.uniform(-.03,.05),h-.012,w-.015,(x+rnd.uniform(-.015,.015),h*(j+.5)-.02,z+l/2+(.12 if j==1 else 0)))
            B('stonec',.50,.07,l-.01,(x,.60,z+l/2))
        z+=l
    ends=[-HALF+1.3,*sorted(v for q in gaps for v in q),HALF-1.3]
    for a,b in zip(ends[::2],ends[1::2]):
        if b-a>.4:SOL.append(['b',x-.25,x+.25,a,b]) if WALLB else [SOL.append(['c',x,q,.28]) for q in np.arange(a+.2,b,.5)]
    for q in gaps:
        for v in q:B('stonec',.56,.95,.50,(x,.455,v+(-.22 if v==q[0] else .22)));B('stonec',.68,.09,.62,(x,.965,v+(-.22 if v==q[0] else .22)));SOL.append(['c',x,v+(-.22 if v==q[0] else .22),.34])
    for a,z in place(1,2.6,11,17,test=lambda x,z:SIDE*(z-Z0_)<-6):tree(a,z,8.6,'leafA',1.25)
    for a,z in place(2,2.0,28,33,test=lambda x,z:abs(z)>5):tree(a,z,7.6,'leafA',1.1)
    for a,z in place(1,1.6,9.5,14):tree(a,z,5.6,'leafP' if 0 else 'leafA',.8)
    at(LOT);bed(LOT,-4.2,-2.0,7.75) if 0 else None
    for x0,x1,z in((-4.2,-2.1,8.15),(2.1,4.2,8.15)):bed(LOT,x0,x1,z)
    cur[:]=['',np.eye(3),np.zeros(3)]
    for k in range(150):   # daisies in the grass
        x,z=SIDE*rnd.uniform(IN+1.5,BK-1.2),rnd.uniform(-HALF+1,HALF-1)
        if sin(x*.7)+sin(z*.6)>.7 and LAND.contains(Point(x,z)) and not clear.contains(Point(x,z)):flower(x,z,rnd.uniform(.08,.14),'flowW',.03)
def pine(x,z,hh=8.,R=None):   # a tall fir: rings of drooping branches, smaller and smaller
    R=R or hh*.27;cyl('bark',[(x,-.4,z,.030*hh),(x,hh*.5,z,.015*hh),(x,hh*.93,z,.008)],8,local=False,h='');n=round(hh*2.0);P=[];N=[];F=[];T=[]
    for i in range(n):
        t=i/(n-1);y=hh*(.10+.87*t);r=R*(1-t)**.72+.13;k=max(4,round(11*(1-t)+4));a0=i*2.4
        for j in range(k):
            a=a0+2*pi*j/k+rnd.uniform(-.2,.2);r_=r*rnd.uniform(.80,1.12);o=np.array([cos(a),0,sin(a)]);w=r_*.36+.07;sd=np.array([-sin(a),0,cos(a)])*w;tl=rnd.uniform(-.25,.25);dr_=r_*(rnd.uniform(.40,.62)+.75*t*t);c=np.array([x,y+rnd.uniform(-.08,.08),z]);b=len(P);p1=c+o*r_-[0,dr_,0];u_=np.array([0,w*tl,0])
            P+=[c-sd-u_,c+sd+u_,p1+sd+u_,p1-sd-u_];q_=o*.8+[0,.62,0];N+=[q_-sd/w*.4,q_+sd/w*.4,q_+sd/w*.3+o*.3,q_-sd/w*.3+o*.3];F+=[[b,b+1,b+2],[b,b+2,b+3]];v=rnd.uniform(.05,.6);T+=[v*.5,v*.5,v+.35,v+.35]
    for a in(0,1.57):o=np.array([cos(a),0,sin(a)])*.17;b=len(P);c=np.array([x,hh*.90,z]);P+=[c-o,c+o,c+o+[0,.10*hh,0],c-o+[0,.10*hh,0]];N+=[[0,1,0]]*4;F+=[[b,b+1,b+2],[b,b+2,b+3]];T+=[.6]*4
    verts('leafN',P,N,F,'',T,False,'');SOL.append(['c',x,z,.05*hh])
def schoolyard():
    # a brick wall with iron railings along the sidewalk, tall piers with stone balls at the gate and the drive
    y0=PTHL.coords[-1][1];gaps=sorted([(y0-1.3,y0+1.3),(SIDE*DRV-1.95,SIDE*DRV+1.95)]);x=SIDE*(IN+.75);ends=[-HALF+1.2,*[v for q in gaps for v in q],HALF-1.2]
    for a,b in zip(ends[::2],ends[1::2]):
        L_=b-a
        if L_<.5:continue
        c=(a+b)/2;B('brickt',.30,.50,L_,(x,.23,c),div=1.2);B('stonec',.40,.07,L_,(x,.515,c),div=1.2)
        for y in(.68,1.16):B('iron',.025,.028,L_,(x,y,c),div=1.5)
        for z in np.linspace(a+.30,b-.30,max(2,round((L_-.6)/.17))):B('iron',.016,.68,.016,(x,.89,z))
        SOL.append(['b',x-.2,x+.2,a,b]) if WALLB else [SOL.append(['c',x,q,.26]) for q in np.arange(a+.2,b,.45)]
    for i,q in enumerate(gaps):
        big=min(q,key=lambda v:abs(v-y0))<y0+1.4 and abs((q[0]+q[1])/2-y0)<.1
        for v in q:
            z=v+(-.24 if v==q[0] else .24);h_=1.72 if big else 1.30;B('stonec',.60,.12,.60,(x,.05,z));B('brickt',.48,h_,.48,(x,h_/2,z),div=.8);B('stonec',.60,.09,.60,(x,h_+.045,z));B('stonec',.34,.06,.34,(x,h_+.12,z));SOL.append(['c',x,z,.36])
            cyl('stonec',[(x,h_+.14,z,.05),(x,h_+.19,z,.13),(x,h_+.28,z,.17),(x,h_+.37,z,.13),(x,h_+.44,z,.02)],14,local=False,h='')
    for z in(ends[0],ends[-1]):B('brickt',.48,1.2,.48,(x,.6,z),div=.8);B('stonec',.60,.09,.60,(x,1.245,z));SOL.append(['c',x,z,.36])
    # the play court behind the school, with its lines
    x0,x1,z0,z1=Q['court'];q=quad_(x0,x1,z0,z1);flat('road',q,.045);P=lambda x,z:np.array([w2(x,z)[0],0,w2(x,z)[1]])
    def line(ax,az,bx,bz,w=.05):
        a,b=P(ax,az),P(bx,bz);l=np.hypot(*(b-a)[[0,2]]);n=max(1,int(l/1.2))
        for i in range(n):m=a+(b-a)*(i+.5)/n;B('white',l/n+.004,.012,w,(m[0],.050,m[2]),ry=-np.arctan2(b[2]-a[2],b[0]-a[0]))
    A,B_,C_,D_=x0+.35,x1-.35,z0+.35,z1-.35
    for l in((A,C_,B_,C_),(A,D_,B_,D_),(A,C_,A,D_),(B_,C_,B_,D_)):line(*l)
    zc=(C_+D_)/2;line(A,zc-1.2,A+3.4,zc-1.2);line(A,zc+1.2,A+3.4,zc+1.2);line(A+3.4,zc-1.2,A+3.4,zc+1.2)
    p=[(A+3.4+1.2*sin(t),zc-1.2*cos(t)) for t in np.linspace(0,pi,15)];[line(*a,*b) for a,b in zip(p[:-1],p[1:])]
    # big old trees, shrubs under the windows
    CT=q.buffer(.7);tst=lambda f:lambda x,z:f(x,z) and not CT.contains(Point(x,z))
    for a,z in place(1,2.2,9.6,13,test=tst(lambda x,z:SIDE*(z-Z0_)<-5.5)):tree(a,z,9.6,'leafA',1.35)
    for a,z in place(1,1.6,9.4,12.4,test=tst(lambda x,z:1.6<SIDE*(z-Z0_)<7)):tree(a,z,6.2,'leafY',.9)
    for a,z in place(1,2.0,16,27,test=tst(lambda x,z:SIDE*(z-Z0_)<-8.8)):tree(a,z,8.8,'leafA',1.2)
    for a,z in place(1,1.8,29,33.5,test=tst(lambda x,z:SIDE*(z-Z0_)>6.4)):tree(a,z,8.0,'leafA',1.1)
    for x0,x1 in((-6.2,-1.9),(2.1,6.4)):bed(LOT,x0,x1,5.72)
    cur[:]=['',np.eye(3),np.zeros(3)]
def mountain():
    w=lambda u,v:(SIDE*u,SIDE*v)
    # the land itself, then the road laid over it
    A,B_=np.meshgrid(HU[::2],HV[::2]);n1,n2=A.shape;Z=hh[::2,::2];P=np.c_[SIDE*A.ravel(),Z.ravel(),SIDE*B_.ravel()];i=np.arange(n1*n2).reshape(n1,n2);q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);F=np.r_[q[:,[0,1,2]],q[:,[0,2,3]]]
    def soil(m,P,F):
        v=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=np.where((v[:,1]<0)[:,None],F[:,::-1],F);v*=np.where(v[:,1]<0,-1,1)[:,None];N=np.zeros_like(P);[np.add.at(N,F[:,j],v) for j in range(3)];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;SOIL.setdefault(m,[]).append((P,N,F))
    soil('alpine',P,F)
    d=np.gradient(RD,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);nr=np.c_[-d[:,1],d[:,0]];cs=np.array([-1.35,-1.1,0,1.1,1.35]);cy=np.array([-.10,.035,.07,.035,-.10]);k=np.arange(0,len(RD),2);P=np.array([[SIDE*(RD[i,0]+nr[i,0]*c),RH[i]+y,SIDE*(RD[i,1]+nr[i,1]*c)] for i in k for c,y in zip(cs,cy)]);F=[]
    for i in range(len(k)-1):
        for j in range(4):b=i*5+j;F+=[[b,b+1,b+6],[b,b+6,b+5]]
    soil('gravel',P,np.array(F));a,b,c,e=Q['apron'];top=Q['top'];o=[(a,c),(b,c),(b,e),(a,e)];m=[(a+.3,c+.3),(b-.3,c+.3),(b-.3,e-.3),(a+.3,e-.3)];P=np.array([[SIDE*u,top-.08,SIDE*v] for u,v in o]+[[SIDE*u,top+.045,SIDE*v] for u,v in m]);soil('gravel',P,np.array([[4,5,6],[4,6,7]]+[t for i in range(4) for t in([i,(i+1)%4,4+(i+1)%4],[i,4+(i+1)%4,4+i])]))
    # steps of round timbers straight up from the sidewalk, across the road twice
    L=PTHL.length;road=drives[0].buffer(.12);s_=.35;x0,z0=PTHL.coords[-1];x1,z1=PTHL.coords[0];an=np.arctan2(z1-z0,x1-x0);last=None
    while s_<L-.1:
        p=PTHL.interpolate(L-s_);s_+=.40
        if road.contains(p):continue
        c_,q_=cos(an),sin(an);y=max(HY(p.x+c_*.36,p.y+q_*.36),HY(p.x,p.y))+.03;B('packed',.46,.40,1.14,(p.x+c_*.19,y-.20,p.y+q_*.19),ry=-an);cyl('cedarc',[(p.x+q_*.64,y-.03,p.y-c_*.64,.085),(p.x-q_*.64,y-.03,p.y+c_*.64,.085)],7,local=False,h='')
    # a low rail of logs where the road runs along the drop
    g_=[]
    for i in range(0,len(RD)):
        if RS[i]<9 or RS[i]>40 or (g_ and RS[i]-g_[-1][3]<1.9):continue
        q=RD[i]+nr[i]*(1.72 if True else 0)*(1 if (RD[i]+nr[i]*1.7-[0,0])[0]<RD[i,0] or RD[i,1]<-9.2 else -1)
        if RD[i,1]<-9.2:c_=np.array([14.4,-8.0]);v_=RD[i]-c_;q=RD[i]+v_/np.linalg.norm(v_)*1.62
        elif abs(q[0]-RD[i,0])<.4:continue
        else:q=RD[i]+np.array([-1.66 if RD[i,0]<14.4 else -1.66,0])
        x,z=w(*q)
        if PTHL.distance(Point(x,z))<1.05:g_.append((None,0,0,RS[i]));continue
        y=float(RH[i]);g_.append((x,y,z,RS[i]))
    for a_,b_ in zip(g_[:-1],g_[1:]):
        if a_[0] is not None:cyl('bark',[(a_[0],a_[1]-.5,a_[2],.10),(a_[0],a_[1]+.62,a_[2],.095)],8,local=False,h='');SOL.append(['c',a_[0],a_[2],.16])
        if a_[0] is not None and b_[0] is not None:
            cyl('cedarc',[(a_[0],a_[1]+.50,a_[2],.075),(b_[0],b_[1]+.50,b_[2],.075)],8,local=False,h='')
            for t in(.25,.5,.75):SOL.append(['c',a_[0]+(b_[0]-a_[0])*t,a_[2]+(b_[2]-a_[2])*t,.2])
    # crags at the back and down the sides, boulders on the banks
    for u,v,r in((33.6,5.2,1.7),(34.0,8.2,2.1),(33.0,10.9,1.5),(31.6,8.2,1.1),(34.4,2.6,1.2),(34.3,-9.0,1.4),(33.4,-11.4,1.5),(34.6,-6.3,1.0),(30.6,12.1,1.0),(27.2,12.0,.9),(24.3,11.9,1.0),(21.0,11.9,.85),(17.6,10.6,.9),(14.2,10.2,.7),(31.2,-11.6,1.1),(27.9,-11.3,.9),(24.6,-11.8,1.1),(21.2,-11.5,.8),(18.6,-11.6,1.0),(9.6,-10.6,.9),(8.5,-6.6,.6),(14.2,-4.6,.75),(14.3,-6.9,.6),(14.0,2.4,.8),(14.1,5.6,.95),(13.7,7.9,.6),(8.6,4.6,.55)):
        x,z=w(u+rnd.uniform(-.2,.2),v+rnd.uniform(-.2,.2))
        if pv.buffer(r*.55).contains(Point(x,z)):continue
        y=HY(x,z);rock(x,z,r,y-r*.22,.85 if r>1 else .7,'granr');a=rnd.uniform(0,6);q=(x+cos(a)*r,z+sin(a)*r)
        if not pv.buffer(r*.4).contains(Point(*q)):rock(*q,r*.45,HY(*q)-.05,.7,'granr')
        TK.append((x,z,r))
    for u,v,h_ in((33.2,-11.7,8.6),(34.6,3.9,6.4),(34.8,.4,9.0),(33.7,12.1,8.0),(28.6,-12.5,8.0),(22.6,-11.9,7.2),(29.0,12.0,6.6),(9.2,-9.0,6.4),(14.6,8.6 if 0 else -2.2,4.6),(9.0,11.6,7.4),(13.2,11.6,6.4),(16.0,-12.3,6.8),(8.4,-12.0,5.2),(19.2,12.2,5.6),(34.4,-3.6 if 0 else 6.7,6.8)):
        x,z=w(u,v)
        if pv.buffer(1.0).contains(Point(x,z)) or g.buffer(1.1).contains(Point(x,z)):print('no room for a tree',u,v);continue
        on(x,z,pine,h_);TK.append((x,z,1.0))
    dens=lambda x,z:sin(x*.55+1.3)+sin(z*.48+.4)+.6*sin(x*1.3-z*.9);CLR=clear.buffer(-.25)
    for i in range(1500):
        u,v=rnd.uniform(IN+.6,BK-1.4),rnd.uniform(-HALF+.8,HALF-.8);x,z=w(u,v);q=dens(x,z)
        if q<rnd.uniform(-.6,.5) or CLR.contains(Point(x,z)):continue
        if i%3:on(x,z,tuft,rnd.uniform(.22,.5),7)
        else:
            m=('flowB','flowW','flowY','flowR')[int(sin(x*.4)*1.5+cos(z*.5)*1.5+3+rnd.uniform(-.8,.8))%4]
            for _ in range(int(rnd.integers(1,4))):x_,z_=x+rnd.normal()*.2,z+rnd.normal()*.2;on(x_,z_,flower,rnd.uniform(.18,.36),m,rnd.uniform(.035,.055))
def patioyard():
    # a low wall of the same stone along the sidewalk, rising and falling, with mosaic buds on the gate posts
    at(LOT);y0=PTHL.coords[-1][1];gaps=sorted([(y0-1.35,y0+1.35),(SIDE*DRV-1.95,SIDE*DRV+1.95)]);x=SIDE*(IN+.80);ends=[-HALF+1.2,*[v for q in gaps for v in q],HALF-1.2];sm_=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
    for a,b in zip(ends[::2],ends[1::2]):
        if b-a<.6:continue
        n=max(8,round((b-a)/.22));t=np.linspace(a,b,n+1);h=.62+.13*np.sin(t*1.5+.8)+.22*(sm_(a+1.1,a,t)+sm_(b-1.1,b,t));w=.15+.03*np.sin(t*2.3);cx=x+.10*np.sin(t*.9);th=np.linspace(0,pi,9);P=[];
        for i in range(n+1):
            q=[(1.25,-.04),(1.,.12)]+[(np.cos(k),1-.20*(1-np.sin(k)**.8)) for k in th]+[(-1.,.12),(-1.25,-.04)];P+=[[cx[i]+u*w[i],v if v<.2 else v*h[i],t[i]] for u,v in q]
        P=np.array(P);m=len(P)//(n+1);i=np.arange(len(P)).reshape(n+1,m);A,B_,Q_,D_=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.concatenate([np.c_[A,B_,Q_],np.c_[A,Q_,D_]]);nn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);o=P[F].mean(1)-np.c_[np.interp(P[F].mean(1)[:,2],t,cx),np.full(len(F),.25),P[F].mean(1)[:,2]]
        if (nn*o).sum()<0:F=F[:,::-1];nn=-nn
        N=np.zeros_like(P);[np.add.at(N,F[:,k],nn) for k in range(3)];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;verts('skin',P,N,F,'ext.0',local=False)
        for j in range(int((b-a)/.8)+1):SOL.append(['c',float(x),float(min(a+.3+.8*j,b-.2)),.30])
        for e in(a,b):
            k=np.linspace(0,2*pi,21);pr=[(.24,-.04),(.21,.3),(.19,.8),(.21,1.02),(.24,1.08)];bud=[(.20,1.08),(.27,1.20),(.25,1.36),(.13,1.52),(.02,1.60)]
            for mt,key,R_ in(('skin','ext.0',pr),('trenc','ext.1',bud)):
                P=np.array([[x+.03*np.sin(e*.9)+r*np.cos(c),y,e+r*np.sin(c)] for r,y in R_ for c in k]);i=np.arange(len(P)).reshape(len(R_),21);A,B_,Q_,D_=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.concatenate([np.c_[A,Q_,B_],np.c_[A,D_,Q_]]);nn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);o=P[F].mean(1)-[x,0,e];o[:,1]=0
                if (nn*o).sum()<0:F=F[:,::-1];nn=-nn
                N=np.zeros_like(P);[np.add.at(N,F[:,q],nn) for q in range(3)];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;verts(mt,P,N,F,key,local=False)
    for x0,x1 in((-8.8,-2.6),(2.6,8.8)):bed(LOT,x0,x1,7.0)
    cur[:]=['',np.eye(3),np.zeros(3)];q=quad_(*Q['court']);flat('walk',q,.04)
def decoyard():
    # a low white wall that curls in at the gates, a painted line along it, one round rail on top, clipped hedge behind
    at(LOT);y0=PTHL.coords[-1][1];gaps=sorted([(y0-1.25,y0+1.25),(SIDE*DRV-1.85,SIDE*DRV+1.85)]);x=SIDE*(IN+.70);ends=[-HALF+1.2,*[v for q in gaps for v in q],HALF-1.2];r=.75
    def ext_(mt,key,c,o0,o1,h0,h1):   # a band along the bent line c, standing between two offsets and two heights
        d=np.gradient(c,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);nn=np.c_[d[:,1],-d[:,0]];n=len(c);a=np.c_[(c+nn*o0)[:,0],np.full(n,h0),(c+nn*o0)[:,1]];b=np.c_[(c+nn*o1)[:,0],np.full(n,h0),(c+nn*o1)[:,1]];U=np.array([0,h1-h0,0]);N3=np.c_[nn[:,0],0*nn[:,0],nn[:,1]];up=np.tile((0,1.,0),(n,1));i=np.arange(n-1);S_=[(a,a+U,-N3 if o1>o0 else N3),(b,b+U,N3 if o1>o0 else -N3),(a+U,b+U,up)]
        for e,s in((0,-1),(n-1,1)):t=np.array([d[e,0],0,d[e,1]])*s;S_.append((np.array([a[e],a[e]+U]),np.array([b[e],b[e]+U]),np.tile(t,(2,1))))
        for p,q,m in S_:
            k=len(p);j=np.arange(k-1);V=np.r_[p,q];F=np.r_[np.c_[j,j+1,j+k+1],np.c_[j,j+k+1,j+k]];M=np.r_[m,m];e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);F=np.where(((e*M[F[:,0]]).sum(1)<0)[:,None],F[:,::-1],F);verts(mt,V,M,F,key,local=False)
    for a,b in zip(ends[::2],ends[1::2]):
        if b-a<.9:continue
        rr=min(r,(b-a)*.45);A=[(x+SIDE*rr*(1-np.cos(q)) if a>-HALF+1.3 else x,a+rr*(1-np.sin(q)) if a>-HALF+1.3 else a+rr*(1-q/(pi/2))) for q in np.linspace(0,pi/2,8)][::-1] if 0 else [(x+SIDE*rr*(1-np.sin(q)),a+rr*(1-np.cos(q))) for q in np.linspace(0,pi/2,8)];B2=[(x+SIDE*rr*(1-np.sin(q)),b-rr*(1-np.cos(q))) for q in np.linspace(pi/2,0,8)];M=[(x,v) for v in np.linspace(a+rr,b-rr,max(2,int((b-a-2*rr)/.6)+2))[1:-1]];c=np.array(A+M+B2)
        ext_('skin','ext.0',c,-.11,.11,-.03,.50);ext_('white','',c,-.15,.15,.50,.56)
        for h in(.24,.34):ext_('ext','ext.4',c,.105,.13,h,h+.045);ext_('ext','ext.4',c,-.105,-.13,h,h+.045)
        pts=[(p[0],.80,p[1],.022) for p in c];cyl('white',pts,8,local=False,h='')
        for q in c[[0,7,*range(9,len(c)-8,2),len(c)-8,-1]]:cyl('white',[(q[0],.55,q[1],.016),(q[0],.80,q[1],.016)],7,local=False,h='')
        SOL.extend([['c',float(p[0]),float(p[1]),.24] for p in c])
        for v in np.arange(a+rr+.25,b-rr,.42):leaves('leafB',np.array([x+SIDE*.62,.30,v]),(.24,.26,.26),16,.13,h='');leaves('leafF',np.array([x+SIDE*.62,.44,v]),(.22,.16,.24),9,.12,h='')
    for x0,x1 in((-8.6,-2.4),(2.4,8.6)):bed(LOT,x0,x1,7.05)
    cur[:]=['',np.eye(3),np.zeros(3)];q=quad_(*Q['court']);flat('walk',q,.04);CT=q.buffer(.8);tst=lambda f:lambda x,z:f(x,z) and not CT.contains(Point(x,z))
    for a,z in place(1,2.0,9.4,13.5,test=tst(lambda x,z:SIDE*(z-Z0_)<-7)):tree(a,z,6.4,'leafP' if 0 else 'leafA',.95)
    for a,z in place(3,2.0,28.5,33.5,test=tst(lambda x,z:True)):tree(a,z,7.4,'leafA',1.05)
def greekyard():
    # a white picket fence with an urn on every gate post, big shade trees, box-edged beds, a gravel court behind
    cur[:]=['',np.eye(3),np.zeros(3)];x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.3,y0+1.3),(SIDE*DRV-1.8,SIDE*DRV+1.8)]);ends=[-HALF+1.0,*[v for q in gaps for v in q],HALF-1.0];P=[];N=[];F=[]
    def picket(z,h):   # a pointed board: front, back, the two edges, the two slopes
        a=.038;t=.011;q=np.array([(-a,.05),(a,.05),(a,h-.05),(0,h),(-a,h-.05)])
        for s in(-1,1):k=len(P);P.extend([[x+s*t,v,z+u] for u,v in q]);N.extend([[s,0,0]]*5);f=[[k,k+1,k+2],[k,k+2,k+3],[k,k+3,k+4]];F.extend(f if s<0 else [g_[::-1] for g_ in f])
        for (i,j),n in(((1,2),(0,0,1)),((2,3),(0,.6,.8)),((3,4),(0,.6,-.8)),((4,0),(0,0,-1))):k=len(P);P.extend([[x-t,q[i][1],z+q[i][0]],[x+t,q[i][1],z+q[i][0]],[x+t,q[j][1],z+q[j][0]],[x-t,q[j][1],z+q[j][0]]]);N.extend([n]*4);F.extend([[k,k+2,k+1],[k,k+3,k+2]])
    for a,b in zip(ends[::2],ends[1::2]):
        if b-a<.7:continue
        n=max(1,round((b-a)/2.3));l=(b-a)/n
        for i in range(n+1):
            z=a+l*i;big=(i==0 and a>-HALF+1.1) or (i==n and b<HALF-1.1);w=.20 if big else .12;h=1.18 if big else 1.0;B('white',w,h,w,(x,h/2-.02,z));B('white',w+.06,.05,w+.06,(x,h,z));SOL.append(['c',float(x),float(z),.2])
            if big:cyl('white',[(x,h+.02,z,.05),(x,h+.07,z,.028),(x,h+.13,z,.07),(x,h+.24,z,.095),(x,h+.27,z,.10),(x,h+.33,z,.055),(x,h+.40,z,.018),(x,h+.44,z,.004)],14,local=False,h='')
        for i in range(n):
            z0=a+l*i+.10;m=round((l-.20)/.135)
            for y in(.26,.72):B('white',.035,.07,l-.24,(x+SIDE*.030,y,a+l*(i+.5)),div=.6)
            for j in range(m):u=(j+.5)/m;picket(z0+(l-.20)*u,.90-.10*np.sin(u*pi))
            for j in range(4):SOL.append(['c',float(x),float(z0+(l-.2)*(j+.5)/4),.24])
    P,N,F=np.array(P,float),np.array(N,float),np.array(F);e=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=np.where(((e*N[F[:,0]]).sum(1)<0)[:,None],F[:,::-1],F);verts('white',P,N/np.linalg.norm(N,axis=1,keepdims=True),F,'',local=False)
    at(LOT)
    for x0,x1 in((-6.5,-2.4),(2.4,6.5)):bed(LOT,x0,x1,8.95)
    cur[:]=['',np.eye(3),np.zeros(3)];q=quad_(*Q['court']);flat('gravel',q,.04);CT=q.buffer(.8);tst=lambda f:lambda x,z:f(x,z) and not CT.contains(Point(x,z))
    x0,x1,z0,z1=Q['court']   # low clipped box round the court, open toward the stoop
    for a,b,c,d in((x0,z0-.35,x1+.35,z0-.35),(x1+.35,z0-.35,x1+.35,z1-.2)):
        n=int(np.hypot(c-a,d-b)/.40)
        for i in range(n):t=(i+.5)/n;g_=w2(a+(c-a)*t,b+(d-b)*t);leaves('leafB',np.array([g_[0],.22,g_[1]]),(.24,.24,.24),20,.12,h='');SOL.append(['c',float(g_[0]),float(g_[1]),.24]) if i%2==0 else None
    for a,z in place(1,2.0,9.4,13.0,test=tst(lambda x,z:SIDE*(z-Z0_)<-7.5)):tree(a,z,8.2,'leafA',1.2)
    for a,z in place(1,2.0,14,20,test=tst(lambda x,z:SIDE*(z-Z0_)<-9)):tree(a,z,7.6,'leafA',1.1)
    for a,z in place(2,2.0,29.5,33.5,test=tst(lambda x,z:True)):tree(a,z,8.0,'leafA',1.15)
def glasyard():
    # a low rough-cast wall with a stone top and square stepped gate posts, clipped yew balls and heather along it, a square garden of beds behind
    cur[:]=[LOT,np.eye(3),np.zeros(3)];x=SIDE*(IN+.66);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.25,y0+1.25),(SIDE*DRV-1.85,SIDE*DRV+1.85)]);ends=[-HALF+1.0,*[v for q in gaps for v in q],HALF-1.0]
    for a,b in zip(ends[::2],ends[1::2]):
        if b-a<.7:continue
        n=max(1,round((b-a)/.8));l=(b-a)/n
        for i in range(n):z=a+l*(i+.5);[B('skin',.26,.28,l+.004,(x,.11+.28*j,z),key='ext.0') for j in range(2)];B('ext',.36,.07,l+.004,(x,.565,z),key='ext.4');SOL.extend([['c',float(x),float(z+q*l/4),.28] for q in(-1,1)])
        for z,e in((a,a>-HALF+1.1),(b,b<HALF-1.1)):
            h=1.25 if e else .72;B('skin',.44,h,.44,(x,h/2-.03,z),key='ext.0')
            for w,k,t in(((.56,0,.07),(.40,.07,.07),(.24,.14,.07)) if e else ((.54,0,.07),)):B('ext',w,t,w,(x,h-.03+k+t/2,z),key='ext.4')
            if e:[B('black',.452,.07,.07,(x,h-.20-.14*j,z+u*.11)) for j in range(2) for u in(-1,1)]
            SOL.append(['c',float(x),float(z),.33])
        for z in np.arange(a+.75,b-.5,1.25):
            leaves('leafB',np.array([x+SIDE*.78,.42,z]),(.36,.40,.36),46,.13,h='')
            if z+.62<b-.4:leaves('leafF',np.array([x+SIDE*.72,.20,z+.62]),(.30,.20,.30),26,.11,h='')
    at(LOT)
    bed(LOT,-7.4,-2.6,6.55,kinds=('leafF','leafB','leafF'));bed(LOT,3.0,7.6,6.25,kinds=('leafB','leafF','leafB'))
    # behind: a gravel square cut into four beds
    cur[:]=['',np.eye(3),np.zeros(3)];x0,x1,z0,z1=Q['court'];q=quad_(x0,x1,z0,z1);cx,cz=(x0+x1)/2,(z0+z1)/2;hx_,hz=(x1-x0)/2,(z1-z0)/2;bd=[quad_(cx+a*(hx_*.56)-hx_*.30,cx+a*(hx_*.56)+hx_*.30,cz+b*(hz*.56)-hz*.28,cz+b*(hz*.56)+hz*.28) for a in(-1,1) for b in(-1,1)];flat('gravel',q.difference(unary_union(bd)),.04)
    for k,(a,b) in enumerate([(a,b) for a in(-1,1) for b in(-1,1)]):
        flat('bed',bd[k],.05);u0,v0=cx+a*hx_*.56,cz+b*hz*.56
        for i in range(5):
            for j in range(3):g_=w2(u0+(i-2)*hx_*.125,v0+(j-1)*hz*.17);c=(i==2 and j==1);leaves('leafB' if (i+j)%2 or c else 'leafF',np.array([g_[0],.55 if c else .24,g_[1]]),(.36,.46,.36) if c else (.27,.22,.27),44 if c else 20,.13,h='')
        g_=w2(u0,v0);SOL.append(['c',float(g_[0]),float(g_[1]),.7])
    CT=q.buffer(.8);tst=lambda f:lambda x,z:f(x,z) and not CT.contains(Point(x,z))
    for a,z in place(1,2.0,9.4,13.0,test=tst(lambda x,z:SIDE*(z-Z0_)<-10.5)):tree(a,z,6.6,'leafA',1.)
    for a,z in place(3,2.0,28.5,33.5,test=tst(lambda x,z:True)):tree(a,z,7.6,'leafA',1.1)
def millyard():
    # the old rail siding still runs past the loading dock, with a flat car left on it as a planter
    at(LOT);X0,X1=-HALF-OFF+1.0,HALF-OFF-1.0;zc=11.25;sg=quad_(X0,X1,zc-1.0,zc+1.0);flat('gravel',sg.difference(pv.buffer(.02)),.045);over=lambda x,z:pv.contains(Point(*w2(x,z)));gy=-Q['gy']
    for x in np.arange(X0+.3,X1-.2,.62):
        if not any(over(x+a,zc+b) for a in(-.14,.14) for b in(-1.,0,1.)):B('packed',.20,.09,2.0,(x,gy+.055,zc),ry=rnd.uniform(-.03,.03))
    n=30;l=(X1-X0)/n
    for i in range(n):[B('iron',l+.004,.062,.055,(X0+l*(i+.5),gy+.085,zc+q*.55)) for q in(-1,1)]
    cx=-7.3   # the flat car
    for q in(-1,1):B('iron',2.5,.12,.08,(cx,gy+.52,zc+q*.55))
    for i in range(9):B('cedarc',.285,.07,1.62,(cx-1.2+.3*i,gy+.615,zc),div=1.)
    for a in(-.80,.80):
        cyl('iron',[(cx+a,gy+.33,zc-.70,.035),(cx+a,gy+.33,zc+.70,.035)],8)
        for q in(-1,1):cyl('iron',[(cx+a,gy+.33,zc+q*.51,.215),(cx+a,gy+.33,zc+q*.59,.215)],18);cyl('steel',[(cx+a,gy+.33,zc+q*.60,.06),(cx+a,gy+.33,zc+q*.63,.055)],10)
    for q in(-1,1):B('iron',.16,.20,.20,(cx+q*1.36,gy+.50,zc))
    for x,w in((cx-.62,1.05),(cx+.62,1.05)):
        B('mslate',w,.36,1.10,(x,gy+.83,zc));B('soil',w-.08,.02,1.02,(x,gy+1.015,zc));p=loc((x,gy+1.22,zc))
        for a in(-.27,.27):
            for b in(-.26,.26):c=loc((x+a,gy+1.18+rnd.uniform(-.02,.08),zc+b));leaves('leafF' if (a>0)==(b>0) else 'leafB',c,(.24,.20,.24),26,.15,h='')
        for v in(-1,1):c=w2(x+v*.25,zc);SOL.append(['c',float(c[0]),float(c[1]),.78])
    for x0,x1 in((-8.4,-5.7),(5.7,8.4)):bed(LOT,x0,x1,6.45)
    cur[:]=['',np.eye(3),np.zeros(3)]
    # a gravel court behind, edged in steel, to sit outside
    x0,x1,z0,z1=Q['court'];q=quad_(x0,x1,z0,z1);flat('gravel',q,.04)
    for ax,az,bx_,bz in((x0,z0,x1,z0),(x0,z1,x1,z1),(x0,z0,x0,z1),(x1,z0,x1,z1)):
        a,b=w2(ax,az),w2(bx_,bz);n=8
        for i in range(n):m=a+(b-a)*(i+.5)/n;d_=np.abs(b-a)/n;B('iron',max(d_[0],.03)+.004,.09,max(d_[1],.03)+.004,(m[0],.045,m[1]))
    a,b=w2(-.65,z1+.1),w2(-.65,-8.7);flat('walk',LineString([a,b]).buffer(.62,cap_style=2),.05)
    CT=q.buffer(.7);SGB=sg.buffer(.3);tst=lambda f:lambda x,z:f(x,z) and not CT.contains(Point(x,z)) and not SGB.contains(Point(x,z))
    for a,z in place(1,2.0,9.4,13.5,test=tst(lambda x,z:SIDE*(z-Z0_)>11.9)):tree(a,z,6.8,'leafA',.95)
    for a,z in place(2,2.0,15,33.5,test=tst(lambda x,z:SIDE*(z-Z0_)>6.6 or SIDE*(z-Z0_)<-9.4)):tree(a,z,7.6,'leafA',1.05)
    for a,z in place(2,1.6,29,34,test=tst(lambda x,z:True)):tree(a,z,6.4,'leafY',.9)
SOIL={};WALLB=False
def pomoyard():
    # a low wall that climbs in steps to blocky gate posts, a ball or a cone on every post, round bushes behind; a checkered court at the back
    cur[:]=[LOT,np.eye(3),np.zeros(3)];x=SIDE*(IN+.66);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.25,y0+1.25),(SIDE*DRV-1.85,SIDE*DRV+1.85)]);ends=[-HALF+1.0,*[v for q in gaps for v in q],HALF-1.0]
    for a,b in zip(ends[::2],ends[1::2]):
        if b-a<.7:continue
        n=max(1,round((b-a)/.62));l=(b-a)/n;e0,e1=a>-HALF+1.1,b<HALF-1.1
        for i in range(n):
            z=a+l*(i+.5);k=min(i if e0 else 99,n-1-i if e1 else 99);h=.36+.20*max(0,2-k);B('skin',.24,h,l+.003,(x,h/2-.02,z),key='ext.0');B('ext',.32,.06,l+.02,(x,h+.01,z),key='ext.4');SOL.append(['c',float(x),float(z),.32])
        for j,(z,e) in enumerate(((a,e0),(b,e1))):
            h=1.05 if e else .62;B('trenc',.42,h,.42,(x,h/2-.03,z),key='ext.1');B('ext',.52,.08,.52,(x,h+.01,z),key='ext.4');SOL.append(['c',float(x),float(z),.33])
            if e:cyl('ext',[(x,h+.05+.20*(1-np.cos(t)),z,max(.002,.20*np.sin(t))) for t in np.linspace(.15,pi,9)],14,local=False,key='ext.4')
        for i,z in enumerate(np.arange(a+.8,b-.6,1.15)):leaves('leafB' if i%2 else 'leafF',np.array([x+SIDE*.74,.34,z]),(.32,.32,.32),40,.13,h='')
    at(LOT);bed(LOT,-7.0,-2.7,4.75,kinds=('leafF','leafB','leafF'));bed(LOT,2.7,7.0,4.75,kinds=('leafB','leafF','leafB'))
    cur[:]=['',np.eye(3),np.zeros(3)];x0,x1,z0,z1=Q['court'];nx,nz=8,4;dx,dz=(x1-x0)/nx,(z1-z0)/nz;flat('walk',quad_(x0,x1,z0,z1),.04);at(LOT);[B('trenc' if j%2 else 'ext',dx-.012,.03,dz-.012,(x0+dx*(i+.5),-Q['gy']+.045,z0+dz*(j+.5)),div=.7,key='ext.1' if j%2 else 'ext.4') for i in range(nx) for j in range(nz) if (i+j)%2];cur[:]=['',np.eye(3),np.zeros(3)];CT=quad_(*Q['court']).buffer(.8);tst=lambda f:lambda x,z:f(x,z) and not CT.contains(Point(x,z))
    for a,z in place(2,2.0,28.0,33.5,test=tst(lambda x,z:True)):tree(a,z,7.0,'leafA',1.05)
    for a,z in place(1,2.0,9.2,12.5,test=tst(lambda x,z:SIDE*(z-Z0_)<-7)):tree(a,z,5.6,'leafP',.9)
def ironfence():   # iron bars with spear points and a row of rings along the street
    cur[:]=['',np.eye(3),np.zeros(3)];x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.05,y0+1.05),(SIDE*DRV-1.8,SIDE*DRV+1.8)]);ends=[-HALF+1.0,*[v for q in gaps for v in q],HALF-1.0];P=[];N=[];F=[]
    def spear(z,h,r=.0085):
        k=len(P);c=[(-r,-r),(r,-r),(r,r),(-r,r)]
        for y,q in((.05,1),(h-.10,1),(h-.095,2.3),(h,.05)):
            for a,b in c:P.append([x+a*q,y,z+b*q]);N.append([np.sign(a),.2,np.sign(b)])
        for i in range(3):
            for j in range(4):a_=k+4*i+j;b_=k+4*i+(j+1)%4;F.extend([[a_,b_,b_+4],[a_,b_+4,a_+4]])
    def loop_(z,y,R,r=.006):
        k=len(P);n=10
        for i in range(n):
            a=2*pi*i/n
            for u,v in((r,0),(-r,0),(0,r)):P.append([x+u,y+(R+v)*np.sin(a),z+(R+v)*np.cos(a)]);N.append([np.sign(u),np.sin(a)*(v>0),np.cos(a)*(v>0)])
        for i in range(n):
            for j in range(3):a_=k+3*i+j;b_=k+3*i+(j+1)%3;c_=k+3*((i+1)%n)+(j+1)%3;d_=k+3*((i+1)%n)+j;F.extend([[a_,b_,c_],[a_,c_,d_]])
    for a,b in zip(ends[::2],ends[1::2]):
        if b-a<.7:continue
        n=max(1,round((b-a)/2.2));l=(b-a)/n
        for i in range(n+1):
            z=a+l*i;big=(i==0 and a>-HALF+1.1) or (i==n and b<HALF-1.1);w=.13 if big else .055;h=1.32 if big else 1.08;B('black',w,h,w,(x,h/2-.02,z));SOL.append(['c',float(x),float(z),.18]);cyl('black',[(x,h-.03,z,w*.75),(x,h+.02,z,w*.75),(x,h+.05,z,w*.35),(x,h+.11,z,w*.62),(x,h+.17,z,w*.40),(x,h+.23,z,.004)],10,local=False,h='')
        for i in range(n):
            for y in(.16,.72,.90):B('black',.026,.026,l-.04,(x,y,a+l*(i+.5)),div=.7)
            m=round((l-.1)/.115)
            for j in range(m):
                z=a+l*i+.05+(l-.10)*(j+.5)/m;spear(z,1.06)
                if j<m-1:loop_(z+(l-.10)/m/2,.81,.046)
            for j in range(4):SOL.append(['c',float(x),float(a+l*(i+(j+.5)/4)),.22])
    Pn,Nn,Fn=np.array(P,float),np.array(N,float),np.array(F);e=np.cross(Pn[Fn[:,1]]-Pn[Fn[:,0]],Pn[Fn[:,2]]-Pn[Fn[:,0]]);Fn=np.where(((e*Nn[Fn].mean(1)).sum(1)<0)[:,None],Fn[:,::-1],Fn);verts('black',Pn,Nn/np.linalg.norm(Nn,axis=1,keepdims=True),Fn,'',local=False,h='')
def shotyard():
    # a black iron fence with spear points and a row of rings, crepe myrtles, banana plants against the wall, a brick-edged court under a big oak
    ironfence()
    def banana(lx,lz,k=1.,n=9):   # wide arching leaves from a green stem
        g_=w2(lx,lz);cyl('cactus',[(g_[0],-.05,g_[1],.10*k),(g_[0],.7*k,g_[1],.075*k),(g_[0],1.35*k,g_[1],.05*k)],8,local=False,h='');SOL.append(['c',float(g_[0]),float(g_[1]),.2]);P=[];N=[];F=[];T_=[]
        for i in range(n):
            a=i*2.4+rnd.uniform(-.2,.2);el=1.35-.09*i;L_=(1.25+.35*rnd.uniform())*k;c=np.array([cos(a),0,sin(a)]);s_=np.array([-sin(a),0,cos(a)]);p=np.array([g_[0],(1.32-.05*i)*k,g_[1]]);m=9;b=len(P);d=el
            for j in range(m):
                t=j/(m-1);w=.21*k*np.sin(pi*min(1,t*.93+.05))**.55*(t>.10)+.012;up=np.array([0,1.,0])*cos(d)-c*sin(d)
                for v in(-1,0,1):P.append(p+s_*v*w+up*abs(v)*w*.30);N.append(up-s_*v*.3);T_.append(.62+.25*(v==0)+.1*t)
                p=p+(c*cos(d)+np.array([0,1,0])*sin(d))*L_/(m-1);d-=.255
            for j in range(m-1):
                for q in(0,1):u=b+3*j+q;F+=[[u,u+1,u+4],[u,u+4,u+3]]
        P,N,F,T_=np.array(P),np.array(N),np.array(F),np.array(T_);N/=np.linalg.norm(N,axis=1,keepdims=True);e=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=np.where(((e*N[F[:,0]]).sum(1)<0)[:,None],F[:,::-1],F);tris('cactus',P+N*.002,N,F,T_);tris('cactus',P-N*.002,-N,F[:,::-1],T_*.8)
    for lx,lz,k in((-4.35,3.4,1.0),(-4.1,2.4,.8),(-4.35,-6.9,1.05),(-4.1,-7.8,.8),(4.35,-6.3,1.),(4.1,-7.2,.8)):banana(lx,lz,k)
    at(LOT);bed(LOT,-.9,2.7,9.15,kinds=('leafF','leafB','leafF'));cur[:]=['',np.eye(3),np.zeros(3)];q=quad_(*Q['court']);flat('walk',q,.04);x0,x1,z0,z1=Q['court'];at(LOT)
    for a,b,c,d in((x0,z0,x1,z0),(x0,z1,x1,z1),(x0,z0,x0,z1),(x1,z0,x1,z1)):n=round(np.hypot(c-a,d-b)/.24);[B('brickt',.225 if a!=c else .10,.09,.10 if a!=c else .225,(a+(c-a)*(i+.5)/n,-Q['gy']+.035,b+(d-b)*(i+.5)/n)) for i in range(n)]
    cur[:]=['',np.eye(3),np.zeros(3)];CT=q.buffer(.8);tst=lambda f:lambda x,z:f(x,z) and not CT.contains(Point(x,z))
    for a,z in place(2,1.8,9.4,13.5,test=tst(lambda x,z:SIDE*(z-Z0_)<-4.5)):tree(a,z,5.2,'leafP',.85)
    for a,z in place(1,2.6,28.5,32.5,test=tst(lambda x,z:SIDE*(z-Z0_)<0)):tree(a,z,9.4,'leafA',1.45)
    for a,z in place(1,2.0,27,33,test=tst(lambda x,z:SIDE*(z-Z0_)>2)):tree(a,z,7.0,'leafA',1.05)
def brownyard():
    # iron fence at the street, blue flagstones and a boxwood bed by the garden floor, a long back garden: a lawn between beds of roses and hydrangeas, plane trees
    ironfence();cur[:]=['',np.eye(3),np.zeros(3)]
    FL_=lambda x0,x1,z0,z1,n,m,y=.045:[B('walk',W_:=(x1-x0)/n-.03,.05,D_:=(z1-z0)/m-.03,(*(lambda p:(p[0],y,p[1]))(w2(x0+(x1-x0)*(i+.5)/n,z0+(z1-z0)*(j+.5)/m)),)) if 0 else None for i in range(n) for j in range(m)]
    at(LOT);q=-Q['gy']
    def flags(x0,x1,z0,z1,n,m):
        for i in range(n):
            for j in range(m):B(('#727d86','#7a8389','#69757f')[(i*2+j)%3],(x1-x0)/n-.025,.05,(z1-z0)/m-.025,(x0+(x1-x0)*(i+.5)/n,q+.030+.006*((i*3+j*5)%3),z0+(z1-z0)*(j+.5)/m))
    flags(-3.2,.80,7.05,9.55,5,3);flags(.1,1.0,-13.8,-9.85,1,5);flags(3.7,11.2,-9.6,-8.5,9,1);flags(1.05,3.65,-10.95,-10.05,3,1) if 0 else None
    cur[:]=['',np.eye(3),np.zeros(3)];BEDS=[(-3.2,.80,9.7,11.4),(-9.0,-7.4,-14.6,4.6),(-6.6,-.5,-14.9,-13.6),(1.6,9.4,-14.9,-13.6),(4.0,10.9,-7.9,-6.9),(3.95,5.0,-3.6,5.6)]
    for b_ in BEDS:flat('bed',quad_(*b_),.045)
    for i,x in enumerate(np.arange(-3.0,.75,.40)):
        for z in(9.92,11.18):p=w2(x,z);leaves('leafB',(p[0],.25,p[1]),(.25,.25,.25),24,.115,h='');i%2==0 and SOL.append(['c',float(p[0]),float(p[1]),.24])
    for x in(-2.6,-1.2,.2):p=w2(x,10.55);leaves('leafN',(p[0],.34,p[1]),(.36,.30,.30),34,.15,h='');leaves('leafP',(p[0],.62,p[1]),(.34,.16,.28),20,.12,h='')
    def shrub(x,z,h,r,f='leafP',m='leafB'):p=w2(x,z);leaves(m,(p[0],h*.48,p[1]),(r,h*.48,r),40,.15,h='');f and leaves(f,(p[0],h*.80,p[1]),(r*.95,h*.26,r*.95),26,.125,h='');SOL.append(['c',float(p[0]),float(p[1]),r*.7])
    for i,z in enumerate(np.arange(-14.0,4.4,1.45)):shrub(-8.2+.16*(-1)**i,z,(1.15,.85,1.0)[i%3],(.62,.5,.55)[i%3],('leafP','leafY',None,'leafF')[i%4],('leafB','leafN')[i%2])
    for x0,x1,z in((-6.2,-.7,-14.25),(1.9,9.2,-14.25),(4.4,10.7,-7.4)):
        for i,x in enumerate(np.arange(x0,x1,1.05)):shrub(x,z,(1.0,.75,.9)[i%3],.48,('leafF','leafP',None,'leafY')[(i+int(abs(z)))%4],('leafN','leafB')[i%2])
    for i,z in enumerate(np.arange(-3.2,5.4,1.1)):shrub(4.48,z,(.7,.95)[i%2],.42,('leafP',None,'leafF')[i%3])
    CT=quad_(-3.4,11.4,-13.5,-6.6).buffer(.3).union(quad_(-9.0,-7.2,-15,5)).union(quad_(3.8,5.2,-4,6))
    for lx,lz,h_,k_ in((-5.6,4.9,8.6,1.25),(-5.9,-8.6,9.6,1.4),(8.3,9.2,8.2,1.15),(7.6,.6,6.0,.9),(-3.4,-15.6 if 0 else -12.2,5.0,.8)):g_=w2(lx,lz);tree(g_[0],g_[1],h_,('leafA','leafA','leafA','leafP','leafP')[int(lz*10)%5],k_)
def lightyard():
    # a windy point: white posts and rope along the street, granite ledges and dune grass, beach roses, a small boat shed, a fog bell in its frame, a signal mast with plain pennants, a boardwalk to two chairs at the back
    cur[:]=['',np.eye(3),np.zeros(3)];x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.2,y0+1.2),(SIDE*DRV-1.8,SIDE*DRV+1.8)]);ends=[-HALF+1.0,*[v for q in gaps for v in q],HALF-1.0];RO_='#b59a68'
    def rope(p,q,s=.11,r=.019):cyl(RO_,[(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t-4*s*t*(1-t),p[2]+(q[2]-p[2])*t,r) for t in np.linspace(0,1,8)],6,local=False,h='')
    for a,b in zip(ends[::2],ends[1::2]):
        if b-a<.7:continue
        n=max(1,round((b-a)/1.9));l=(b-a)/n
        for i in range(n+1):z=a+l*i;cyl('white',[(x,-.05,z,.085),(x,.92,z,.075),(x,.96,z,.06),(x,1.0,z,.02)],10,local=False,h='');SOL.append(['c',float(x),float(z),.16])
        for i in range(n):[rope((x,h_,a+l*i),(x,h_,a+l*(i+1))) for h_ in(.80,.45)];[SOL.append(['c',float(x),float(a+l*(i+f_)),.16]) for f_ in(.2,.4,.6,.8)]
    # sand with dune grass across the back
    sand=Polygon([w2(a,b) for a,b in((-12,-12.4),(-9.4,-11.2),(-6.4,-12.6),(-3,-11.9),(0,-13.0),(3.4,-12.2),(6.4,-13.4),(9.6,-12.0),(12,-12.6),(14.2,-11.6),(14.2,-18),(-12,-18))]).buffer(.6).buffer(-.6).intersection(LAND);flat('sand',sand,.036)
    for i in range(420):
        a,b=rnd.uniform(-12,14.2),-11.4-rnd.uniform(0,1)**.7*5.4;p=w2(a,b)
        if sin(a*1.1+b*.7)+sin(a*.37-1.2)<-.15 or not LAND.contains(Point(*p)) or abs(a-5.3)<1.5 and b>-12.8:continue
        tuft(p[0],p[1],rnd.uniform(.38,.78),8)
    for i in range(150):
        a,b=rnd.uniform(-12,14.2),rnd.uniform(-11.5,11);p=w2(a,b)
        if not LAND.contains(Point(*p)) or clear.intersects(Point(*p).buffer(.3)) or sin(a*.8+2)+sin(b*.7)<.55:continue
        tuft(p[0],p[1],rnd.uniform(.26,.46),7)
    # granite ledges
    for a,b,r in((9.0,-14.6,1.25),(10.6,-13.9,.95),(11.8,-15.2,1.35),(8.0,-15.8,.8),(-10.4,-15.4,1.2),(-9.0,-14.6,.75),(-11.2,-13.8,.7),(-10.6,8.6,.72),(-9.7,9.2,.48),(12.9,8.8,.6),(12.4,-3.4,.75),(13.2,-4.4,.55),(3.4,7.9,.42),(2.6,-14.9,.6),(-3.6,-15.6,.85),(-2.5,-15.1,.5)):p=w2(a,b);rock(float(p[0]),float(p[1]),r,0,.55,'stonec')
    def rose_(a,b,r=.62):
        p=w2(a,b)
        if PTHL.distance(Point(*p))<r+1.05:return
        leaves('leafB',(p[0],r*.62,p[1]),(r,r*.62,r),96,.13,h='');leaves('leafF',(p[0],r*.90,p[1]),(r*.92,r*.42,r*.92),20,.09,h='');SOL.append(['c',float(p[0]),float(p[1]),r*.7])
    for a,b in((-7.6,9.8),(-6.8,10.2),(-4.2,9.9),(-.6,10.6),(-2.6,9.6),(5.9,10.4),(6.9,9.5),(7.6,6.2),(4.2,6.0),(5.4,6.1),(6.5,5.95),(-7.3,1.0),(-7.4,2.2),(-7.3,3.4),(12.6,2.2),(12.9,1.0),(3.7,-1.5),(4.8,-1.6)):rose_(a,b,.50+.16*((a*7)%1))
    # low pines bent over by the wind
    for a,b,k in((-10.8,-5.4,1.),(12.4,-8.6,1.15),(-10.9,3.8,.85)):
        p=w2(a,b);d=np.array(w2(a+1,b-.25))-p;P=[(0,-.1,.17),(.25,.9,.13),(.75,1.7,.10),(1.45,2.3,.06),(2.0,2.5,.025)];cyl('bark',[(p[0]+d[0]*u*k,v*k,p[1]+d[1]*u*k,r*k) for u,v,r in P],8,local=False,h='');SOL.append(['c',float(p[0]),float(p[1]),.3])
        for u,v,r in((.3,1.75,.62),(1.0,2.35,.85),(1.8,2.75,.78),(1.35,1.95,.55),(2.4,2.55,.5)):leaves('leafB',(p[0]+d[0]*u*k,v*k,p[1]+d[1]*u*k),(r*k,.26*k,r*k*.8),70,.14,h='')
    def bx_(c,w,h,d,a,y,b):p=w2(a,b);al=abs(np.array(w2(a+1,b))-np.array(p))[0]>.5;B(c,w if al else d,h,d if al else w,(p[0],y,p[1]))
    # boardwalk from the back steps to the chairs
    for i in range(19):bx_(('#a89c88','#b3a793','#9d917e')[i%3],1.15,.05,.17,1.6 if i<4 else 1.6+min(3.6,(i-3)*.26),.05,-7.65-min(i,12)*.21) if 0 else None
    for i in range(12):bx_(('#a89c88','#b3a793','#9d917e')[i%3],1.2,.05,.195,1.6,.055,-7.65-i*.21)
    for i in range(21):bx_(('#a89c88','#b3a793','#9d917e')[i%3],.195,.05,1.2,2.32+i*.21,.055,-9.58)
    for i in range(8):bx_(('#a89c88','#b3a793','#9d917e')[i%3],2.6,.05,.195,5.35,.066,-8.45-i*.21) if 0 else None
    # boat shed: white boards, a dark roof, a pair of doors
    cx,cz,w,d_,h=-10.0,-8.2,2.5,3.0,2.1;bx_('#eeeae0',w,h,d_,cx,h/2,cz);[bx_('#cfcabd',.012,h-.04,.012,cx-w/2+w*i/12,h/2,cz+d_/2+.004) for i in range(13)];[bx_('#cfcabd',.012,h-.04,.012,cx+w/2+.004,h/2,cz-d_/2+d_*i/14) for i in range(15)];rz_=.80;n=10
    for i in range(n):f=(i+.5)/n;bx_('#eeeae0',w*(1-f)+.02,rz_/n+.01,d_,cx,h+rz_*f,cz)
    pr=[w2(cx+a,cz+b) for a,b in((-w/2-.18,d_/2+.2),(-w/2-.18,-d_/2-.2),(0,-d_/2-.2),(0,d_/2+.2),(w/2+.18,d_/2+.2),(w/2+.18,-d_/2-.2))];ye,yr=h-.10,h+rz_+.06
    for t_ in(0,.05):V=np.array([[pr[i][0],y_+t_,pr[i][1]] for i,y_ in((0,ye),(1,ye),(2,yr),(3,yr),(4,ye),(5,ye))]);[verts('mslate',V[list(q)],np.tile((0,1.,0),(4,1)),np.array([[0,1,2],[0,2,3],[0,2,1],[0,3,2]]),'',local=False) for q in((0,1,2,3),(4,5,2,3))]
    for s_ in(-1,1):bx_('#4f6b78',.80,1.72,.05,cx+s_*.42,.90,cz+d_/2+.02);[bx_('#dfe3de',.72,.07,.03,cx+s_*.42,y_,cz+d_/2+.055) for y_ in(.20,1.60)];bx_('#23262a',.05,.14,.05,cx+s_*.09,.95,cz+d_/2+.06)
    bx_('#f3efe4',1.86,.12,.06,cx,1.86,cz+d_/2+.03);c=w2(cx,cz);al=abs(np.array(w2(cx+1,cz))-np.array(c))[0]>.5;SOL.append(['r',float(c[0]),float(c[1]),0,-(w if al else d_)/2,(w if al else d_)/2,-(d_ if al else w)/2,(d_ if al else w)/2])
    # the fog bell in a white frame with a small red roof
    q=w2(11.6,-10.9);pt=lambda a,y,b,r:(q[0]+a,y,q[1]+b,r)
    for a in(-1,1):
        for b in(-1,1):cyl('white',[pt(a*.72,-.05,b*.72,.055),pt(a*.40,2.5,b*.40,.05)],8,local=False,h='')
    for y_,e_ in((.8,.615),(1.65,.51),(2.45,.41)):[B('white',2*e_,.07,.05,(q[0],y_,q[1]+s_*e_)) for s_ in(-1,1)];[B('white',.05,.07,2*e_,(q[0]+s_*e_,y_,q[1])) for s_ in(-1,1)]
    cyl('#9a3a30',[pt(0,2.50,0,.80),pt(0,2.56,0,.80),pt(0,3.20,0,.03)],4,local=False,h='');cyl('#b08a3e',[pt(0,1.62,0,.36),pt(0,1.66,0,.345),pt(0,1.80,0,.27),pt(0,2.05,0,.21),pt(0,2.20,0,.12),pt(0,2.23,0,.02)],18,local=False,h='');cyl('#23262a',[pt(0,1.56,0,.05),pt(0,1.66,0,.05),pt(0,2.45,0,.02)],7,local=False,h='');SOL.append(['c',float(q[0]),float(q[1]),.95])
    # signal mast
    m_=w2(-9.4,6.4);cyl('white',[(m_[0],-.05,m_[1],.085),(m_[0],5.2,m_[1],.06),(m_[0],8.4,m_[1],.035)],10,local=False,h='');cyl('#b08a3e',[(m_[0],8.38,m_[1],.03),(m_[0],8.46,m_[1],.085),(m_[0],8.55,m_[1],.02)],10,local=False,h='');e=np.array(w2(-8.4,6.4))-m_;cyl('white',[(m_[0]-e[0]*1.5,5.9,m_[1]-e[1]*1.5,.028),(m_[0],5.9,m_[1],.045),(m_[0]+e[0]*1.5,5.9,m_[1]+e[1]*1.5,.028)],7,local=False,h='');SOL.append(['c',float(m_[0]),float(m_[1]),.25]);cyl('white',[(m_[0],-.02,m_[1],.42),(m_[0],.16,m_[1],.42),(m_[0],.17,m_[1],.05)],16,local=False,h='') if 0 else rock(float(m_[0])+.35,float(m_[1])+.2,.24,0,.6,'stonec')
    for s_ in(-1,1):
        A_=np.array([m_[0]+e[0]*1.45*s_,5.9,m_[1]+e[1]*1.45*s_]);B_=np.array([m_[0],8.2,m_[1]]);cyl('#6a5a40',[(*A_,.008),(*B_,.008)],4,local=False,h='');cyl('#6a5a40',[(*A_,.008),(m_[0]+e[0]*.3*s_,.9,m_[1]+e[1]*.3*s_,.008)],4,local=False,h='')
        for i in range(4):   # plain pennants, one color each
            f=.12+.21*i;g_=A_+(B_-A_)*f;k_=B_-A_;k_=k_/np.linalg.norm(k_)*.34;o_=np.array([e[0],0,e[1]])*s_*.62;V=np.array([g_,g_+k_,g_+k_*.5+o_+[0,-.10,0]]);nn=np.cross(V[1]-V[0],V[2]-V[0]);nn/=np.linalg.norm(nn);[verts(('#b8433a','#f0ece0','#2f4a78','#d9a83a')[(i+(s_>0)*2)%4],V+nn*.004*t_,np.tile(nn*t_,(3,1)),np.array([[0,1,2]] if t_>0 else [[0,2,1]]),'',local=False) for t_ in(-1,1)]
def parisyard():
    # a paved forecourt behind an iron fence, two clipped plane trees in iron grates; behind the house a small formal garden: gravel walks, four beds edged in box round a fountain, rows of box-headed limes, a green trellis at the far end
    ironfence();at(LOT);q=-Q['gy']
    def flags(x0,x1,z0,z1,n,m,cs=('#a9a69c','#b2afa4','#9f9d94')):
        for i in range(n):
            for j in range(m):B(cs[(i*2+j)%3],(x1-x0)/n-.022,.05,(z1-z0)/m-.022,(x0+(x1-x0)*(i+.5)/n,q+.030+.004*((i*3+j*5)%3),z0+(z1-z0)*(j+.5)/m))
    flags(-5.55,-1.12,5.72,10.75,5,6);flags(1.12,5.55,5.72,10.75,5,6);flags(-2.6,-.6,-10.9,-9.9,3,2)
    cur[:]=['',np.eye(3),np.zeros(3)]
    def limb_(x,z,h0,h1,a,b,kind='leafA',grate=False):   # a straight trunk with its leaves clipped into a box
        p=w2(x,z);cyl('bark',[(p[0],-.05,p[1],.10),(p[0],h0*.6,p[1],.075),(p[0],h1-.3,p[1],.05)],8,local=False,h='');al=abs(np.array(w2(x+1,z))-np.array(p))[0]>.5;A_,B_=(a,b) if al else (b,a);yc=(h0+h1)/2
        q_=h1-h0;B('#24391b',1.25*A_,q_*.58,1.25*B_,(p[0],yc,p[1]));N_=(3 if A_>.7 else 2,3 if q_>1.6 else 2,3 if B_>.7 else 2);g3=lambda n:[-1+2*(i+.5)/n for i in range(n)];[leaves(kind,(p[0]+u*A_*.98,yc+v*q_*.49,p[1]+w*B_*.98),(A_/N_[0],q_*.5/N_[1],B_/N_[2]),30,.235,h='') for u in g3(N_[0]) for v in g3(N_[1]) for w in g3(N_[2]) if max(abs(u),abs(v),abs(w))>.3];SOL.append(['c',float(p[0]),float(p[1]),.22])
        if grate:cyl('#24282b',[(p[0],.02,p[1],.62),(p[0],.072,p[1],.62),(p[0],.074,p[1],.16)],24,local=False,h='')
    for x in(-4.5,4.5):limb_(x,9.45,2.35,4.5,1.05,.95,grate=True)
    x0,x1,z0,z1=-4.7,4.7,-16.6,-10.2;flat('gravel',quad_(x0,x1,z0,z1),.04);cz=-12.9
    def box_(a0,b0,a1,b1,h=.34,t=.24):   # a low clipped edging
        p,q_=np.array(w2(a0,b0)),np.array(w2(a1,b1));l=float(np.hypot(*(q_-p)));u=(q_-p)/max(l,1e-6);c=(p+q_)/2;al=abs(u[0])>.5;B('#2c4a21',l+t if al else t,h,t if al else l+t,(c[0],h/2,c[1]));n=max(1,round(l/.5))
        for i in range(n):v=p+u*l*(i+.5)/n;leaves('leafB',(v[0],h*.62,v[1]),(.28,h*.5,t*.62) if al else (t*.62,h*.5,.28),16,.085,h='')
    k=0
    for sx in(-1,1):
        for sz in(-1,1):
            a0,a1,b0,b1=sx*1.55,sx*3.55,cz+sz*.75,cz+sz*2.15;P=[(a0,b0),(a1,b0),(a1,b1),(a0,b1)];flat('bed',quad_(min(a0,a1),max(a0,a1),min(b0,b1),max(b0,b1)),.05);[box_(*P[i],*P[(i+1)%4]) for i in range(4)]
            for i in range(4):
                for j in range(2):k+=1;p=w2(a0+(a1-a0)*(i+.5)/4,b0+(b1-b0)*(j+.72)/2.45);leaves('leafB',(p[0],.26,p[1]),(.20,.24,.20),12,.09,h='');leaves(('leafF','leafP','leafY','leafF')[(i+j*2+(sx>0))%4],(p[0],.46,p[1]),(.23,.16,.23),17,.075,h='')
            p=w2((a0+a1)/2,(b0+b1)/2);cyl('#2c4a21',[(p[0],.0,p[1],.24),(p[0],1.15,p[1],.02)],9,local=False,h='');[leaves('leafB',(p[0],1.15*t_,p[1]),(.27*(1.05-t_),.12,.27*(1.05-t_)),n_,.085,h='') for t_,n_ in((.2,24),(.45,18),(.7,12),(.92,6))]
    for x in(-5.35,5.35):
        for z in(-11.0,-13.1,-15.2):limb_(x,z,1.75,3.0,.55,.92,'leafA')
    zt=-17.05
    def tr(x,y,w,h,d=.03):p=w2(x,zt);al=abs(np.array(w2(x+1,zt))-np.array(p))[0]>.5;B('#3f6b4f',w if al else d,h,d if al else w,(p[0],y,p[1]))
    for x in np.arange(-5.2,5.21,2.08):tr(x,1.12,.09,2.24,.09);p=w2(x,zt);cyl('#3f6b4f',[(p[0],2.22,p[1],.03),(p[0],2.30,p[1],.075),(p[0],2.40,p[1],.02)],8,local=False,h='')
    for y in np.arange(.30,2.2,.30):tr(0,y,10.4,.030)
    for x in np.arange(-5.05,5.1,.30):tr(x,1.12,.030,2.0)
    for i,x in enumerate(np.arange(-4.6,4.7,.92)):p=w2(x,zt+.12);leaves('leafB',(p[0],.8,p[1]),(.36,.75,.30),34,.13,h='');leaves(('leafF','leafP')[i%2],(p[0],1.25,p[1]),(.36,.6,.32),18,.10,h='')
    p,r_=w2(-5.3,zt),w2(5.3,zt);SOL.append(['r',float((p[0]+r_[0])/2),float((p[1]+r_[1])/2),0,-max(.12,abs(p[0]-r_[0])/2),max(.12,abs(p[0]-r_[0])/2),-max(.12,abs(p[1]-r_[1])/2),max(.12,abs(p[1]-r_[1])/2)])
    for lx,lz,h_,l,k_ in((-9.6,8.6,8.2,'leafA',1.2),(-9.8,-6.5,9.4,'leafA',1.35),(-8.6,-14.8,7.6,'leafA',1.1),(9.6,-13.4,8.6,'leafA',1.25)):g_=w2(lx,lz);tree(g_[0],g_[1],h_,l,k_)
def castleyard():
    # a low wall of the castle's own stone with battlements, two small gate towers, rose beds, cone-shaped yews, big oaks, and behind the house a hedge maze with something asleep in the middle
    at(LOT);x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.15,y0+1.15),(SIDE*DRV-1.85,SIDE*DRV+1.85)]);ends=[-HALF+1.1,*[v for g_ in gaps for v in g_],HALF-1.1];cur[:]=[LOT,np.eye(3),np.zeros(3)]
    for a,b in zip(ends[::2],ends[1::2]):
        L_=b-a
        if L_<.5:continue
        B('skin',.32,.74,L_,(x,.33,(a+b)/2),key='ext.0');B('stonec',.42,.06,L_+.02,(x,.73,(a+b)/2));SOL.append(['r',float(x),float((a+b)/2),0,-.2,.2,-L_/2,L_/2]);n=max(1,round(L_/.78))
        for i in range(n):z=a+L_*(i+.5)/n;B('skin',.32,.30,.40,(x,.91,z),key='ext.0');B('stonec',.40,.05,.48,(x,1.085,z))
    for z in [v for g_ in gaps for v in g_]:
        if abs(z)>HALF:continue
        if abs(abs(z-y0)-1.15)<.01:   # a round tower on each side of the gate
            z_=z+np.sign(z-y0)*.22;cyl('stonec',[(x,-.05,z_,.44),(x,.16,z_,.42),(x,.18,z_,.34)],16,local=False,h='');cyl('stonec',[(x,1.94,z_,.34),(x,2.02,z_,.44),(x,2.14,z_,.44)],16,local=False,h='')
            for k in range(8):a_=(k+.5)*pi/4;r_=.36*cos(pi/8);rect('ext.0',(x+.36*sin(a_-pi/8),1.96,z_+.36*cos(a_-pi/8)),(cos(a_),0,-sin(a_)),(0,-1,0),2*.36*sin(pi/8),1.82,(sin(a_),0,cos(a_)),[])
            cyl('#33425f',[(x,2.13,z_,.54),(x,2.55,z_,.30),(x,3.30,z_,.012)],16,local=False,h='');cyl('#c99a3c',[(x,3.26,z_,.012),(x,3.58,z_,.010)],6,local=False,h='')
            for y_ in(1.15,):[B('#22262c',.03,.36,.09,(x+q*.365,y_,z_)) for q in(-1,1)]
            SOL.append(['c',float(x),float(z_),.45])
        else:B('skin',.46,1.18,.46,(x,.56,z),key='ext.0');B('stonec',.56,.07,.56,(x,1.18,z));[B('stonec',.17,.16,.17,(x+a_*.19,1.29,z+b_*.19)) for a_ in(-1,1) for b_ in(-1,1)];SOL.append(['c',float(x),float(z),.32])
    cur[:]=['',np.eye(3),np.zeros(3)];x0,x1,z0,z1=Q['court'];cx,cz=-.75,(z0+z1)/2
    BEDS=[(-7.0,-3.0,5.05,6.0),(4.4,7.5,5.35,6.2),(-9.3,-8.0,.4,3.6),(-9.6,-8.5,-15.6,-8.0),(4.4,5.5,-15.6,-8.2)]
    for b_ in BEDS:flat('bed',quad_(*b_),.05)
    flat('gravel',quad_(cx-3.05,cx+3.05,cz-3.05,cz+3.05),.04);flat('walk',quad_(cx-.55,cx+.55,cz+3.0,-9.2),.045)
    def hedge(a0,b0,a1,b1,h=1.32,t=.46):   # a clipped box hedge from one point to another
        p,q_=np.array(w2(a0,b0)),np.array(w2(a1,b1));l=float(np.hypot(*(q_-p)));u=(q_-p)/l;c=(p+q_)/2;al=abs(u[0])>.5;B('#26401d',l if al else t-.06,h-.05,t-.06 if al else l,(c[0],(h-.05)/2,c[1]));n=max(1,round(l/.42))
        for i in range(n):v=p+u*l*(i+.5)/n;r=(.27,h*.5,t*.56) if al else (t*.56,h*.5,.27);leaves('leafB',(v[0],h*.52,v[1]),r,30,.115,h='')
        SOL.append(['r',float(c[0]),float(c[1]),0,-(l/2 if al else t/2),(l/2 if al else t/2),-(t/2 if al else l/2),(t/2 if al else l/2)])
    a,b,o=2.95,1.36,.62   # outer square: way in at the house side; inner square: way in at the far side
    hedge(cx-a,cz+a,cx-o,cz+a);hedge(cx+o,cz+a,cx+a,cz+a);hedge(cx-a,cz-a,cx+a,cz-a);hedge(cx-a,cz-a,cx-a,cz+a);hedge(cx+a,cz-a,cx+a,cz+a)
    hedge(cx-b,cz+b,cx+b,cz+b);hedge(cx-b,cz-b,cx-b,cz+b);hedge(cx+b,cz-b,cx+b,cz+b);hedge(cx-b,cz-b,cx-o,cz-b);hedge(cx+o,cz-b,cx+b,cz-b)
    def yew(x_,z_,h=1.9,r=.46):   # clipped to a point
        p=w2(x_,z_);cyl('bark',[(p[0],0,p[1],.06),(p[0],.4,p[1],.05)],7,local=False,h='');cyl('#26401d',[(p[0],.16,p[1],r*.80),(p[0],h*.93,p[1],.03)],10,local=False,h='');[leaves('leafB',(p[0],h*t_,p[1]),(r*(1.02-t_),h*.09,r*(1.02-t_)),n_,.11,h='') for t_,n_ in((.14,46),(.30,40),(.46,32),(.62,24),(.78,15),(.92,8))];SOL.append(['c',float(p[0]),float(p[1]),r])
    for x_,z_ in((-3.0,6.9),(3.0,6.9),(cx-a-.75,cz+a+.1),(cx+a+.75,cz+a+.1),(-7.9,6.9)):yew(x_,z_)
    def rose(x_,z_,k):p=w2(x_,z_);leaves('leafB',(p[0],.36,p[1]),(.34,.36,.34),30,.10,h='');leaves(('leafF','leafP','leafF','leafY')[k%4],(p[0],.56,p[1]),(.35,.26,.35),22,.075,h='')
    k=0
    for bx0,bx1,bz0,bz1 in BEDS:
        al=bx1-bx0>bz1-bz0;n=max(2,round(max(bx1-bx0,bz1-bz0)/.74))
        for i in range(n):f=(i+.5)/n;k+=1;rose(bx0+(bx1-bx0)*f if al else (bx0+bx1)/2+.12*(-1)**i,(bz0+bz1)/2+.10*(-1)**i if al else bz0+(bz1-bz0)*f,k)
    for lx,lz,h_,l,k_ in((-9.4,9.6,7.4,'leafA',1.15),(8.0,-12.4,9.2,'leafA',1.4),(-10.4,-10.8,8.0,'leafA',1.25),(8.8,9.4,4.8,'leafP',.8)):g_=w2(lx,lz);tree(g_[0],g_[1],h_,l,k_)
def sevenyard():
    # a cedar fence whose boards rise and fall like the roofs, round beds edged with short logs, junipers, long grass, boulders, birches and tall firs, a gravel place for a fire
    cur[:]=['',np.eye(3),np.zeros(3)];x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.15,y0+1.15),(SIDE*DRV-1.85,SIDE*DRV+1.85)]);ends=[-HALF+1.0,*[v for g_ in gaps for v in g_],HALF-1.0]
    for a,b in zip(ends[::2],ends[1::2]):
        L_=b-a
        if L_<.5:continue
        n=max(3,round(L_/.15));w=L_/n
        for i in range(n):t=(i%18)/18;h=.55+.55*t;B('cedar' if i%2 else 'cedarc',.024,h,w-.014,(x,h/2+.02,a+w*(i+.5)))
        [B('cedarc',.04,.07,L_,(x+SIDE*.03,y,(a+b)/2)) for y in(.20,.46)];SOL.append(['r',float(x),float((a+b)/2),0,-.08,.08,-L_/2,L_/2])
    for z in [v for g_ in gaps for v in g_]:
        if abs(z)<HALF:B('cedarc',.14,1.25,.14,(x,.60,z));SOL.append(['c',float(x),float(z),.12])
    e=lambda cx,cz,rx,rz,k=0:Polygon([tuple(w2(cx+rx*cos(t)*(1+.09*sin(3*t+k)),cz+rz*sin(t)*(1+.08*cos(2*t+k)))) for t in np.linspace(0,2*pi,44)[:-1]])
    drv=unary_union(drives).buffer(.25);x0,x1,z0,z1=Q['court'];fire=e((x0+x1)/2,(z0+z1)/2,2.3,2.15,.4);flat('gravel',fire,.045);walk_=PTHL.buffer(1.0)
    BEDS=[(-5.6,6.6,2.4,1.05,.4),(3.6,6.5,2.5,1.25,1.7),(-10.9,4.6,1.5,2.2,.8),(-8.9,-7.6,2.2,1.4,2.1),(6.6,-10.8,2.6,1.7,.2)];BD=[]
    for i,q in enumerate(BEDS):
        b_=e(*q).difference(drv).difference(walk_).difference(fire.buffer(.4))
        if b_.geom_type!='Polygon':b_=max(b_.geoms,key=lambda g_:g_.area)
        BD.append(b_);flat('bed',b_,.055);R_=b_.exterior;n=int(R_.length/.19)
        for k in range(n):
            p=R_.interpolate(k*R_.length/n);h=.16+.05*((k*7)%3);cyl('cedar',[(p.x,-.08,p.y,.082),(p.x,h,p.y,.080)],7,local=False,h='');cyl('cedarc',[(p.x,h-.002,p.y,.080),(p.x,h+.003,p.y,.02)],7,local=False,h='')
    def juni(p,s):   # a low juniper: flat layers of spiky green
        for k in range(4):a=k*1.7+p.x;leaves('leafN',(p.x+.30*s*cos(a),.24*s+.13*s*k,p.y+.30*s*sin(a)),(.52*s,.13*s,.52*s),46,.17,h='')
    for i,b_ in enumerate(BD):
        x0,z0,x1,z1=b_.bounds;k=0;pts=[]
        for _ in range(500):
            if k>=(10,11,9,10,11)[i]:break
            P=Point(rnd.uniform(x0,x1),rnd.uniform(z0,z1))
            if not b_.buffer(-.34).contains(P) or any(P.distance(o)<.66 for o in pts):continue
            pts.append(P);k+=1
            if k%4==1:juni(P,rnd.uniform(.8,1.15))
            elif k%4==2:tuft(P.x,P.y,rnd.uniform(.55,.85),15)
            elif k%4==3:rock(P.x,P.y,rnd.uniform(.22,.44))
            else:leaves('leafB',(P.x,.22,P.y),(.24,.20,.24),22,.11,h='');leaves(('leafY','leafF')[k%2],(P.x,.40,P.y),(.22,.09,.22),16,.10,h='')
    for lx,lz,h_ in((-9.6,8.0,6.6),(-10.6,7.3,5.8),(-10.0,6.6,7.2),(6.9,8.6,5.6)):g_=w2(lx,lz);birch(g_[0],g_[1],h_)
    for lx,lz,h_ in((-10.2,-12.6,10.5),(-6.4,-15.3,9.2),(3.4,-14.6,11.4),(8.2,-15.2,9.6),(-1.4,-15.8,8.4)):g_=w2(lx,lz);pine(g_[0],g_[1],h_)
    g_=w2(10.6,-12.0);tree(g_[0],g_[1],6.2,'leafP',.95)
    for lx,lz in((-1.12,8.2),(-1.12,7.4)):pass
def treeyard():
    # old trees standing close round the house and over it, ferns and foxgloves at their feet, boulders, toadstools, a rope fence, a bark path under the house
    cur[:]=['',np.eye(3),np.zeros(3)];x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.1,y0+1.1),(SIDE*DRV-1.85,SIDE*DRV+1.85)]);ends=[-HALF+1.0,*[v for g_ in gaps for v in g_],HALF-1.0]
    for a,b in zip(ends[::2],ends[1::2]):
        L_=b-a
        if L_<.4:continue
        n=max(1,round(L_/1.7));w=L_/n
        for i in range(n+1):z=a+w*i;cyl('bark',[(x,-.1,z,.062),(x+.01,.5,z,.055),(x,.96,z,.052)],8,local=False,h='');cyl('cedar',[(x,.955,z,.050),(x,.968,z,.046)],8,local=False,h='')
        for i in range(n):
            for y in(.82,.46):cyl('cord',[(x,y-.12*4*t*(1-t),a+w*(i+t),.017) for t in np.linspace(0,1,7)],6,local=False,h='')
        SOL.append(['r',float(x),float((a+b)/2),0,-.10,.10,-L_/2,L_/2])
    e=lambda cx,cz,rx,rz,k=0:Polygon([tuple(w2(cx+rx*cos(t)*(1+.10*sin(3*t+k)),cz+rz*sin(t)*(1+.08*cos(4*t+k)))) for t in np.linspace(0,2*pi,40)[:-1]])
    drv=unary_union(drives).buffer(.25);chips=unary_union([e(.3,-.4,5.3,4.1),e(-.6,-11.9,2.9,3.4,1),e(-.5,-7.0,1.7,3.0,2)]).difference(drv);flat('bed',chips,.036)
    BEDS=[e(-6.9,-3.6,1.5,2.2,.5),e(6.6,-6.2,1.9,1.8,2.),e(3.2,-12.6,1.6,1.7,1.),e(-5.0,-14.4,2.4,1.2,3.),e(-5.6,6.9,2.3,1.5,.2),e(4.2,7.6,2.0,1.5,1.4)]
    for b_ in BEDS:flat('bed',b_.difference(chips).difference(drv),.05)
    def old(x,z,h_,r,crown,kind,seed,dens=1.):   # an old tree: roots, a bent trunk, great limbs, a crown of several clumps set high above the roofs
        q=np.random.default_rng(seed);p=w2(x,z);b=q.uniform(-.5,.5,2);T_=[(p[0],-.15,p[1],r*1.35),(p[0]+b[0]*.1,.5,p[1]+b[1]*.1,r*1.02),(p[0]+b[0]*.5,h_*.28,p[1]+b[1]*.5,r*.88),(p[0]+b[0],h_*.52,p[1]+b[1],r*.72),(p[0]+b[0]*.6,h_*.74,p[1]+b[1]*.6,r*.45),(p[0],h_*.92,p[1],r*.16)];cyl('bark',T_,12,local=False,h='')
        for k in range(6):a=k*pi/3+q.uniform(-.3,.3);cyl('bark',[(p[0]+cos(a)*r*.5,.42,p[1]+sin(a)*r*.5,r*.42),(p[0]+cos(a)*r*1.5,.14,p[1]+sin(a)*r*1.5,r*.28),(p[0]+cos(a)*r*2.6,-.06,p[1]+sin(a)*r*2.6,r*.12)],7,local=False,h='')
        for k,(dx,dy,dz,R_) in enumerate(crown):
            c=np.array([p[0]+dx,h_*dy,p[1]+dz]);s_=np.array([p[0]+b[0]*.8,h_*(.44+.05*(k%4)),p[1]+b[1]*.8]);m=(s_+c)/2+np.array([0,-.35,0]);cyl('bark',[(*s_,r*.40),(*m,r*.26),(*c,r*.09)],7,local=False,h='');leaves(kind,tuple(c),(R_,R_*.62,R_),int(210*dens*(R_/2.2)**1.4),.44,h='')
        SOL.append(['c',float(p[0]),float(p[1]),r*1.15])
    ring=lambda n,R,dy,r0,k=0.:[(R*cos(k+i*2*pi/n),dy+.05*((i*3)%4-1.5)/1.5,R*sin(k+i*2*pi/n),r0*(1+.12*((i*2)%3-1))) for i in range(n)]
    old(-6.6,-3.4,15.2,.46,ring(6,2.7,.80,2.1,.3)+[(0,.96,0,2.2),(1.0,.88,-.8,2.0)],'leafA',5)
    old(6.9,-6.0,14.2,.42,ring(5,2.6,.80,2.1,1.)+[(0,.95,0,2.1),(-.8,.87,.8,1.9)],'leafB',9)
    old(3.6,-12.8,12.6,.36,ring(5,2.2,.80,1.8,.6)+[(0,.96,0,1.8)],'leafA',12)
    old(-5.2,-14.2,13.4,.38,ring(5,2.3,.78,1.9,.1)+[(0,.95,0,1.9)],'leafB',15)
    old(-7.4,6.6,10.6,.30,ring(5,1.8,.76,1.6,.9)+[(0,.94,0,1.6)],'leafA',21)
    for lx,lz,h_ in((9.8,-13.8,8.6),(-10.8,-8.8,9.2),(11.9,-3.6,7.6)):g_=w2(lx,lz);tree(g_[0],g_[1],h_,'leafA',1.05)
    def fern(x,z,s=1.):
        p=w2(x,z);P=[];N=[];F=[];T=[]
        for i in range(13):
            a=i*2.4+x;l=s*rnd.uniform(.42,.66);o=np.array([cos(a),0,sin(a)]);sd=np.array([-sin(a),0,cos(a)])
            for j in range(6):
                t=(j+.6)/6;c=np.array([p[0],.05,p[1]])+o*l*t*.9+np.array([0,l*(1.15*t-.95*t*t),0]);w=l*.24*sin(pi*min(1,t*.85+.12));k=len(P)
                for q_ in(-1,1):P+=[c-o*w*.18,c+o*w*.30,c+sd*q_*w+o*w*.35-np.array([0,w*.22,0])];N+=[[o[0]*.3,1,o[2]*.3]]*3;T+=[.35+.5*t]*3;kk=len(P)-3;F+=[[kk,kk+1,kk+2],[kk,kk+2,kk+1]]
        tris('leafB',np.array(P),np.array(N,float),np.array(F),np.array(T)) if 0 else verts('cactus',np.array(P),np.array(N,float),np.array(F),'',np.array(T),False,'')
    def spire(x,z,h,m):
        p=w2(x,z);cyl('cactus',[(p[0],0,p[1],.014),(p[0],h,p[1],.006)],5,local=False,h='');leaves('leafN',(p[0],.15,p[1]),(.22,.14,.22),12,.13,h='');[leaves(m,(p[0],h*(.45+.13*i),p[1]),(.085-.012*i,.09,.085-.012*i),9,.075,h='') for i in range(5)]
    def toad(x,z,s,C):p=w2(x,z);cyl('white',[(p[0],0,p[1],.05*s),(p[0],.16*s,p[1],.036*s)],7,local=False,h='');cyl(C,[(p[0],.13*s,p[1],.13*s),(p[0],.17*s,p[1],.128*s),(p[0],.225*s,p[1],.085*s),(p[0],.245*s,p[1],.02*s)],10,local=False,h='')
    for i,b_ in enumerate(BEDS):
        x0,z0,x1,z1=b_.bounds;k=0
        for _ in range(400):
            if k>=13:break
            P=Point(rnd.uniform(x0,x1),rnd.uniform(z0,z1))
            if not b_.buffer(-.25).contains(P) or chips.intersects(P.buffer(.3)) or any(s[0]=='c' and np.hypot(P.x-s[1],P.y-s[2])<s[3]+.25 for s in SOL):continue
            l=(np.linalg.inv(R_)@np.array([P.x-H[LOT][0],0,P.y-H[LOT][1]]))[[0,2]];k+=1
            if k%5==0:spire(l[0],l[1],1.0+.3*rnd.random(),('leafF','leafP')[k%2])
            elif k%5==3:toad(l[0],l[1],rnd.uniform(.8,1.7),'mred' if k%2 else '#d8b98a')
            else:fern(l[0],l[1],rnd.uniform(.9,1.4))
    for lx,lz,s in((-8.7,-4.7,.55),(-8.3,-5.6,.36),(8.6,-6.9,.6),(5.0,-10.6,.42),(-6.2,-12.3,.5),(-3.4,6.2,.38),(5.9,8.6,.45),(-9.9,3.4,.52)):p=w2(lx,lz);rock(p[0],p[1],s)
def missionyard():
    # a clipped lawn behind a low white wall with tile on top, palms, agave and lavender in gravel beds, a tiled fountain in the garden behind
    at(LOT);cur[:]=[LOT,np.eye(3),np.zeros(3)];x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.15,y0+1.15),(SIDE*DRV-1.9,SIDE*DRV+1.9)]);ends=[-HALF+.9,*[v for g_ in gaps for v in g_],HALF-.9]
    for a,b in zip(ends[::2],ends[1::2]):
        L_=b-a
        if L_<.5:continue
        B('skin',.22,.72,L_,(x,.34,(a+b)/2),key='ext.0');SOL.append(['r',float(x),float((a+b)/2),0,-.17,.17,-L_/2,L_/2]);n=round(L_/.22)
        for i in range(n):cyl('terra',[(x-.17,.73,a+L_*(i+.5)/n,.085),(x+.17,.73,a+L_*(i+.5)/n,.085)],7,local=False,h='')
    for z in [v for g_ in gaps for v in g_]:
        if abs(z)<HALF:B('skin',.40,1.12,.40,(x,.54,z),key='ext.0');B('terra',.50,.06,.50,(x,1.13,z));cyl('terra',[(x,1.16+.13*(1-np.cos(t)),z,max(.002,.13*np.sin(t))) for t in np.linspace(.2,pi,7)],12,local=False,h='');SOL.append(['c',float(x),float(z),.29])
    cur[:]=['',np.eye(3),np.zeros(3)];BEDS=[(-7.0,-1.5,5.05,6.3),(1.6,7.0,5.75,6.9),(-9.4,-8.3,-4.5,4.5),(-9.4,8.6,-16.4,-15.0)]
    for b_ in BEDS:flat('bed',quad_(*b_),.05)
    def lav(x,z,h=.55):p=w2(x,z);leaves('leafN',(p[0],h*.35,p[1]),(.27,h*.32,.27),26,.10,h='');leaves('leafP',(p[0],h*.85,p[1]),(.26,h*.28,.26),24,.075,h='')
    for x_ in np.arange(-6.6,-3.3,.62):lav(x_,5.95)
    for x_ in np.arange(2.0,6.9,.62):lav(x_,6.4)
    for i,z_ in enumerate(np.arange(-4.1,4.3,.85)):p=w2(-8.85,z_);agave(p[0],p[1],.42+.1*(i%3)) if i%2==0 else lav(-8.85,z_,.62)
    for i,x_ in enumerate(np.arange(-9.0,8.4,.78)):p=w2(x_,-15.7);leaves('leafB',(p[0],.8,p[1]),(.46,.85,.42),44,.16,h='');i%3==0 and leaves('leafF',(p[0],1.25,p[1]),(.42,.45,.40),30,.12,h='');SOL.append(['c',float(p[0]),float(p[1]),.42])
    def palm_(x,z,hh=6.2,n=15):   # a fan palm: ringed trunk, a skirt of old leaves, a round head
        p=w2(x,z);b=rnd.uniform(-.25,.25,2);T_=[(p[0]+b[0]*t*t,hh*t,p[1]+b[1]*t*t,.20-.075*t) for t in np.linspace(0,1,14)];cyl('bark',[(a_,y_,c_,r_*(1.06 if k%2 else .96)) for k,(a_,y_,c_,r_) in enumerate(T_)],10,local=False,h='');o=np.array(T_[-1][:3])
        for i in range(n):
            a=i*2.39996;e=np.sin(i*1.7)*.35+.35;d=np.array([np.cos(a)*np.cos(e),np.sin(e),np.sin(a)*np.cos(e)]);q=o+d*.75;cyl('cactus',[(*o,.018),(*q,.010)],4,local=False,h='');s_=np.cross(d,[0,1,0]);s_/=np.linalg.norm(s_)+1e-9;u_=np.cross(s_,d);P=[q];
            for k in range(9):f=(k-4)*.30;P.append(q+(d*np.cos(f)+s_*np.sin(f))*(.80-.03*abs(k-4))-np.array([0,.10+.02*abs(k-4),0]))
            fan('leafA' if 0 else 'cactus',P,[[0,j,j+1] for j in range(1,9)],[u_ if u_[1]>0 else -u_]*len(P))
        SOL.append(['c',float(p[0]),float(p[1]),.26])
    for x_,z_,h_ in((-9.4,8.4,6.6),(5.9,9.3,5.6),(-8.6,-10.4,7.2),(7.4,-12.4,6.2)):palm_(x_,z_,h_)
    # the fountain: an eight-sided tiled basin with a bowl on a column
    c=w2(-.4,-11.6);R_=1.35
    for i in range(8):a=(i+.5)*pi/4;l=2*R_*np.tan(pi/8);B('skin',l+.10,.46,.18,(c[0]+R_*np.cos(a),.21,c[1]+R_*np.sin(a)),ry=pi/2-a,key='ext.0');B('terra',l+.16,.05,.28,(c[0]+R_*np.cos(a),.46,c[1]+R_*np.sin(a)),ry=pi/2-a)
    lat=[(.16,.0),(.12,.12),(.09,.55),(.12,.80),(.40,.98),(.46,1.06),(.40,1.03),(.08,.96),(.06,1.22),(.17,1.33),(.15,1.31),(.02,1.29)];cyl('stonec',[(c[0],y_,c[1],r_) for r_,y_ in lat],18,local=False,h='');SOL.append(['c',float(c[0]),float(c[1]),1.55]);flat('walk',quad_(-2.7,1.9,-13.9,-9.3),.045);flat('walk',quad_(2.3,3.9,-9.4,-8.0),.045);flat('walk',quad_(1.8,3.9,-10.6,-9.3),.046)
    FT=Point(*c).buffer(1.55)
    for lx,lz,h_,l,k_ in((-9.8,-13.6,4.8,'leafB',.95),(9.0,-6.8,4.4,'leafB',.8)):g_=w2(lx,lz);tree(g_[0],g_[1],h_,l,k_)
def coffeeyard():
    # a farm garden in the hills: rows of coffee bushes with red berries, banana plants, a split bamboo fence, bright flowers along the path
    at(LOT);cur[:]=['',np.eye(3),np.zeros(3)];x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.15,y0+1.15),(SIDE*DRV-1.9,SIDE*DRV+1.9)]);ends=[-HALF+.9,*[v for g_ in gaps for v in g_],HALF-.9]
    for a,b in zip(ends[::2],ends[1::2]):
        L_=b-a
        if L_<.6:continue
        SOL.append(['r',float(x),float((a+b)/2),0,-.12,.12,-L_/2,L_/2]);n=max(1,round(L_/1.4))
        for i in range(n+1):cyl('leafA' if 0 else 'cedarc',[(x,-.05,a+L_*i/n,.050),(x,1.05,a+L_*i/n,.046)],8,local=False,h='')
        for y_ in(.30,.62,.94):cyl('cedarc',[(x,y_,a-.05,.036),(x,y_+.01,b+.05,.034)],8,local=False,h='')
    BEDS=[(-6.4,-1.4,5.35,6.2),(1.4,6.4,5.35,6.2),(-9.4,8.8,-17.0,-10.4)]
    for b_ in BEDS:flat('bed',quad_(*b_),.05)
    def bush(x,z,h=1.15):   # coffee: glossy leaves in layers, berries red and green along the twigs
        p=w2(x,z);cyl('bark',[(p[0],0,p[1],.03),(p[0],h*.6,p[1],.02)],5,local=False,h='')
        for k in range(3):leaves('leafB',(p[0],h*(.34+.24*k),p[1]),(.46-.10*k,.16,.46-.10*k),26-5*k,.17,h='')
        leaves('flowR',(p[0],h*.55,p[1]),(.42,h*.30,.42),16,.045,h='');SOL.append(['c',float(p[0]),float(p[1]),.30])
    for j,z_ in enumerate((-11.1,-12.6,-14.1,-15.6)):
        for i,x_ in enumerate(np.arange(-8.8,8.4,1.15)):bush(x_+.5*(j%2)+rnd.uniform(-.08,.08),z_+rnd.uniform(-.08,.08),rnd.uniform(1.0,1.35))
    def banana(x,z,h=3.0):   # a soft trunk and long arching leaves
        p=w2(x,z);cyl('cactus',[(p[0],-.05,p[1],.13),(p[0],h*.35,p[1],.105),(p[0],h*.62,p[1],.07)],9,local=False,h='');o=np.array([p[0],h*.60,p[1]]);SOL.append(['c',float(p[0]),float(p[1]),.22])
        for i in range(9):
            a=i*2.39996+x;e=rnd.uniform(.55,1.15);l=rnd.uniform(1.3,1.8);d=np.array([np.cos(a),0,np.sin(a)]);s_=np.array([-np.sin(a),0,np.cos(a)]);T_=np.linspace(0,1,7);c_=[o+d*l*t_*np.cos(e*(1-t_*.9))+np.array([0,l*(np.sin(e)*t_-.62*t_*t_),0]) for t_ in T_];w_=[.03,.15,.23,.25,.22,.14,.01]
            for q in(1,-1):
                P=[];F=[]
                for k in range(7):P+=[c_[k],c_[k]+s_*q*w_[k]-np.array([0,.07*w_[k]/.25,0])]
                for k in range(6):F+=[[2*k,2*k+1,2*k+3],[2*k,2*k+3,2*k+2]]
                fan('cactus',P,F,[(0,1,0)]*len(P))
    for x_,z_,h_ in((-8.9,7.2,3.1),(-9.8,5.9,2.7),(-8.2,-8.9,3.3),(-9.4,-8.0,2.8),(6.4,8.9,2.9),(7.3,-8.2,3.2),(8.4,-9.2,2.7)):banana(x_,z_,h_)
    for i,x_ in enumerate(np.arange(-6.0,-1.5,.42)):p=w2(x_,5.75);leaves('leafB',(p[0],.24,p[1]),(.24,.22,.26),18,.12,h='');leaves(('flowR','flowY','flowR','flowW')[i%4],(p[0],.46,p[1]),(.24,.10,.26),16,.08,h='')
    for i,x_ in enumerate(np.arange(1.7,6.3,.42)):p=w2(x_,5.75);leaves('leafB',(p[0],.24,p[1]),(.24,.22,.26),18,.12,h='');leaves(('flowY','flowR','flowW','flowR')[i%4],(p[0],.46,p[1]),(.24,.10,.26),16,.08,h='')
    # beans drying in a thin layer on the patio, raked into lines; flowers in the hanging baskets
    at(LOT)
    for i in range(7):p=loc((-4.9+.0*i,.012,-7.2+.36*i));B('soil' if 0 else 'cedarc',2.3,.018,.27,p,ry=Q.get('ry',0) if 0 else (pi/2 if 1 else 0))
    PX=[-6.47,-4.15,-1.95,1.95,4.15,6.47]
    for a,b in zip(PX,PX[1:]):
        for y_ in(2.98-.24-.46,2.98+2.7-.16-.46):p=loc(((a+b)/2,y_,4.83));leaves('leafB',p,(.19,.13,.17),16,.11,h='');leaves(('flowR','flowY','flowP')[int(abs(a)*3)%3],(p[0],p[1]+.05,p[2]),(.19,.12,.17),14,.065,h='')
    cur[:]=['',np.eye(3),np.zeros(3)]
    for lx,lz,h_,l,k_ in((-10.2,-13.2,5.4,'leafA',1.1),(9.2,2.2,4.6,'leafA',.95)):g_=w2(lx,lz);tree(g_[0],g_[1],h_,l,k_)
def bauhyard():
    # a plain lawn with square slabs set apart in it, white birches in a row, low blocks of clipped hedge, a white post-and-tube fence
    at(LOT);cur[:]=['',np.eye(3),np.zeros(3)];x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.15,y0+1.15),(SIDE*DRV-1.9,SIDE*DRV+1.9)]);ends=[-HALF+.9,*[v for g_ in gaps for v in g_],HALF-.9]
    for a,b in zip(ends[::2],ends[1::2]):
        L_=b-a
        if L_<.5:continue
        SOL.append(['r',float(x),float((a+b)/2),0,-.12,.12,-L_/2,L_/2]);n=max(1,round(L_/1.7));B('white',.16,.24,L_,(x,.10,(a+b)/2))
        for i in range(n+1):B('white',.09,.86,.09,(x,.43,a+L_*i/n))
        for y_ in(.50,.80):cyl('black',[(x,y_,a,.018),(x,y_,b,.018)],7,local=False,h='')
    for x0,x1,z0,z1 in((2.4,5.9,5.0,6.0),(-5.9,-2.6,5.0,5.9),(-7.8,-7.0,1.2,4.6)):   # clipped blocks of hedge
        c=w2((x0+x1)/2,(z0+z1)/2);L_,D_=x1-x0,z1-z0;n=int(L_*D_*34)
        P_=[w2(rnd.uniform(x0,x1),rnd.uniform(z0,z1)) for _ in range(max(2,round(L_*D_/.55)))]
        for p in P_:leaves('leafB',(p[0],.34,p[1]),(.42,.34,.42),40,.12,h='')
        n=max(1,round(max(L_,D_)/.7))
        for i in range(n):u=w2(x0+L_*(i+.5)/n if L_>D_ else (x0+x1)/2,(z0+z1)/2 if L_>D_ else z0+D_*(i+.5)/n);SOL.append(['c',float(u[0]),float(u[1]),.45])
    for i in range(5):   # square slabs with grass between them, from the back terrace to a round bed
        flat('walk',quad_(2.75,3.65,-9.35-1.12*i,-8.45-1.12*i),.05)
    for i,(X,Z,h_) in enumerate(((-8.6,-6.0,6.2),(-8.2,-8.2,6.8),(-8.7,-10.4,6.0),(-6.4,-11.6,6.6),(8.4,-9.6,6.4),(8.6,3.6,5.8))):   # birches
        p=w2(X,Z);lx,lz=rnd.uniform(-.25,.25,2);T_=[(p[0]+lx*t*t,h_*t,p[1]+lz*t*t,.10*(1-t)+.02) for t in np.linspace(0,1,15)];cyl('white',T_,8,local=False,h='')
        for k in range(16):t=.06+.055*k;a=k*2.4;q=np.array([p[0]+lx*t*t,h_*t,p[1]+lz*t*t]);r=.10*(1-t)+.022;d=np.array([np.cos(a),0,np.sin(a)]);cyl('black',[(*(q+d*r*.72+np.array([0,-.018,0])),r*.34),(*(q+d*r*.72+np.array([0,.018,0])),r*.34)],5,local=False,h='')
        for k in range(11):t=.42+.055*k;a=k*2.4;R_=(1.25-.9*(t-.42)/.6);q=(p[0]+lx*t*t+R_*.6*np.cos(a),h_*t+.1,p[1]+lz*t*t+R_*.6*np.sin(a));leaves('leafA' if k%3 else 'leafY',q,(.62*R_,.46,.62*R_),34,.15,h='')
        SOL.append(['c',float(p[0]),float(p[1]),.18])
def swahyard():
    # a sandy lane town by the sea: raked coral sand, coconut palms, bougainvillea on the wall, a frangipani, aloes, a low wall of coral stone with an open gate
    at(LOT);cur[:]=[LOT,np.eye(3),np.zeros(3)];x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.15,y0+1.15),(SIDE*DRV-1.9,SIDE*DRV+1.9)]);ends=[-HALF+.9,*[v for g_ in gaps for v in g_],HALF-.9]
    for a,b in zip(ends[::2],ends[1::2]):
        L_=b-a
        if L_<.5:continue
        B('skin',.30,.80,L_,(x,.37,(a+b)/2),key='ext.0');B('stonec',.38,.07,L_+.04,(x,.80,(a+b)/2));SOL.append(['r',float(x),float((a+b)/2),0,-.21,.21,-L_/2,L_/2]);n=max(1,round(L_/.8))
        for i in range(n):B('stonec',.24,.13,.26,(x,.88,a+L_*(i+.5)/n));B('stonec',.18,.10,.12,(x,.99,a+L_*(i+.5)/n))
    for z in [v for g_ in gaps for v in g_]:
        if abs(z)<HALF:B('skin',.46,1.30,.46,(x,.62,z),key='ext.0');B('stonec',.56,.07,.56,(x,1.30,z));B('stonec',.34,.12,.34,(x,1.39,z));B('stonec',.18,.12,.18,(x,1.50,z));SOL.append(['c',float(x),float(z),.32])
    cur[:]=['',np.eye(3),np.zeros(3)]
    def coco(X,Z,h_,lx,lz,n=17):   # coconut palm: leaning ringed trunk, long drooping leaves of many narrow blades, a bunch of nuts
        p=w2(X,Z);T_=[(p[0]+lx*t*t,h_*t,p[1]+lz*t*t,.17-.07*t+.07*(t<.04)+.010*(k%2)) for k,t in enumerate(np.linspace(0,1,18))];cyl('palmt',T_,9,local=False,h='');o=np.array(T_[-1][:3])
        for i in range(n):
            a=i*2.39996;e=.75-1.35*i/n;d=np.array([np.cos(a),0,np.sin(a)]);s_=np.array([-d[2],0,d[0]]);L_=2.35;Q=[o+d*L_*t*np.cos(e)+np.array([0,L_*(t*np.sin(e)-.62*t*t),0]) for t in np.linspace(0,1,9)]
            for q in(-1,1):
                P=[];F=[];N=[]
                for j in range(9):t=j/8;w=.46*np.sin(pi*min(1,.10+.90*t))**.7+.02;k=len(P);P+=[Q[j],Q[j]+s_*q*w-np.array([0,.30*w+.10*(j%2)*w,0])+d*.10];N+=[(0,1.,0),(q*s_[0]*.4,.9,q*s_[2]*.4)]
                for j in range(8):F+=[[2*j,2*j+1,2*j+3],[2*j,2*j+3,2*j+2]] if q<0 else [[2*j,2*j+3,2*j+1],[2*j,2*j+2,2*j+3]]
                fan('palmf',P,F,N)
        for i in range(7):a=i*2.4;c_=o+np.array([.20*np.cos(a),-.16-.05*(i%3),.20*np.sin(a)]);cyl('leafA' if i%2 else 'terra',[(c_[0],c_[1]-.12,c_[2],.02),(c_[0],c_[1]-.05,c_[2],.10),(c_[0],c_[1]+.05,c_[2],.10),(c_[0],c_[1]+.12,c_[2],.02)],7,local=False,h='')
        SOL.append(['c',float(p[0]),float(p[1]),.24])
    for X,Z,h_,lx,lz in((-8.0,9.8,6.4,.9,.5),(-9.4,5.2,7.4,-.6,.9),(8.4,-2.8,7.8,.8,-.5),(-8.4,-8.6,6.6,-.5,-.8),(3.4,-9.6,7.0,.6,-.7)):coco(X,Z,h_,lx,lz)
    def bush(x_,z_,c,k=1.):p=w2(x_,z_);leaves('leafB',(p[0],.50*k,p[1]),(.60*k,.50*k,.60*k),46,.16,h='');leaves(c,(p[0],.86*k,p[1]),(.56*k,.36*k,.56*k),52,.12,h='');SOL.append(['c',float(p[0]),float(p[1]),.5*k])
    for x_,z_,c,k in((-5.0,8.5,'flowP',1.15),(-3.6,8.4,'flowP',.95),(3.7,8.45,'flowP',1.05),(5.1,8.5,'flowF' if 0 else 'flowP',1.2),(-6.7,1.2,'flowP',1.),(-6.7,-4.4,'flowB',.9)):bush(x_,z_,c,k)
    for i,(x_,z_) in enumerate(((-6.8,3.0),(-6.9,4.2),(6.9,3.2),(7.0,4.6),(-2.9,10.6),(2.9,10.5),(6.8,-6.6))):p=w2(x_,z_);agave(p[0],p[1],.42+.10*(i%3))
    # an upturned water boat resting on two logs by the wall, and big jars
    for x_,z_,r in((2.75,8.35,.24),(-2.75,8.4,.27)):p=w2(x_,z_);cyl('terra',[(p[0],0,p[1],r*.6),(p[0],r*.9,p[1],r*1.15),(p[0],r*1.9,p[1],r*1.0),(p[0],r*2.4,p[1],r*.55),(p[0],r*2.6,p[1],r*.62)],16,local=False,h='');SOL.append(['c',float(p[0]),float(p[1]),r*1.2])
def tideyard():
    # an inlet of the sea comes in under the house: pebble shore, dark still water, reeds and bright hydrangeas, a board fence, a pine bent by the wind
    at(LOT);cur[:]=['',np.eye(3),np.zeros(3)]
    W_=[(-7.6,-1.0),(-6.2,-.1),(-2.0,.35),(2.4,.1),(5.6,-.8),(7.1,-3.0),(7.6,-6.5),(6.8,-10.2),(4.2,-13.0),(.4,-14.0),(-3.8,-13.6),(-7.0,-11.6),(-8.5,-8.0),(-8.4,-4.0)]
    t=np.linspace(0,1,len(W_)+1);from scipy.interpolate import CubicSpline;C_=CubicSpline(t,np.array(W_+[W_[0]]),bc_type='periodic')(np.linspace(0,1,73)[:-1]);sea=Polygon([w2(a,b) for a,b in C_]);bank=sea.buffer(.75).difference(sea.buffer(-.10)).difference(pv.buffer(.05));flat('gravel',bank,.045)
    import shapely.ops as so
    tr=[q for q in so.triangulate(sea.segmentize(1.2)) if sea.contains(q.representative_point())]
    P=[];F=[]
    for q in tr:k=len(P);xy=list(q.exterior.coords)[:3];P+=[(a,.058,b) for a,b in xy];(ax,az),(bx_,bz),(cx_,cz)=xy;F.append([k,k+1,k+2] if (bz-az)*(cx_-ax)-(bx_-ax)*(cz-az)>0 else [k,k+2,k+1])
    fan('tide',P,F,[(0,1,0)]*len(P))
    for i in range(0,72,1):   # stones along the shore
        a,b=C_[i];r=.10+.09*((i*7)%5)/5;p=w2(a*1.045+.1*((i*3)%4-1.5),(b+6.5)*1.045-6.5+.1*((i*5)%4-1.5));clear.contains(Point(*p)) or cyl('granr' if i%3 else 'stonec',[(p[0],-.05,p[1],r*.8),(p[0],r*.35,p[1],r),(p[0],r*.75,p[1],r*.6),(p[0],r*.9,p[1],.01)],7,local=False,h='')
    q=[C_[i] for i in range(0,72,3)]
    for i,(a,b) in enumerate(q):   # the shore keeps walkers dry
        if b<-8.6 or abs(a)>5.9:p=w2(a,b);SOL.append(['c',float(p[0]),float(p[1]),.75])
    for a,b in((7.0,-3.6),(7.5,-5.2),(7.3,-8.2),(-8.3,-9.0),(-7.6,-10.6),(-4.6,-13.3),(2.2,-13.5),(5.4,-11.9)):
        p=w2(a,b)
        for k in range(16):t_=k*2.4;r=.30*np.sqrt(k/16);h_=.75+.35*((k*5)%7)/7;x_,z_=p[0]+r*np.cos(t_),p[1]+r*np.sin(t_);cyl('mgrass' if k%4 else 'duneg',[(x_,0,z_,.012),(x_+.05*np.cos(t_),h_*.6,z_+.05*np.sin(t_),.010),(x_+.16*np.cos(t_),h_,z_+.16*np.sin(t_),.002)],4,local=False,h='')
    def hyd(x,z,c,k=1.):p=w2(x,z);leaves('leafB',(p[0],.42*k,p[1]),(.55*k,.42*k,.55*k),44,.17,h='');leaves(c,(p[0],.72*k,p[1]),(.50*k,.26*k,.50*k),40,.13,h='');SOL.append(['c',float(p[0]),float(p[1]),.5*k])
    for x_,z_,c in((-4.2,5.55,'flowB'),(-2.9,5.6,'flowP'),(-1.6,5.5,'flowB'),(5.1,5.6,'flowP'),(6.4,5.3,'flowB')):hyd(x_,z_,c)
    x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.15,y0+1.15),(SIDE*DRV-1.9,SIDE*DRV+1.9)]);ends=[-HALF+.9,*[v for g_ in gaps for v in g_],HALF-.9]
    for a,b in zip(ends[::2],ends[1::2]):   # a fence of split boards, tops cut to points
        L_=b-a
        if L_<.6:continue
        SOL.append(['r',float(x),float((a+b)/2),0,-.12,.12,-L_/2,L_/2]);n=max(1,round(L_/.19));[B('silver' if 0 else 'cedarc',.035,.06,L_,(x+.035,y_,(a+b)/2)) for y_ in(.28,.72)]
        for i in range(n):z=a+L_*(i+.5)/n;B('cedarc',.022,.94+.05*((i*7)%3),.13,(x,.46,z))
    cur[:]=['',np.eye(3),np.zeros(3)]
    for lx,lz,h_,l,k_ in((-10.4,3.4,4.6,'leafA',.95),(10.0,-9.5,5.8,'leafN',1.0),(-10.6,-15.2,5.0,'leafN',1.0)):g_=w2(lx,lz);tree(g_[0],g_[1],h_,l,k_)
def alpyard():
    # a mountain hay meadow: long grass and flowers, rail fences on crossed stakes, a trough cut from a log with water running into it, wood stacked by the wall, tall firs behind
    at(LOT);cur[:]=['',np.eye(3),np.zeros(3)];x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.15,y0+1.15),(SIDE*DRV-1.95,SIDE*DRV+1.95)]);ends=[-HALF+.9,*[v for g_ in gaps for v in g_],HALF-.9]
    for a,b in zip(ends[::2],ends[1::2]):   # slanting poles laid through pairs of stakes, the old way of the mountains
        L_=b-a
        if L_<.6:continue
        n=max(1,round(L_/1.5));SOL.append(['r',float(x),float((a+b)/2),0,-.14,.14,-L_/2,L_/2])
        for i in range(n+1):
            z=a+L_*i/n
            for q in(-1,1):cyl('bark',[(x+q*.13,-.05,z+q*.05,.030),(x-q*.05,1.05,z-q*.03,.024)],6,local=False,h='')
        for i in range(n):
            z=a+L_*i/n;e=a+L_*(i+1)/n
            for k in range(3):cyl('barkd' if 0 else 'cedarc',[(x,.20+.27*k,z-.08,.040),(x,.36+.27*k,e+.08,.034)],7,local=False,h='')
    # the trough and its spout
    p=w2(6.6,8.2);q=w2(8.7,8.6);d=np.array([q[0]-p[0],q[1]-p[1]]);l=np.hypot(*d);d/=l;c=((p[0]+q[0])/2,(p[1]+q[1])/2);ry=np.arctan2(-d[1],d[0])
    B('bark',l,.10,.62,(c[0],.30,c[1]),ry=ry)
    for s_ in(-1,1):o=(c[0]-d[1]*.27*s_,c[1]+d[0]*.27*s_);B('bark',l,.36,.09,(o[0],.50,o[1]),ry=ry);o=(c[0]+d[0]*(l/2-.05)*s_,c[1]+d[1]*(l/2-.05)*s_);B('bark',.10,.36,.56,(o[0],.50,o[1]),ry=ry);o=(c[0]+d[0]*l*.3*s_,c[1]+d[1]*l*.3*s_);B('stonec',.26,.27,.58,(o[0],.12,o[1]),ry=ry)
    B('pondw' if 'pondw' in globals() else 'blue' if 0 else 'glassw' if 0 else 'white',.01,.01,.01,(c[0],.3,c[1]));g_=(c[0]+d[0]*(l/2+.16),c[1]+d[1]*(l/2+.16));cyl('bark',[(g_[0],-.05,g_[1],.11),(g_[0],1.25,g_[1],.095)],10,local=False,h='');cyl('cedarc',[(g_[0],.92,g_[1],.035),(g_[0]-d[0]*.42,.88,g_[1]-d[1]*.42,.030)],8,local=False,h='');SOL.append(['c',float(c[0]),float(c[1]),.75]);SOL.append(['c',float(g_[0]),float(g_[1]),.2])
    for x,z in [p for p in place(3,1.9,24,33)]+place(2,1.8,15,23,test=lambda x,z:abs(z)>7.5):pine(x,z,rnd.uniform(6.6,9.4))
    CLR=clear.buffer(-.1);dens=lambda x,z:sin(x*.55+1.3)+sin(z*.48+.4)+.6*sin(x*1.3-z*.9)
    for i in range(2300):
        x,z=SIDE*rnd.uniform(IN+.9,BK-1.2),rnd.uniform(-HALF+1,HALF-1);q=dens(x,z)
        if q<-.7+rnd.uniform(-.5,.5) or not LAND.contains(Point(x,z)) or CLR.contains(Point(x,z)):continue
        if i%3==0:tuft(x,z,rnd.uniform(.26,.48),8)
        elif q>-.1 or i%4==0:
            m=('flowW','flowY','flowB','flowW','flowY','flowR')[int(sin(x*.4)*1.5+cos(z*.5)*1.5+3+rnd.uniform(-.8,.8))%6]
            for _ in range(int(rnd.integers(2,5))):flower(x+rnd.normal()*.22,z+rnd.normal()*.22,rnd.uniform(.20,.40),m,rnd.uniform(.040,.062))
    for x,z in place(4,.8,8,33):r=rnd.uniform(.25,.55);rock(x,z,r,0,.6,'stonec')
    # flowers in the boxes along the balcony, and wood under the eaves
    at(LOT);r_=np.random.default_rng(5)
    for a,b in((-5.2,-1.95),(-1.5,1.5),(1.95,5.2)):
        for i in range(round((b-a)/.24)):p=loc((a+.12+i*.24,3.78,6.09));leaves('leafB',p,(.14,.10,.10),12,.085,h='');leaves(('flowR','flowW','flowR')[i%3],(p[0],p[1]+.05,p[2]),(.14,.10,.11),12,.055,h='')
    cur[:]=['',np.eye(3),np.zeros(3)]
def tudoryard():
    # a brick wall with stone balls and a clipped hedge behind it, flower borders under the windows, yews cut in tiers, a lawn between long borders, an old oak
    at(LOT);q=-Q['gy'];x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.15,y0+1.15),(SIDE*DRV-1.85,SIDE*DRV+1.85)]);ends=[-HALF+1.1,*[v for g_ in gaps for v in g_],HALF-1.1]
    cur[:]=[LOT,np.eye(3),np.zeros(3)]
    for a,b in zip(ends[::2],ends[1::2]):
        L_=b-a
        if L_<.5:continue
        B('skin',.23,.52,L_,(x,.24,(a+b)/2),key='ext.0');B('stonec',.31,.06,L_+.04,(x,.53,(a+b)/2));SOL.append(['r',float(x),float((a+b)/2),0,-.17,.17,-L_/2,L_/2])
        if L_>1.6:
            n=max(1,round((L_-.9)/.36))
            for i in range(n):z=a+.45+(L_-.9)*(i+.5)/n;leaves('leafB',np.array([x+SIDE*.62,.46,z]),(.26,.48,.25),34,.115,h='');i%2==0 and SOL.append(['c',float(x+SIDE*.62),float(z),.27])
    for z in [v for g_ in gaps for v in g_]:
        if abs(z)<HALF:B('skin',.42,1.05,.42,(x,.50,z),key='ext.0');B('stonec',.52,.07,.52,(x,1.06,z));cyl('stonec',[(x,1.09+.15*(1-np.cos(t)),z,max(.002,.15*np.sin(t))) for t in np.linspace(.2,pi,8)],14,local=False,h='');SOL.append(['c',float(x),float(z),.3])
    cur[:]=['',np.eye(3),np.zeros(3)];BEDS=[(1.75,7.0,5.65,6.75),(-7.0,-3.85,3.75,4.75),(-8.35,-7.35,-3.9,3.4),(-9.6,-8.5,-15.4,-7.6),(1.15,2.25,-15.4,-9.6),(-9.6,8.6,-16.6,-15.5)]
    for b_ in BEDS:flat('bed',quad_(*b_),.05)
    flat('walk',quad_(-1.45,-.45,-13.9,-7.9),.045);flat('walk',quad_(-2.2,.3,-14.55,-12.05),.047)
    def clump(x,z,h,r,m,f,n=30,s=.13):p=w2(x,z);leaves(m,(p[0],h*.44,p[1]),(r,h*.44,r),n,s,h='');f and leaves(f,(p[0],h*.84,p[1]),(r*.80,h*.24,r*.80),20,.105,h='')
    def spire(x,z,h,m='leafP'):   # a tall flower like a foxglove
        p=w2(x,z);cyl('cactus',[(p[0],0,p[1],.014),(p[0],h,p[1],.006)],5,local=False,h='');leaves('leafN',(p[0],.16,p[1]),(.24,.15,.24),14,.13,h='');[leaves(m,(p[0],h*(.45+.13*i),p[1]),(.085-.012*i,.09,.085-.012*i),9,.075,h='') for i in range(5)]
    for i,x_ in enumerate(np.arange(2.0,6.9,.40)):
        k=i%4;clump(x_,6.45,.42,.27,'leafB',None,24,.10);spire(x_+.1,5.9,1.15+.15*(i%3),('leafP','leafF')[i%2]) if k<2 else clump(x_,5.95,.85,.32,'leafN',('leafP','leafF')[k%2])
    for i,x_ in enumerate(np.arange(-6.75,-3.95,.42)):clump(x_,4.5,.40,.26,'leafB',None,22,.10);clump(x_,4.0,(.72,.55)[i%2],.30,'leafN',('leafF','leafP','leafY')[i%3])
    for i,z_ in enumerate(np.arange(-3.6,3.3,.72)):clump(-7.85,z_,(1.05,.75,.9)[i%3],.40,('leafB','leafN')[i%2],('leafP','leafY','leafF')[i%3],34,.14)
    for xx in(-9.05,1.7):
        for i,z_ in enumerate(np.arange(-15.1 ,(-7.8 if xx<0 else -9.8),.66)):k=(i+(xx>0))%5;spire(xx,z_,1.25+.12*(i%3),('leafF','leafP')[i%2]) if k==0 else clump(xx+.12*(-1)**i,z_,(.7,.95,.55,.85)[k-1],.38,('leafB','leafN')[i%2],('leafP','leafY','leafF','leafP')[k-1],32,.14)
    for i,x_ in enumerate(np.arange(-9.2,8.4,.80)):p=w2(x_,-16.0);leaves('leafB',(p[0],.80,p[1]),(.48,.82,.42),46,.16,h='');SOL.append(['c',float(p[0]),float(p[1]),.42])
    def yew(x,z,k=1.):   # clipped in three tiers with a ball on top
        p=w2(x,z);cyl('bark',[(p[0],0,p[1],.06),(p[0],.4,p[1],.05)],7,local=False,h='');[leaves('leafB',(p[0],y*k,p[1]),(r*k,h_*k,r*k),n,.13,h='') for y,r,h_,n in((.52,.55,.34,80),(1.14,.40,.24,50),(1.62,.27,.18,30),(2.02,.20,.20,24))];SOL.append(['c',float(p[0]),float(p[1]),.5*k])
    for x_,z_ in((-2.35,7.6),(2.5,8.1),(-3.0,-9.2),(.45,-9.4),(-3.0,-14.6)):yew(x_,z_,.92 if z_>0 else 1.)
    for lx,lz,h_,l,k_ in((-9.8,9.0,7.8,'leafA',1.15),(6.0,-11.6,9.4,'leafA',1.4),(-10.6,-9.8,6.0,'leafP',.9),(5.4,9.4,4.6,'leafP',.75)):g_=w2(lx,lz);tree(g_[0],g_[1],h_,l,k_)
def cargoyard():
    # a low fence of boards in every color, tall grasses in rusted steel beds, birches, and plants growing on the roof
    at(LOT);q=-Q['gy'];x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.1,y0+1.1),(SIDE*DRV-1.85,SIDE*DRV+1.85)]);ends=[-HALF+1.0,*[v for g_ in gaps for v in g_],HALF-1.0];PC=['#4f8f92','#e6e0d2','#a97f55','#c8572f','#8a6a4a','#dba63a','#b98f63','#4a6a92','#ddd6c6','#7f9366','#9c4030']
    cur[:]=['',np.eye(3),np.zeros(3)];i=0
    for a,b in zip(ends[::2],ends[1::2]):
        L_=b-a
        if L_<.4:continue
        n=max(1,round(L_/.145));w=L_/n
        for y in(.28,.68):B('#5a4634',.04,.07,L_,(x,y,(a+b)/2))
        for k in range(n):i+=1;h=.92+.10*float(np.sin(i*2.3));B(PC[(i*4+(i//11))%11],.022,h,w-.016,(x+SIDE*.030*-1,.06+h/2,a+w*(k+.5)))
        for z in np.arange(a+.05,b+.01,(L_-.1)/max(1,round(L_/2.2))):B('#3b3632',.08,1.0,.08,(x+SIDE*.055,.5,z))
        SOL.append(['r',float(x),float((a+b)/2),0,-.12,.12,-L_/2,L_/2])
    BEDS=[(2.3,6.0,3.6,5.2),(-9.4,-7.5,-5.4,4.4),(-9.6,7.6,-15.0,-14.0)];C_=Q['court'];flat('gravel',quad_(*C_),.04);flat('gravel',quad_(-6.6,-1.4,5.95,7.0),.04)
    for b_ in BEDS:flat('bed',quad_(*b_),.10)
    at(LOT)
    for x0,x1,z0,z1 in BEDS:
        for w,d,cx,cz in((x1-x0+.06,.03,(x0+x1)/2,z0),(x1-x0+.06,.03,(x0+x1)/2,z1),(.03,z1-z0,x0,(z0+z1)/2),(.03,z1-z0,x1,(z0+z1)/2)):B('#7a4128',w,.24,d,(cx,q+.10,cz))
    P=[];N=[];F=[];T_=[]
    def tuft(lx,lz,n,h0,b0,y=0.):   # a clump of tall grass that bends outward
        g_=w2(lx,lz)
        for k_ in range(n):
            a=k_*2.4+rnd.uniform(-.3,.3);h=h0*rnd.uniform(.6,1.1);b=b0*rnd.uniform(.3,1.1);k=len(P);c=np.array([cos(a),0,sin(a)]);s_=np.array([-sin(a),0,cos(a)])
            for j in range(4):
                t=j/3;p_=np.array([g_[0]+.10*cos(a),y,g_[1]+.10*sin(a)])+c*b*t**2+np.array([0,h*t*(1-.16*t),0]);w=.030*(1-t*.92)
                for v in(-1,1):P.append(p_+s_*w*v);N.append(np.array([0,.8,0])+c*.5);T_.append(.55+.45*t)
            for j in range(3):u=k+2*j;F.extend([[u,u+1,u+3],[u,u+3,u+2]])
    for i,lx in enumerate(np.arange(2.7,5.9,.62)):tuft(lx,4.0+.75*(i%2),30,1.0,.42)
    for i,lz in enumerate(np.arange(-5.0,4.2,.70)):tuft(-8.1-.7*(i%2),lz,30,1.15,.45)
    for i,lx in enumerate(np.arange(-9.2,7.4,.85)):tuft(lx,-14.5+.25*(i%2),26,1.3,.45)
    P_,F_=np.array(P),np.array(F);e_=np.cross(P_[F_[:,1]]-P_[F_[:,0]],P_[F_[:,2]]-P_[F_[:,0]]);n_=np.zeros_like(P_);[np.add.at(n_,F_[:,j],e_) for j in range(3)];n_/=np.linalg.norm(n_,axis=1,keepdims=True)+1e-9;tris('cactus',P_+n_*.002,n_,F_,np.array(T_));tris('cactus',P_-n_*.002,-n_,F_[:,::-1],np.array(T_)*.9)
    cur[:]=['',np.eye(3),np.zeros(3)]
    for lx,lz in((3.4,4.75),(4.9,3.95),(-8.9,-3.6),(-8.0,-.6),(-8.9,2.6),(-6.0,-14.6),(1.0,-14.5)):p=w2(lx,lz);leaves('leafP',(p[0],.45,p[1]),(.34,.32,.34),20,.10,h='')
    top=lambda y:y+Q['gy']
    at(LOT);B('#5f7a38',4.2,.10,4.36,(3.78,2.85,0));[B('#7a4128',4.26,.14,.05,(3.78,2.87,q*2.2)) for q in(-1,1)];[B('#7a4128',.05,.14,4.36,(3.78+q*2.12,2.87,0)) for q in(-1,1)];cur[:]=['',np.eye(3),np.zeros(3)]
    for lx in np.arange(2.0,5.8,.52):   # stonecrop on the roof
        for lz in np.arange(-1.9,2.0,.55):p=w2(lx+rnd.uniform(-.15,.15),lz+rnd.uniform(-.15,.15));leaves(('leafN','leafG','leafF','leafA','leafB','leafG')[int(rnd.integers(6))],(p[0],top(2.95),p[1]),(.32,.09,.32),22,.095,h='',up=.9)
    for lx,lz,h in((-10.6,8.4,7.0),(-11.4,7.0,5.8),(10.9,-10.4,6.6),(12.0,-9.0,5.6),(-10.9,-11.8,6.8)):p=w2(lx,lz);birch(p[0],p[1],h)
    for x_,z in [(c_[0],c_[1]) for c_ in (w2(9.9,-13.0),w2(-11.0,-3.0))]:tree(x_,z,6.0,'leafA',.95)
def riadyard():
    # a low earthen wall with stepped points along the street, date palms, an olive grove behind, oleander and rosemary in stone-edged beds
    at(LOT);q=-Q['gy'];x=SIDE*(IN+.62);y0=PTHL.intersection(LineString([(x,-HALF),(x,HALF)])).y;gaps=sorted([(y0-1.15,y0+1.15),(SIDE*DRV-1.85,SIDE*DRV+1.85)]);ends=[-HALF+1.1,*[v for g_ in gaps for v in g_],HALF-1.1]
    cur[:]=['',np.eye(3),np.zeros(3)]
    for a,b in zip(ends[::2],ends[1::2]):
        L_=b-a
        if L_<.5:continue
        B('#b0604a',.26,.78,L_,(x,.37,(a+b)/2));B('#3f7a5c',.34,.07,L_+.06,(x,.79,(a+b)/2));n=max(1,round(L_/1.05))
        for i in range(n):
            z=a+L_*(i+.5)/n
            for w_,h_,o in((.40,.11,0),(.26,.10,.11),(.12,.09,.21)):B('#b0604a',.18,h_,w_,(x,.825+o+h_/2,z))
        SOL.append(['r',float(x),float((a+b)/2),0,-.17,.17,-L_/2,L_/2])
    for z in [v for g_ in gaps for v in g_]:B('#b0604a',.42,1.25,.42,(x,.60,z));B('#3f7a5c',.52,.08,.52,(x,1.26,z));B('tileg' if 0 else '#3f7a5c',.40,.10,.40,(x,1.35,z));B('#3f7a5c',.24,.10,.24,(x,1.45,z))
    BEDS=[(-7.0,-3.9,8.0,9.6),(3.9,7.0,8.0,9.6),(-9.2,-7.9,-7.0,5.6),(-9.6,8.6,-15.0,-14.3)];C_=Q['court'];flat('walk',quad_(*C_),.04)
    for b_ in BEDS:flat('bed',quad_(*b_),.045)
    at(LOT)
    for x0,x1,z0,z1 in BEDS:
        for w,d,cx,cz in((x1-x0+.24,.12,(x0+x1)/2,z0-.06),(x1-x0+.24,.12,(x0+x1)/2,z1+.06),(.12,z1-z0,x0-.06,(z0+z1)/2),(.12,z1-z0,x1+.06,(z0+z1)/2)):B('stonec',w,.13,d,(cx,q+.05,cz))
    cur[:]=['',np.eye(3),np.zeros(3)]
    def shrub(x,z,h,r,f='leafF',m='leafN'):p=w2(x,z);leaves(m,(p[0],h*.48,p[1]),(r,h*.48,r),40,.13,h='');f and leaves(f,(p[0],h*.80,p[1]),(r*.95,h*.26,r*.95),26,.115,h='');SOL.append(['c',float(p[0]),float(p[1]),r*.7])
    for s in(-1,1):
        for i,x_ in enumerate((4.35,5.05,5.75,6.5)):shrub(s*x_,8.55 if i%2 else 9.05,(.75,1.05)[i%2],.40,('leafF','leafP')[i%2],('leafN','leafB')[i%2])
    for i,z in enumerate(np.arange(-6.5,5.4,1.15)):shrub(-8.55,z,(1.3,.7,1.05)[i%3],(.52,.40,.48)[i%3],('leafP',None,'leafF')[i%3],('leafB','leafN')[i%2])
    for i,x_ in enumerate(np.arange(-9.1,8.4,1.2)):shrub(x_,-14.65,(1.5,1.1)[i%2],.55,('leafF','leafP',None)[i%3],'leafB')
    for lx,lz,h_,l in((-10.4,7.6,7.2,(.5,.3)),(-11.0,2.0,6.2,(-.4,.4)),(6.2,9.9,6.6,(-.5,.2)),(12.2,-9.2,7.4,(.3,-.5)),(-10.6,-10.4,6.8,(.4,-.3))):g_=w2(lx,lz);palm(g_[0],g_[1],h_,l)
    CT=unary_union([quad_(*b_) for b_ in BEDS]+[quad_(*C_)]).buffer(1.1);tst=lambda f:lambda x,z:f(x,z) and not CT.contains(Point(x,z))
    for x_,z in place(3,1.8,28.5,33.5,test=tst(lambda x,z:True)):tree(x_,z,4.4,'leafG',.9)
    for x_,z in place(7,.5,8.4,14,test=tst(lambda x,z:True))+place(6,.5,26,34,test=tst(lambda x,z:True)):agave(x_,z,rnd.uniform(.40,.62))
    for x_,z in place(4,.6,8.4,14,test=tst(lambda x,z:True))+place(5,.7,26,34,test=tst(lambda x,z:True)):r=rnd.uniform(.22,.42);rock(x_,z,r);rock(x_+r*1.1,z+r*.5,r*.5)
def prairyard():
    # level bands of clipped hedge, a square of tall grass and wildflowers, wide low trees; no fence
    at(LOT)
    for x0,x1,z in((-8.6,2.4,8.35),(5.4,8.6,5.75)):
        for i,x in enumerate(np.arange(x0,x1,.42)):p=loc((x,0,z));leaves('leafB',(p[0],.26,p[2]),(.27,.26,.27),26,.13,h='');SOL.append(['c',float(p[0]),float(p[2]),.26]) if i%2==0 else None
    cur[:]=['',np.eye(3),np.zeros(3)];BED_=[quad_(-9.6,-4.2,-12.6,-9.4)];[flat('bed',b,.045) for b in BED_];CT=unary_union(BED_).buffer(.8);tst=lambda f:lambda x,z:f(x,z) and not CT.contains(Point(x,z));P=[];N=[];F=[];T_=[]
    def blade(g_,a,h,b):   # one leaf of tall grass, curving out
        k=len(P);c=np.array([cos(a),0,sin(a)]);s_=np.array([-sin(a),0,cos(a)])
        for j in range(4):
            t=j/3;q=np.array([g_[0],0,g_[1]])+c*b*t**2+np.array([0,h*t*(1-.12*t),0]);w=.017*(1-t*.92)
            for v in(-1,1):P.append(q+s_*w*v);N.append(np.array([0,.8,0])+c*.5);T_.append(.55+.45*t)
        for j in range(3):u=k+2*j;F.extend([[u,u+1,u+3],[u,u+3,u+2]])
    for i in range(9):
        for j in range(5):
            g_=w2(-9.6+5.4*(i+.5+rnd.uniform(-.2,.2))/9,-12.6+3.2*(j+.5+rnd.uniform(-.2,.2))/5)
            for k in range(16):blade((g_[0]+.16*cos(k*1.9),g_[1]+.16*sin(k*2.7)),k*2.4+i,rnd.uniform(.6,1.15),rnd.uniform(.14,.42))
            if (i+j)%2:SOL.append(['c',float(g_[0]),float(g_[1]),.25])
    P_,F_=np.array(P),np.array(F);e_=np.cross(P_[F_[:,1]]-P_[F_[:,0]],P_[F_[:,2]]-P_[F_[:,0]]);n_=np.zeros_like(P_);[np.add.at(n_,F_[:,j],e_) for j in range(3)];n_/=np.linalg.norm(n_,axis=1,keepdims=True)+1e-9;tris('cactus',P_+n_*.002,n_,F_,np.array(T_));tris('cactus',P_-n_*.002,-n_,F_[:,::-1],np.array(T_)*.9)
    for a,z in place(2,2.0,9.0,12.0,test=tst(lambda x,z:SIDE*(z-Z0_)<-6.5 or SIDE*(z-Z0_)>13)):tree(a,z,5.4,'leafA',1.1)
    for a,z in place(3,2.2,27.5,33.0,test=tst(lambda x,z:True)):tree(a,z,7.6,'leafA',1.25)
def kyotoyard():
    # a dry garden beside the veranda: raked gravel round a few rocks, moss, a trained pine, a red maple, bamboo at the back
    x0,x1,z0,z1=-13.4,-6.5,-1.6,7.4;at(LOT)
    RK=[(-10.2,3.4,.62,.85),(-9.45,3.0,.34,.6),(-10.9,3.05,.30,.55),(-7.9,-.2,.44,.7),(-12.1,.3,.52,1.15),(-11.6,-.25,.28,.5),(-8.4,6.2,.36,.6)]
    Is=[(-10.2,3.2,1.25,.85),(-7.9,-.2,.70,.62),(-11.95,.1,.95,.78),(-8.4,6.2,.62,.52)]   # moss islands: centre, half sizes
    for w,d,c in((x1-x0+.28,.14,(0,z0-.07)),(x1-x0+.28,.14,(0,z1+.07))):B('stonec',w,.13,d,((x0+x1)/2,.045,c[1]))
    for x_ in(x0-.07,x1+.07):B('stonec',.14,.13,z1-z0,(x_,.045,(z0+z1)/2))
    cur[:]=['',np.eye(3),np.zeros(3)];EL=lambda cx,cz,a,b,k=0:Polygon([(cx+(a+k)*cos(t),cz+(b+k)*sin(t)) for t in np.linspace(0,2*pi,40)[:-1]]);wp=lambda g:Polygon([tuple(w2(*q)) for q in list(g.exterior.coords)[:-1]])
    BED_=[quad_(x0,x1,z0,z1)];ISL=[EL(*q) for q in Is];flat('gravel',BED_[0],.035);[flat('meadow' if 0 else 'lawn',wp(g),.075) for g in ISL];U_=unary_union(ISL)
    P=[];N=[];F=[];T_=[]
    def comb(line,w=.032,h=.020):   # one raked ridge
        q=np.array([w2(*p) for p in line]);d=np.gradient(q,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;s=np.c_[-d[:,1],d[:,0]];k=len(P)
        for i in range(len(q)):
            for o,y,n in((-1,.034,-.75),(0,.034+h,0),(1,.034,.75)):P.append([q[i,0]+s[i,0]*w*o,y,q[i,1]+s[i,1]*w*o]);N.append([s[i,0]*n,.8,s[i,1]*n]);T_.append(.62 if o==0 else .30)
        for i in range(len(q)-1):
            for o in(0,1):a,b,c,e=k+3*i+o,k+3*i+o+1,k+3*i+3+o,k+3*i+4+o;F.extend([[a,b,c],[b,e,c]])
    from shapely.geometry import LineString,box as sbox
    RINGS=[(q,j) for q in Is for j in range(1,5)];RU=unary_union([EL(*q,.115*4+.09) for q in Is]);BX=sbox(x0+.04,z0+.04,x1-.04,z1-.04)
    def draw(g,st):
        for l in(getattr(g,'geoms',None) or [g]):
            if l.is_empty or l.length<.15:continue
            n=max(2,int(l.length/st)+1);comb([l.interpolate(t,normalized=True).coords[0] for t in np.linspace(0,1,n)])
    for i,(q,j) in enumerate(RINGS):
        r_=LineString(list(EL(*q,.115*j).exterior.coords)).intersection(BX).difference(unary_union([EL(*p,.115*4+.05) for p in Is if p is not q and Is.index(p)<Is.index(q)] or [Point(99,99).buffer(.01)]));draw(r_,.17)
    for z in np.arange(z0+.10,z1-.05,.115):draw(LineString([(x0+.05,z),(x1-.05,z)]).difference(RU),1.2)
    P_,N_,F_=np.array(P),np.array(N),np.array(F);N_/=np.linalg.norm(N_,axis=1,keepdims=True);e_=np.cross(P_[F_[:,1]]-P_[F_[:,0]],P_[F_[:,2]]-P_[F_[:,0]]);F_=np.where((e_[:,1]<0)[:,None],F_[:,::-1],F_);tris('curbc',P_,N_,F_,np.array(T_));print('raked',len(F_))
    for x,z,r,sq in RK:g_=w2(x,z);rock(g_[0],g_[1],r,.02,sq,m='granr')
    # stepping stones from the front path round to the veranda
    for x,z in((1.7,8.9),(.7,8.75),(-.35,8.95),(-1.4,8.7),(-2.5,8.85),(-3.6,8.6),(-4.7,8.75),(-5.75,8.3)):g_=w2(x,z);flat('walk',Point(g_[0],g_[1]).buffer(.30*rnd.uniform(.85,1.12),6),.05)
    def bamboo(x,z,h):
        g_=w2(x,z);a=rnd.uniform(0,6.3);q=[(g_[0]+.10*h*t*t*cos(a)*.6,h*t,g_[1]+.10*h*t*t*sin(a)*.6,.028*(1-.6*t)) for t in np.linspace(0,1,5)];cyl('verde',q,6,local=False,h='')
        for t in(.55,.72,.88,1.0):leaves('leafB' if t<.8 else 'leafG',(g_[0]+.06*h*t*t*cos(a),h*t,g_[1]+.06*h*t*t*sin(a)),(.46,.34,.46),38,.085,h='')
    for i in range(26):bamboo(-13.2+i*.30+rnd.uniform(-.08,.08),-2.9+rnd.uniform(-.55,.35),rnd.uniform(3.2,4.7))
    [SOL.append(['c',*[float(v) for v in w2(-13.0+i*.8,-2.95)],.3]) for i in range(10)]
    def trained(x,z,k=1.):   # a pine kept low, its needles clipped into pads
        g_=w2(x,z);pt=lambda a,y,b:(g_[0]+a*k,y*k,g_[1]+b*k);cyl('bark',[(*pt(0,-.05,0),.12*k),(*pt(.18,.55,.05),.10*k),(*pt(-.10,1.15,.12),.085*k),(*pt(.12,1.75,0),.06*k),(*pt(.05,2.25,-.05),.03*k)],8,local=False,h='')
        for a,y,b,r in((.95,1.00,.15,.62),(-.95,1.35,.25,.66),(.55,1.72,-.60,.50),(-.45,1.90,-.35,.46),(.08,2.38,-.05,.52),(.15,1.35,.85,.48)):cyl('bark',[(*pt(a*.08,y*.88,b*.08),.045*k),(*pt(a*.75,y-.04,b*.75),.018*k)],6,local=False,h='');leaves('leafN',pt(a,y+.06,b),(r*k,.17*k,r*k*.85),120,.085*k,h='')
        SOL.append(['c',float(g_[0]),float(g_[1]),.35])
    trained(-10.9,8.35,1.15);trained(9.9,3.2,1.0)
    g_=w2(-7.6,-4.6);tree(g_[0],g_[1],4.6,'leafC',.75)
    for x,z,r in((-6.0,9.0,.34),(-7.0,9.15,.42),(5.0,8.6,.36),(-8.4,8.85,.36),(-5.6,-2.3,.38),(-6.1,-7.4,.42),(9.6,6.2,.40),(9.8,.4,.42)):g_=w2(x,z);leaves('leafB',(g_[0],r*.62,g_[1]),(r*1.10,r*.85,r*1.10),130,.095,h='');SOL.append(['c',float(g_[0]),float(g_[1]),r])
    CT=unary_union(BED_).buffer(1.0);tst=lambda f:lambda x,z:f(x,z) and not CT.contains(Point(x,z))
    for a,z in place(2,2.0,28.5,33.5,test=tst(lambda x,z:True)):tree(a,z,7.0,'leafA',1.15)
    for a,z in place(1,2.0,29.0,32.5,test=tst(lambda x,z:True)):tree(a,z,5.6,'leafC',.9)
def vienyard():
    # squares: low clipped hedges round beds of roses in front, a gravel court with four hedged beds behind, round trees in rows
    SQ=[(-6.9,-3.2,6.9,9.0),(3.2,6.9,6.9,9.0),(-6.4,-2.1,-12.6,-10.4),(2.1,6.4,-12.6,-10.4),(-6.4,-2.1,-16.4,-14.2),(2.1,6.4,-16.4,-14.2)]
    cur[:]=['',np.eye(3),np.zeros(3)];CTR=quad_(-7.4,7.4,-17.0,-9.6);flat('gravel',CTR.difference(unary_union([quad_(*q) for q in SQ[2:]])),.035);BED_=[quad_(*q) for q in SQ];[flat('bed',b,.045) for b in BED_]
    def hedge(x0,x1,z0,z1,h=.38):
        for a,b,c,d in((x0,x1,z0,z0+.30),(x0,x1,z1-.30,z1),(x0,x0+.30,z0+.3,z1-.3),(x1-.30,x1,z0+.3,z1-.3)):
            g_=w2((a+b)/2,(c+d)/2);al=(b-a)>(d-c);l=max(b-a,d-c);n=max(2,round(l/.40))
            at(LOT);B('verde',b-a-.10,h-.10,d-c-.10,((a+b)/2,-Q['gy']+(h-.06)/2,(c+d)/2));cur[:]=['',np.eye(3),np.zeros(3)]
            for i in range(n):
                u=(i+.5)/n;p=w2(a+(b-a)*u if al else (a+b)/2,(c+d)/2 if al else c+(d-c)*u);leaves('leafB',(p[0],h*.58,p[1]),(.23,h*.52,.23),22,.105,h='');i%2==0 and SOL.append(['c',float(p[0]),float(p[1]),.22])
    for k,q in enumerate(SQ):
        hedge(*q);nx=6 if k<2 else 7
        for i in range(nx):
            for j in range(2):x=q[0]+.62+(q[1]-q[0]-1.24)*i/(nx-1)+rnd.uniform(-.07,.07);z=q[2]+.74+(q[3]-q[2]-1.48)*j+rnd.uniform(-.07,.07);p=w2(x,z);h=rnd.uniform(.50,.66);leaves('leafB',(p[0],h*.55,p[1]),(.25,h*.45,.25),16,.10,h='');leaves('leafP',(p[0],h*.86,p[1]),(.24,.15,.24),15,.085,h='')
    def ball(x,z,h=2.3,r=.62):   # a clipped round head on a straight trunk
        p=w2(x,z);cyl('bark',[(p[0],-.05,p[1],.055),(p[0],h-r*.6,p[1],.040)],7,local=False,h='');leaves('leafB',(p[0],h,p[1]),(r,r,r),150,.17,h='');leaves('leafG',(p[0],h,p[1]),(r*.8,r*.8,r*.8),50,.17,h='');SOL.append(['c',float(p[0]),float(p[1]),.16])
    for x in(-7.9,7.9):
        for z in(-10.4,-12.6,-14.8,-17.0):ball(x,z)
    for x in(-8.6,):[ball(x,z,2.2,.55) for z in(7.95,)]
    CT=unary_union([CTR,*BED_]).buffer(1.6);tst=lambda f:lambda x,z:f(x,z) and not CT.contains(Point(x,z))
    for a,z in place(2,1.9,9.0,12.5,test=tst(lambda x,z:SIDE*(z-Z0_)<-8.5 or SIDE*(z-Z0_)>13)):tree(a,z,5.6,'leafA',1.05)
    for a,z in place(1,2.0,30.0,33.5,test=tst(lambda x,z:True)):tree(a,z,6.6,'leafA',1.1)
GROUND=dict(desert=desert,meadow=meadow,lawn=churchyard,mountain=mountain,school=schoolyard,mill=millyard,barca=patioyard,deco=decoyard,greek=greekyard,glas=glasyard,pomo=pomoyard,shot=shotyard,prair=prairyard,kyoto=kyotoyard,vien=vienyard,brown=brownyard,riad=riadyard,cargo=cargoyard,tudor=tudoryard,treeh=treeyard,seven=sevenyard,castle=castleyard,paris=parisyard,lhouse=lightyard,chalet=alpyard,spanish=missionyard,finca=coffeeyard,palaf=tideyard,swah=swahyard,bauh=bauhyard);GROUND[Q.get('yard',Q['ground'])]()
# lights, letter box, cars, and what a walker meets
LAMPS=[];LAMPH={LOT:Q['lamps']};x_,z_=SIDE*(IN-.55),PTHL.coords[-1][1]-SIDE*1.35;B('white',.09,1.05,.09,(x_,.52,z_));B(Q['letter'],.48,.24,.22,(x_,1.16,z_));SOL.append(['c',x_,z_,.2])
for t in np.linspace(.30,.88,3) if PTHL.length>5 else (.35,.85):   # small lamps along the path
    p=PTHL.interpolate(t,normalized=True)
    if HILL and pv.difference(PTHL.buffer(.9)).buffer(.9).contains(p):continue
    y=HY(p.x+0,p.y+SIDE*1.02);cyl('black',[(p.x,y-.1,p.y+SIDE*1.02,.025),(p.x,y+.42,p.y+SIDE*1.02,.025)],6,local=False,h='');B('lampg',.10,.09,.10,(p.x,y+.46,p.y+SIDE*1.02));B('black',.17,.03,.17,(p.x,y+.52,p.y+SIDE*1.02))
WK={LOT:{k:Q[k] for k in('body','flat','step','low','path')}};BACKS={LOT:Q['back']};FLR=[];ways()
PARKED=[(c[0],LOT,c[1],c[2],c[3],c[5]) for c in Q['park']]
