# Rolex GMT-Master 1675. Case 143 units = 40 mm, so 1 mm = 3.6 units. 12.5 mm = 45 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'001'))
from parts import *
F=Front('010/front.svg')
def L(y):y=abs(y);return (71.4**2-y*y)**.5 if y<23.83 else 67.31-(y-23.83)*21.31/60.17
top=lin([(0,24.5),(34,24.5),(54,23),(70,19),(84,13.5)]);bot=lin([(0,8),(28,8),(48,6),(68,2),(84,-.5)])
n=len(F.kids)
gd=lambda v:[(60,v*28),(67,v*24),(76,v*19.5),(81.6,v*18.6),(79.4,v*10.2),(60,v*10.2)]
parts=[body(circle(65),[(-15,0),(-9,1),(-8,5),(-1,7),(0,10)],SL,bottom=SL,bias=-22),
 body(circle(71.4),[(0,8),(0,25)],SL,bias=-20),
 flank(1,84,35.8,L,top,bot,ST,SL,SD,(76,8,2),(5,6),F),flank(-1,84,35.8,L,top,bot,ST,SL,SD,(76,8,2),(7,8),F),
 body(circle(70),[(-1.5,24.5),(0,25.8),(0,31),(-2.5,33)],SL,cap=SL,knurl=70,layer=1),
 flat(F,(10,n-1),33.1),
 body(circle(52),[(0,33),(-.5,37.5),(-3,40),(-12,41.4),(-24,42)],GL,s=1.2,layer=1,views=SIDES,bias=5),dome(52,[(0,33),(-.5,37.5),(-3,40),(-12,41.4)]),
 solid([([(27,-11),(48,-11),(48,11),(27,11)],40.5),([(29,-9.5),(46,-9.5),(46,9.5),(29,9.5)],44.8)],GL,GL,1.1,layer=1,views=SIDES,bias=9),
 turned_part(90,[(66,6),(71.5,6),(71.5,9.6),(82,9.6),(83,8.6)],16,SL,SL,ridges=20,rr=(71.5,82,9.6),bias=6,ring=.72)]
for v in(-1,1):parts.append(solid([(gd(v),10.5),(gd(v),22)],SL,ST,1.5,bias=-1.5))
curve=smooth([(57,21.8),(64,20),(74,17),(83,12.8),(94,7.5),(104,1),(114,-8),(126,-21)])
parts+=Bracelet(curve,lin([(60,36),(84,34.5),(144,30.7)]),11,ST,SL,None,F,[0,1],joints=(84,101,118)).parts()
if __name__=='__main__':
    back(10,'0-4 9',plate(35.8,58,84,15)+P('M84 206V223M116 206V223M84 57V74M116 57V74','none',.8,LIN)+oyster_back(55.5,39,120,70,65))
    sheet(10,parts)
