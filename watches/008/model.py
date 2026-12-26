# Rolex Datejust 36, ref. 126234. Case 145 units = 36 mm, so 1 mm = 4 units. 12 mm = 48 units thick with the magnifier.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'001'))
from parts import *
F=Front('008/front.svg')
def L(y):y=abs(y);return (72.6**2-y*y)**.5 if y<20.6 else 69.62-(y-20.6)*18.62/62.9
top=lin([(0,27),(32,27),(52,25.5),(68,21.5),(83.5,15)]);bot=lin([(0,8),(28,8),(48,6),(68,2),(83.5,-1)])
z=lambda x,y:30+min(1,max(0,(72.4-hypot(x,y))/12.2))*8
n=len(F.kids)
parts=[body(circle(65),[(-15,0),(-3,1),(-2,5.5),(0,7),(0,10)],SL,bottom=SL,bias=-22),
 body(circle(72.4),[(0,8),(0,27.5)],SL,bias=-20),
 flank(1,83.5,41.7,L,top,bot,SL,ST,SD,None,[5],F),flank(-1,83.5,41.7,L,top,bot,SL,ST,SD,None,[6],F),
 body(circle(72.4),[(-1.5,27),(-.6,28.3),(0,30),(-12.2,38)],SL,cap=SW,knurl=60,layer=1),
 drape(F,(7,9),z,(0,0,34),layer=1,bias=8),
 flat(F,(10,n-1),38.1),
 body(circle(60.3),[(0,38),(-.4,42),(-1.6,43.5)],GL,s=1.2,layer=1,views=SIDES,bias=5),dome(60.3,[(0,38),(-.4,42),(-1.6,43.5)]),
 solid([([(x,y) for x,y in smooth([(28,-12),(50,-12),(50,13),(28,13)],1)],43.2),([(30,-10),(48,-10),(48,11),(30,11)],48)],GL,GL,1.1,layer=1,views=SIDES,bias=9),
 turned_part(90,[(70,7),(73,7),(73,12),(82.5,12),(83.5,11)],17.5,SL,SL,ridges=24,rr=(73,82.5,12),bias=-3,ring=.75)]
curve=smooth([(54,24.2),(64,22),(74,18.5),(83,14),(94,8.5),(104,1.5),(114,-8),(126,-21)])
parts+=Bracelet(curve,lin([(60,41.7),(74,41),(144,36.8)]),11,ST,SL,None,F,[0,1],joints=(85.5,97,108.5,120)).parts()
if __name__=='__main__':
    back(8,'0-4',plate(41,58,74,13)+P('M82 203V214M94 203V214M106 203V214M118 203V214M82 66V77M94 66V77M106 66V77M118 66V77','none',.8,LIN)+C(71.5,ST,1.4)+C(65,SD,1)+teeth(61,64.6,130,s=1)+C(60.8,SW,1)+C(46,ST,.9))
    sheet(8,parts)
