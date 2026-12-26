# Patek Philippe Calatrava 96. Case 140 units = 30.5 mm, so 1 mm = 4.6 units. 9.7 mm = 44.5 units thick with the domed glass.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'001'))
from parts import *
from math import sqrt
F=Front('009/front.svg');M,ML,MD,DK,ED,LI='#c3c1b9','#e6e5df','#9da3a9','#26262a','#1c1c20','#d8cabb'
n=len(F.kids)
parts=[body(circle(66),[(-14,0),(-6,1.5),(-1.5,5),(0,9)],ML,bottom=ML,bias=-22),
 body(circle(70),[(-3.5,8.5),(-.6,11),(0,15),(0,21),(-1.2,23)],M,bias=-20),
 body(circle(70),[(-1.2,23),(0,24.5),(0,30),(-1.5,32)],ML,cap=M,layer=1),
 flat(F,(13,n-1),32.1),
 body(circle(62.4),[(0,32),(-.8,37),(-4.5,41),(-14,43.6),(-30,44.5)],GL,s=1.2,layer=1,views=SIDES,bias=5),dome(62.4,[(0,32),(-.8,37),(-4.5,41),(-14,43.6)]),
 turned_part(90,[(67,5),(71.5,5),(71.5,12.6),(82.8,12.6),(84,11.6)],16.5,SL,SL,ridges=26,rr=(71.5,82.8,12.6),bias=4,ring=.78)]
# the lugs and the case side are one long piece; the tips are round and hold the pin
io=lin([(15,68.4),(39,63.4),(59,57.3),(75,51.9),(84,49.6),(89.3,47.5)]);o_=lambda y:sqrt(70.2**2-y*y) if abs(y)<17 else io(y)
top=lin([(0,21.5),(34,21.5),(50,19),(62,14),(72,7.8),(80,3.4),(85,2.2),(88,.2),(89.3,-1)]);bot=lin([(0,11),(40,11),(54,9.4),(65,5.4),(74,-.6),(80.5,-6),(84.5,-7.6),(88,-6),(89.3,-5)])
parts+=[flank(h,89.3,41,o_,top,bot,ML,M,MD,(84.6,-2.7,1.9),n=72) for h in(-1,1)]
curve=smooth([(77,-3.5),(77.4,-.4),(79.2,1.8),(82.5,2.6),(87,1.6),(95,-3),(105,-11),(115,-21.5),(126,-34.5)])
b=Band(curve,plin([(77,38.5),(144,33.5)]),8.5,DK,ED,LI,F,[0,1])
S=[]
for p,c,fl,st,w in b.sh:      # the light stitches are single dashes
    if st!='#cfc9b6':S.append((p,c,fl,st,w));continue
    from shapely.ops import substring
    l=LineString(p);t=0
    while t<l.length:
        q=substring(l,t,min(t+3,l.length));t+=4.8
        if q.geom_type=='LineString':S.append((list(q.coords),False,None,st,w))
b.sh=S;parts+=b.parts()
if __name__=='__main__':
    a=''
    for v in(1,-1):
        y=lambda d:f(140+v*d);a+=P(f'M61.5 {y(77)}H138.5L137.8 {y(87)}H62.2Z',DK,1.6)+P(f'M62.2 {y(87)}H137.8L133.5 {y(144)}H66.5Z',LI,1.8)
    a+=C(70,M,1.8)+C(65.5,ML,1.1)+C(56,SL,.9)+C(60.5,'none',1.6,'#f4f3ee')
    back(9,'0-5 7 9 11',a)
    sheet(9,parts)
