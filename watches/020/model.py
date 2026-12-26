# Seamaster Diver 300M 2531.80. 149.6 units = 41 mm, so 1 mm = 3.65 units. Thickness 11.5 mm = 42 units.
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,os.path.dirname(H_)]
from kit import *
from extra import *
M,ML,MD='#c9ccce','#e8eaeb','#979ca1'
F=Front('020/front.svg');w=edge(F,[32])
top=curve_((0,26),(38,26),(56,24),(70,18),(85,9));low=curve_((0,6),(42,6),(60,3.5),(74,-1),(85,-6))
wave=F.outline(79,180)
def guard(v):return [(63,v*42),(70,v*28),(81,v*19),(83,v*16),(83,v*12),(80,v*8),(68,v*1)]
parts=[
 body(circle(64),[(-1,0),(0,1.5),(0,6)],M,bottom=M),                                                   # screwed back
 body(circle(70),[(0,6),(0,26)],M),
 *plank(top,low,85,36.5,w,(ML,M,MD)),
 drape(F,[33,68],lambda x,y:top(y)+.2,(60,0,16),bias=3),drape(F,[35,70],lambda x,y:top(y)+.2,(-60,0,16),bias=1),
 *[slab(guard(v),7,25,M,cap=ML,bottom=M,at=(72,v*20,16)) for v in(-1,1)],
 body(wave,[(-1,25.5),(0,28),(0,35),(-2.5,37.5)],M,cap=M,layer=1),                                      # ring with a wavy edge
 body(circle(57.6),[(0,37.5),(-.6,40.4),(-3,42)],'#cfe3ee',s=1.2,layer=1,views=EDGE,bias=5),
 art(F,(80,95),37.5),art(F,(96,124),36,1),
 rod(90,70,79,5.5,16,MD,MD),rod(90,78,90.5,9.6,16,M,ML,ridges=16,cap_ring=.66),
 rod(305,67,84,6.2,16,M,ML,ridges=14,cap_ring=.66),                                                      # helium valve at 10
]
cu=[(62,16),(74,12),(86,7.5),(100,2),(112,-7.5),(124,-18.5),(140,-36)]
B=lambda p:Band(cu,line((58,37.2),(141,33.2)),11,M,M,None,F,p,close=False)
a,b=B((36,66)),B((1,31));parts+=[a.parts()[0],b.parts()[1]]+joints(a,[87.4,111.4],1.8)
if __name__=='__main__':sheet(20,parts)
