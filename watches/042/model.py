# Heuer Autavia, screw-back case. Ring radius 72 units = 19.2 mm, so 1 mm = 3.76 units. Thickness about 13 mm = 49 units (estimate).
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'041'))
from more import *
M,ML,MD,DARK,EDGE,LINING='#c9cccd','#e6e8e8','#9a9fa2','#4a2d20','#3a2218','#b99a78'
F=Front('042/front.svg');R=72
parts=[
 body(circle(R),[(-14,0),(-7,1.6),(-5.5,4),(-5.5,7)],MD,bottom=M),    # screwed caseback
 body(circle(R),[(-3.5,7),(-2.5,8.5),(-2.5,25)],M),                   # case side
 body(circle(R),[(-1.5,25),(-.2,26.4),(0,27),(0,33.6),(-2.7,35)],M,cap='#1c1a1e',knurl=120,layer=1), # turning ring with fine teeth
 body(circle(69.3),[(0,35),(-13.8,37.6)],'#1c1a1e',cap='#1c1a1e',s=1.2,layer=1),  # black insert, slightly sloped
 body(circle(55.5),[(0,37.6),(-.4,41),(-3,45),(-9,47.6),(-22,49)],'#cfe3ee',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5), # domed glass
 art(F,(25,38),35.6),
 art(F,(39,81),32,circle(55.5),37.4,'#8d8c86',order=9),
 rod(90,68,76,7,15,MD,MD),rod(90,75,87.6,12,15,M,ML,ridges=26,cap_ring=.72),
]
for v in(-1,1):
    a=90+v*21.4;xy=(63.5,v*35.3)
    parts+=[rod(a,-1,8,4,15.5,MD,MD,at_xy=xy),rod(a,6,18.6,5.8,15.5,M,ML,at_xy=xy,cap_ring=.8)]
out=lerp([(38,60),(86,43),(88,41)])
top=[(38,25)]+smooth([(48,25),(58,23),(70,17.5),(80,11.5),(87,7)])+[(88,5.5)];low=[(88,-5)]+smooth([(86.5,-6),(78,-3.5),(66,1.5),(54,6.5)])+[(38,8.5)]
parts+=lugs(top+low,34,out,M,ML,MD,crease=(0,len(top)-1,len(top)))
ztop=lerp(top)
for h in(-1,1):
    for v in(-1,1):
        parts.append(line3([(h*x,v*d,ztop(d)) for x,d in((37.6,88),(41,76),(46,62),(50,48))],1.2,INK,(h*46,v*63,9),None,.4,0,(0,v*.3,1)))
        parts.append(disc3((h*out(80),v*80,3.2),2,'x' if h>0 else '-x','#3a3d40',1,(h*46,v*63,9),.5))
curve=smooth([(71.2,-1),(71.6,2.2),(73.2,5),(77,6.7),(82,5.9),(90,2),(101,-5),(112,-13.6),(124,-24.4),(138,-39)])
parts=Band(curve,lerp([(70,32),(144,30)]),9.5,DARK,EDGE,LINING,F,(0,5)).parts()+parts
if __name__=='__main__':sheet(42,parts)
