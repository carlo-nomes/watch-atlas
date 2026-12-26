# Omega Ploprof 166.077. Case width 150 units = 55 mm, so 1 mm = 2.73 units. Thickness 13.5 mm = 37 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'041'))
from more import *
F=Front('050/front.svg');M,ML,MD=col(F,29),'#cfcec8','#7f7f7c'
O=F.outline(29,260)
def low(p):p.layer=0;p.bias=1;return p
parts=[
 solid([(inset(O,-4),0),(O,5),(O,17),(inset(O,-1.6),19.4)],M,cap=M,bottom=ML),
 low(art(F,(30,32),19.4)),low(art(F,(33,35),19.4)),
 body(circle(59.8),[(-2.4,19.4),(-1.4,20.6),(0,21.6),(0,28.6),(-2.8,30)],'#8f8f8b',cap='#17181a',knurl=72,layer=1),
 body(circle(41.3),[(0,30),(-.4,34),(-2.4,36.2),(-6,37)],'#cfe3ee',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 art(F,(38,56),30),
 art(F,(57,92),26,circle(41.3),30,'#6e6d68',order=9),
 rod(0,49.4,59.2,7.4,10.5,'#c7232b','#e4585a',at_xy=(49.8,0),cap_ring=.7),
 rod(270,60,75,9.6,11,'#a9a8a3','#a9a8a3',ridges=22,at_xy=(0,2.7),views=('left','top','bottom')),
 prism([(-7.6,2),(13,2),(13,20),(-7.6,20)],-75.5,-82.4,M,ML,s=1.5,views=('left','top','bottom')),
]
curve=smooth([(50,12),(58,12),(66,10.6),(76,6.4),(88,-.6),(100,-9.4),(112,-19.8),(124,-31.4),(136,-44)])
parts=Band(curve,31.5,7.5,'#5e605f','#8b8d8b',None,F,(0,26),close=False).parts()+parts
if __name__=='__main__':sheet(50,parts)
