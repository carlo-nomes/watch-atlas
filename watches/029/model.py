# Lange 1 Moon Phase. Case radius 72 units = 19.25 mm, so 1 mm = 3.74 units. Thickness 10.2 mm = 38 units.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit import *
M,ML,MD,DARK,EDGE,LINING='#c9cdd0','#e3e6e8','#9ba1a6','#23272f','#191c22','#d9d2c6'
F=Front('029/front.svg')           # python3 kit.py list 29 shows the element numbers
R=72
parts=[
 body(circle(R),[(-3.5,0),(-3,4)],M,bottom=M),                         # caseback, slightly smaller
 body(circle(R),[(0,4),(0,24.5)],M),                                 # brushed case side
 body(circle(R),[(-.8,24.5),(-.8,28),(-1.3,31),(-3,33.4),(-6.5,34.5)],ML,cap=ML,lines=(26,),layer=1), # ring, rounded; above the lugs, so layer 1
 body(circle(62),[(0,34.5),(-1,36.4),(-5,37.6)],'#cfe3ee',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5), # glass, only seen from the side
 flat(F,(5,6),34.5),                                                 # inner edge and dial with hands, lying at this height
 rod(90,70,81.7,10.4,14.4,M,ML,ridges=26,cap_ring=.7),               # crown at 3
 block(300,70,76.3,19.4,6.5,22.3,M,ML),                              # date button at 10
 rod(238,71,72.4,2.4,12,MD,MD,cap_ring=.4),                          # sunken moon corrector near 8
]
# lug: distance from the centre, height. Top edge first, then back along the underside
top=[(47,20),(59,20)]+smooth([(60,20),(66,18),(73,12.6),(79,5),(86,-4.3)]);low=smooth([(83.9,-12.2),(78,-10.4),(71,-4.3),(65.5,-.7),(59,0)])+[(47,0)]
parts+=lugs(top+low,37.8,lambda d:51 if d<53 else 51-4.2*(d-53)/33,ML,M,MD,crease=(0,len(top)-1,len(top)))
# strap: the end is closed round the pin (distance 78.5, height -4), then it bends away gently
curve=smooth([(73.2,-4),(73.7,-1.3),(75.3,.6),(78.5,1.4),(82,1),(89.3,-2.2),(100.8,-9),(112.3,-17.3),(124,-27),(140,-42)])
parts+=Band(curve,36.7,8,DARK,EDGE,LINING,F,[0]).parts()
if __name__=='__main__':sheet(29,parts)
