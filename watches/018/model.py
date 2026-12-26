# Fifty Fathoms MIL-SPEC. 151 units = 41 mm, so 1 mm = 3.68 units. Thickness 13.5 mm = 50 units.
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,os.path.dirname(H_)]
from kit import *
from extra import *
M,ML,MD,DARK,EDGE_='#aaa79f','#cbc8bf','#7f7c74','#7d6a42','#6a5936'
F=Front('018/front.svg');w=edge(F,[5])
parts=[
 body(circle(65),[(-12,0),(-11,1),(-1.5,2.5),(0,6)],M,bottom=M),                                       # caseback with screw ring
 body(circle(71.5),[(-2,6),(0,8.5),(0,24)],M),
 body(circle(74.3),[(0,24),(0,33),(-3.2,36.5)],M,cap=MD,layer=1,views=TURN),
 body(circle(74.8),[(0,24),(0,33),(-3.2,36.5)],M,layer=1,views=EDGE,knurl=110),                          # toothed turning ring
 art(F,[13,14],35.5),art(F,(15,27),36.5,1),
 body(circle(55.3),[(0,36.5),(0,39),(-3.5,41)],ML,cap=ML,s=1.2,layer=1,bias=2,views=EDGE),
 body(circle(49),[(0,41),(-1,45),(-6,48),(-16,49.7),(-28,50)],'#dfe9ef',s=1.2,layer=1,views=EDGE,bias=5),
 art(F,(28,50),38.5,2),
 rod(90,70,77,6,16,MD,MD),rod(90,75.5,84,10.5,16,M,ML,ridges=22,cap_ring=.75),
]
c=lambda d:max(71.5*71.5-d*d,0)**.5
u=line((36,61.7),(49,w(49)))
v=lambda d:c(d) if abs(d)<36 else max(c(d),u(d) if abs(d)<49 else w(min(abs(d),89.5)))
parts+=plank(curve_((0,24),(48,24),(58,22.5),(67,19),(78,12),(91,2)),curve_((0,8.5),(46,8.5),(58,6.5),(66,3),(76,-2.5),(91,-7.5)),91,37,v,(ML,M,MD),16)
cu=smooth([(73,1),(73.3,3.6),(75,5.6),(79.5,6),(90,.8),(100,-6.5),(112,-15.5),(124,-26.5),(140,-43)])
parts+=Band(cu,36.5,6.5,DARK,EDGE_,'#94805a',F,[1]).parts()
if __name__=='__main__':sheet(18,parts)
