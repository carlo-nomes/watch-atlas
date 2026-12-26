# Navitimer 806. 149 units = 40 mm, so 1 mm = 3.73 units. Thickness 12 mm = 45 units.
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,os.path.dirname(H_)]
from kit import *
from extra import *
M,ML,MD,DARK,EDGE_='#c3c7ca','#e6e8e9','#94999e','#1d1e22','#131417'
F=Front('016/front.svg');R=74.5
def beads(V): # row of beads round the ring
    o='';N=93
    for i in range(N):
        a=2*pi*i/N;x,y=sin(a),-cos(a);e=x*V.v[0]+y*V.v[1]
        if V.v[2]>.1 or e>.02:p=V.pr(74.2*x,74.2*y,26.5);o+=f'<circle cx="{f1(p[0])}" cy="{f1(p[1])}" r="1.9"/>'
    return f'<g fill="{ML}" stroke="{INK}" stroke-width=".7">{o}</g>'
b=free(beads,(0,0,26.5),None,1);b.layer=1
parts=[
 body(circle(70),[(-15,0),(-13,1.2),(-1.5,6.5),(-1,8.5)],M,bottom=M),                                   # snap-on back, sloped, with a flat middle
 body(circle(72),[(0,8.5),(0,23)],M),
 body(circle(73),[(0,23),(0,30),(-1.5,33),(-9.2,36)],M,cap=MD,layer=1),b,                               # turning ring
 body(circle(63.8),[(0,35.5),(-1.5,39.5),(-7,42.8),(-18,44.6),(-34,45)],'#dfe9ef',s=1.2,layer=1,views=EDGE,bias=5),
 art(F,[43],33.6),art(F,(44,82),34,1),
 rod(90,70,78,5,16,MD,MD),rod(90,77,87.5,11.5,16,M,ML,ridges=20,cap_ring=.7),
 *[q for a in(64,116) for q in(rod(a,69,80,4.2,16,MD,MD),rod(a,79.5,88.5,7,16,M,ML,cap_ring=.8))],
]
w=lambda d:max(71.7*71.7-d*d,0)**.5 if abs(d)<36 else max(max(71.7*71.7-d*d,0)**.5,line((36,62),(38,64.5),(64,59.5),(88,51.5))(d))
parts+=plank(curve_((0,23),(48,23),(62,21),(70,17),(78,10.5),(88,1)),curve_((0,8.5),(46,8.5),(58,7),(66,4),(76,-1.5),(88,-6)),88,43,w,(ML,M,MD),15)
parts.append(drape(F,[0,16],lambda x,y:-2,(0,0,-30)))
cu=smooth([(78.8,-3),(79.2,0),(80.8,2.4),(84,3.2),(89,2),(100,-4),(112,-13),(124,-24),(140,-41)])
B=lambda p:Band(cu,line((79,42),(100,42),(141,38)),9,DARK,EDGE_,'#6b5a48',F,p).parts()
parts+=[B([17,18,19,22,23]+list(range(26,32)))[0],B([1,2,3,6,7]+list(range(10,16)))[1]]
if __name__=='__main__':sheet(16,parts)
