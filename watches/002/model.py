# Omega Speedmaster Professional 3570.50. Case 147 units = 42 mm, so 1 mm = 3.5 units. 14 mm = 49 units thick with the domed glass.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'001'))
from parts import *
F=Front('002/front.svg')
lug=lin([(17,67.6),(40,60),(62,53),(83.5,49.5)])
def R(y):  # right side, fuller round the crown and buttons
    y=abs(y);b=lin([(0,76),(10,75),(24,71.2),(41,58)])(y) if y<41 else 0
    return max(b,L(y))
def L(y):
    y=abs(y);return max((71.5**2-y*y)**.5 if y<71 else 0,0) if y<17 else max(lug(y),0)
top=lin([(0,25.5),(35,25.5),(55,24),(72,20.5),(83.5,16)]);bot=lin([(0,8),(28,8),(50,6.6),(70,4),(83.5,2)])
parts=[body(circle(65),[(-15,0),(-13,.6),(-2,5),(0,6),(0,9)],SL,bottom=SL,bias=-22),
 body(circle(71),[(0,8),(0,25.5)],SL,bias=-20),
 flank(1,83.5,37.5,R,top,bot,ST,SL,SD,None,(9,11),F),flank(-1,83.5,37.5,L,top,bot,ST,SL,SD,None,(13,15),F),
 body(circle(70),[(-1,25),(0,26),(0,29),(-1.5,30)],SL,layer=1),
 body(circle(71),[(-1,30),(0,31),(0,33.5),(-1.5,35)],ST,cap=ST,layer=1),
 flat(F,(19,102),35.2),
 body(circle(58.3),[(0,35),(-.3,41),(-3,45.5),(-12,48),(-28,49)],GL,s=1.2,layer=1,views=SIDES,bias=5),dome(58.3,[(0,35),(-.3,41),(-3,45.5),(-12,48)]),
 turned_part(90,[(73,11.6),(85.5,11.6),(86.5,10.8)],17,SL,SL,ridges=24,rr=(73,85.5,11.6),bias=-3,ring=.78)]
for a in(65.5,114.5):parts.append(turned_part(a,[(66,4.2),(75.5,4.2),(75.5,7.6),(85.6,7.6),(86.6,6.8)],17,SL,SL,bias=-3))
curve=smooth([(56,23),(66,21),(76,18),(83,15.5),(94,10.5),(104,3.5),(114,-6),(126,-19)])
parts+=Bracelet(curve,lin([(60,37),(79,36.5),(144,32.8)]),12,ST,SL,None,F,[0,1],joints=(80,93,107,121)).parts()
if __name__=='__main__':
    a=plate(37,60,79,15)+P('M88 205V219M112 205V219M88 61V75M112 61V75','none',.8,LIN)+C(71,ST,1.4)+C(66,SD,.9)+C(64,SL,1)
    for i in range(8):
        t=22.5+45*i;a+=f'<path d="M-4.2 -62.5H4.2V-54H-4.2Z" fill="{SD}" stroke="{INK}" stroke-width="1" transform="translate(100 140) rotate({t})"/><path d="M-4.2 -57H4.2" stroke="{INK}" stroke-width=".8" transform="translate(100 140) rotate({t})"/>\n'
    a+=C(50,SW,1.1)+arcbar(42.5,-62,62,3.4,SD)+arcbar(35.5,-40,40,3,SD)+arcbar(42.5,-112,-248,3.4,SD)+arcbar(35.5,-125,-235,3,SD)+C(28.5,SD,1)+C(26,SL,1)+P('M88 140H112','none',3.4,SD,'stroke-linecap="round"')
    back(2,'0-3 5-6 8 10 12 14 16-19',a);sheet(2,parts)
