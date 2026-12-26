# Richard Mille RM 001. Case width 138 units = 38 mm, so 1 mm = 3.63 units. Thickness 11.85 mm = 43 units. The case is curved from 12 to 6.
from more import *
F=Front('041/front.svg');M,ML,MD,RUB='#c9cbcc','#e3e5e5','#96999c','#17181b'
O=F.outline(7,240);H=F.outline(9,160)
zf=lambda x,y,z:z-(y/80)**2*(9+11*max(0,min(1,z/42)))              # front and back both bend towards the wrist
IN=inset(O,-5);side=lerp([(20,62.6),(30,61.4),(40,59.4),(50,56.6)])
parts=[
 solid([(inset(O,-1.6),0),(O,1.6),(O,6)],M,cap=MD,bottom=M,zf=zf),      # back plate
 solid([(IN,6),(IN,31)],MD,cap=MD,zf=zf),                             # middle, set back
 solid([(O,31),(O,39.6),(inset(O,-1.6),41.4)],M,cap=M,zf=zf,layer=1),   # front plate
 solid([(H,41.4),(inset(H,-2),43)],'#cfe3ee',cap='#cfe3ee',s=1.2,layer=1,zf=zf,views=('left','right'),bias=5),
 on(F,(11,26),lambda x,y:zf(x,y,41.4),(0,0,1),1,(0,0,0),0,2,('turned30','turned50')),
 art(F,(10,104),39,H,lambda x,y:zf(x,y,41.4),'#101318',order=5),
 rod(90,58,70,7,18,MD,MD),rod(90,69.5,80,15.5,18,RUB,RUB),rod(90,79.6,83.4,12,18,M,ML,cap_ring=.68),
]
def opening(V):  # the curved front leans towards 12 and 6, so the window is seen from there too
    v=-1 if V.name=='top' else 1;P=[(x,y) for x,y in H if y*v>=-1];P.sort(key=lambda p:p[0]);a=[p for p in P if p[1]*v<50];b=[p for p in P if p[1]*v>=50]
    L=sorted([p for p in P if p[0]<0 and p[1]*v<55],key=lambda p:p[1]*v);R=sorted([p for p in P if p[0]>0 and p[1]*v<55],key=lambda p:-p[1]*v);T=sorted([p for p in P if p[1]*v>=55],key=lambda p:p[0])
    return path(pd([V.pr(x,y,zf(x,y,41.4)) for x,y in L+T+R]),'#101318',1.4)
o=free(opening,(0,0,40),('top','bottom'),9);o.layer=1;parts.append(o)
for h in(-1,1):
    for v in(-1,1):
        y0,y1=v*34,v*42;q=lambda y,z:zf(0,y,z)
        parts.append(prism([(y0,q(y0,6.6)),(y1,q(y1,6.6)),(y1,q(y1,30.6)),(y0,q(y0,30.6))],h*52,h*(side(38)+3.4),M,ML,M,s=1.3))
curve=smooth([(72,17),(79,16),(87,11.6),(97,4),(109,-7.5),(124,-24),(138,-40)])
B=Band(curve,lerp([(74,36),(144,34)]),12,'#1f2023','#17181b','#3b3d42',F,(0,3))
parts=B.parts()+parts
if __name__=='__main__':sheet(41,parts)
