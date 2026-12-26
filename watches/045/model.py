# Seiko 6105-8110. Case width 143 units = 44 mm, so 1 mm = 3.25 units. Thickness 13 mm = 42 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'041'))
from more import *
F=Front('045/front.svg');M,ML,MD,DARK,EDGE,LINING='#b4b5b1','#d3d4d0','#8e908d','#7a3d2c','#5a2a1e','#c9a988'
O=F.outline(10,300)
def pull(p,r):
    q=hypot(*p);return p if q<=r else (p[0]*r/q,p[1]*r/q)
low=[(x*.9,y*.95) for x,y in O];up=[pull(p,65.5) for p in O]
parts=[
 body(circle(53),[(-3,0),(0,1.4),(0,4.5)],ML,bottom=ML),              # screwed back
 solid([(low,4.5),(O,10),(O,19.5),(up,28.5)],[MD,ML,M],cap=M,bottom=MD), # cushion case: brushed top slopes down to a sharp edge, polished sides
 body(circle(64),[(-1.4,28.5),(-1.4,30),(0,31),(0,37),(-2.7,38.6)],M,cap='#17181a',knurl=120,lines=(30.4,),layer=1),
 body(circle(48.2),[(0,38.6),(-.6,40.6),(-3,42)],'#cfe3ee',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 art(F,(15,29),38.4),
 art(F,(30,60),33,circle(48.2),38.4,'#5d6163',order=9),
 rod(120,58,77.6,7.6,15.5,M,ML,ridges=20,cap_ring=.7),
]
curve=smooth([(64,4.6),(64.3,8.6),(66.2,11.8),(70,13.2),(76,12.6),(84,9),(95,1.8),(108,-9),(124,-24.4),(138,-39.5)])
B=Band(curve,lerp([(60,29.9),(144,28.8)]),8.8,DARK,EDGE,LINING,F,(0,7));stitch(B,'#dcd6cc',7,3.5)
parts=B.parts()+parts
if __name__=='__main__':sheet(45,parts)
