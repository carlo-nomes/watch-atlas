# Rolex Daytona 6263. Case 145 units = 37 mm, so 1 mm = 3.9 units. 13.5 mm = 53 units thick with the domed glass.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'001'))
from parts import *
F=Front('006/front.svg')
def L(y):y=abs(y);return (72.4**2-y*y)**.5 if y<26 else 67.56-(y-26)*21.56/56
def R(y):y=abs(y);return max(L(y),lin([(0,76.5),(11,76.5),(18,74),(24,67)])(y)) if y<24 else L(y)
top=lin([(0,28),(33,28),(52,26.5),(68,22.5),(82,17)]);bot=lin([(0,9),(28,9),(48,7),(68,3),(82,.5)])
parts=[body(circle(66),[(-15,0),(-8.5,1),(-7.5,6),(-1,8),(0,11)],SL,bottom=SL,bias=-22),
 body(circle(72.4),[(0,9),(0,28)],SL,bias=-20),
 flank(1,82,34.8,R,top,bot,ST,SL,SD,(74,9.5,2),[13],F),flank(-1,82,34.8,L,top,bot,ST,SL,SD,(74,9.5,2),[13],F),
 body(circle(70),[(0,27.5),(0,31)],SD,layer=1),
 body(circle(71),[(-1,31),(0,32),(0,36.5),(-1.8,38)],SW,cap=SW,layer=1),
 turned_part(90,[(74,7),(77.5,7),(77.5,13.2),(91.5,13.2),(93,11.8)],18.5,SL,SL,ridges=20,rr=(77.5,91.5,13.2),bias=-3,ring=.75)]
n=len(F.kids);parts+=[flat(F,(15,n-1),38.2),
 body(circle(59.6),[(0,38),(-.3,45),(-2.5,49.5),(-11,52),(-28,53)],GL,s=1.2,layer=1,views=SIDES,bias=5),dome(59.6,[(0,38),(-.3,45),(-2.5,49.5),(-11,52)])]
for a in(63,117):parts.append(turned_part(a,[(64,5),(76,5),(76,8.6),(88.3,8.6),(88.3,5.8),(92.6,5.8),(93.6,5)],18.5,SL,SL,ridges=16,rr=(76,88.3,8.6),bias=-3))
curve=smooth([(56,25.5),(62,24),(72,20.5),(82,16),(92,10.5),(102,3.5),(113,-7),(126,-21)])
parts+=Bracelet(curve,lin([(60,35),(83,34),(144,30.8)]),11,ST,SL,None,F,[0,1],joints=(83,99,116)).parts()
if __name__=='__main__':
    back(6,'0-12 14',plate(34.8,58,82,15)+oyster_back(59,55,124,71,66).replace(C(55,ST,.9),C(55,SW,.8)))
    sheet(6,parts)
