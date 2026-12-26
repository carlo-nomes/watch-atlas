# Rolex Submariner, early type without guards (ref. 6204 or 6205). Case 146 units = 37.5 mm, so 1 mm = 3.9 units. About 12.5 mm = 49 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'001'))
from parts import *
from math import sqrt
F=Front('001/front.svg');out=lambda y:sqrt(73.2**2-y*y) if abs(y)<22.02 else 69.81-(abs(y)-22.02)*20.81/65.98

top=lin([(0,27),(35,27),(55,25.2),(72,21),(88,15)]);bot=lin([(0,8),(30,8),(50,6),(70,2.4),(88,-.5)])
parts=[body(circle(67),[(-15,0),(-9,1),(-8,5),(-1,7.5),(0,10)],SL,bottom=SL,bias=-22),
 body(circle(73),[(0,8),(0,28)],SL,bias=-20),
 flank(1,88,38.5,out,top,bot,ST,SL,SD,(80,8,2),(6,7),F),flank(-1,88,38.5,out,top,bot,ST,SL,SD,(80,8,2),(8,9),F),
 body(circle(72),[(-1.5,27.5),(0,29),(0,35.5),(-2,37.5)],SD,cap=SD,knurl=96,layer=1),
 flat(F,(10,50),37.6),
 body(circle(56),[(0,37.5),(-.5,43),(-3,46.2),(-12,48.4),(-26,49)],GL,s=1.2,layer=1,views=SIDES,bias=5),dome(55.5,[(0,37.5),(-.5,43),(-3,46.2),(-10,48)]),
 turned_part(90,[(70,6),(74,6),(74,10.8),(83,10.8),(84,10)],17.5,SL,SL,ridges=22,rr=(74,83,10.8),bias=-3,ring=.72)]
curve=smooth([(57,23.5),(66,21.5),(76,18.6),(85,14.5),(94,9.5),(104,2.5),(114,-7),(126,-20)])
parts+=Bracelet(curve,lin([(60,38),(85,37.5),(144,32.7)]),11,ST,SL,None,F,[0,1],joints=(85,102,119)).parts()
if __name__=='__main__':
    back(1,'0-5',plate(38.5,60,85,16)+P('M82 206V225M118 206V225M82 55V74M118 55V74','none',.8,LIN)+C(71.5,ST,1.4)+C(66,SL,.9)+C(60.2,SD,1)+teeth(57,60,120,s=1)+C(56.8,SW,1))  # smooth polished back inside the flutes, as on a ref. 6205 photo: no separate flat centre
    sheet(1,parts)
