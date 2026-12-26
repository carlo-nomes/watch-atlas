# Hamilton Ventura, large size. Case width 129.7 units = 32.3 mm, so 1 mm = 4 units. Thickness 9.27 mm = 37 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'041'))
from more import *
F=Front('047/front.svg');M,ML,MD='#d8c68c','#eee2b6','#b39f63'
O=F.outline(19,240);I=F.outline(22,240)
tz=lerp([(40,25),(62,25),(72,23.5),(82,19),(92,12.4),(106,2)]);bz=lerp([(40,4),(66,3.4),(80,1),(94,-3.4),(106,-8.5)])
zf=lambda x,y,t:bz(abs(y))+(tz(abs(y))-bz(abs(y)))*t
parts=[
 body(O,[(-8,0),(-6.5,1),(-6.5,3.4)],MD,bottom=M),
 solid([(inset(O,-1.4),3.4),(O,5),(O,26.5)],M,cap=M),                   # high, smooth case wall
 solid([(O,26.5),(inset(O,-1.3),29.6),(I,32)],M,cap=M,layer=1),         # rounded rim
 body(I,[(0,32),(-1,34.6),(-5,36.4),(-12,37)],'#cfe3ee',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,(20,21),30),
 art(F,(22,56),30,I,32,'#8a7741',order=9),
 rod(90,58,62,4,15,MD,MD),rod(90,60,70,7.5,15,M,ML,ridges=20,cap_ring=.72),
]
for i,v in((6,1),(7,-1)):
    L=F.outline(i,200);parts.append(solid([(L,0),(L,1)],'#c9b678',cap=M,bottom=MD,zf=zf,at=(0,v*82,9),step=2.5))
    k={1:(8,10,12,14),-1:(9,11,13,15)}[v]
    parts.append(on(F,k,lambda x,y:tz(abs(y))+.1,(0,v*.5,.8),1,(0,v*82,9),.3))
    ye=v*(84 if v>0 else 84)
    parts.append(disc3((-44.8,v*76,8),2.2,'-x','#4b4226',1,(0,v*82,9),.4));parts.append(disc3((38.7,v*90,3.6),2,'x','#4b4226',1,(0,v*82,9),.4))
curve=smooth([(80,8),(86,9),(94,6.2),(103,0),(113,-9),(124,-20),(138,-35)])
for edge,vw in(('#19191e',('right','top','bottom','turned30','turned50')),('#99892f',('left',))):
    B=Band(curve,lerp([(80,35.7),(144,33.9)]),8.6,'#1f1f25',edge,'#c9b795',F,(0,5));B.sh=[([(x+2.65,y) for x,y in p],*r) for p,*r in B.sh]
    for q in B.parts(vw):
        q=moved(q,-2.65)
        if 'top' in vw:t=Part([],q.at,('top','bottom'),q.extra,-60);q.views=('right','turned30','turned50');parts.insert(0,t)
        parts.insert(0,q)
if __name__=='__main__':sheet(47,parts)
