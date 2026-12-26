# Monaco Calibre 11. 157 units = 39 mm, so 1 mm = 4.03 units. Thickness about 13 mm = 52 units, worked out from a side photo.
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,os.path.dirname(H_)]
from kit import *
from extra import *
M,ML,MD,DARK,EDGE_='#cfd2d4','#e9ebec','#9da2a7','#25262a','#1b1c1f'
F=Front('013/front.svg');w=edge(F,[42]);c=lambda z:(lambda y:z)
glass=F.outline(44,120)
ticks=free(lambda V:path(''.join(pd([V.pr(r*sin(2*pi*i/300),-r*cos(2*pi*i/300),35.5) for r in(56.5,59.5)],False) for i in range(300)),s=.4,c='#eef0f0'),(0,0,35.5),TURN,130);ticks.layer=2
parts=[
 hull(w,76.5,[(-13,64,c(0)),(-2.5,75,c(5)),(-2.5,75,c(7))],[ML,MD],bottom=M),                         # caseback with sloped edge
 hull(w,76.5,[(0,76.5,c(7)),(0,76.5,c(32)),(-4,73,c(37.5))],[M,ML],M),                                # brushed side, polished edge
 body(glass,[(0,37.5),(0,47.5),(-3.5,51.5)],'#dfe9ef',s=1.3,layer=1,views=EDGE,bias=5),              # high glass
 art(F,[44],37.5),art(F,[45],35.5,1),ticks,art(F,(47,105),35.5,2),
 rim([p for p in F.outline(44,120)],38,48.5,every=[(63,-64.5),(63,64.5)]),
 rod(270,70,79,8,20,MD,MD),rod(270,78,88,14.5,20,M,ML,ridges=20,cap_ring=.72),
]
O=lambda y0,h,z0,z1,q:[(y0-h+q,z0),(y0+h-q,z0),(y0+h,z0+q),(y0+h,z1-q),(y0+h-q,z1),(y0-h+q,z1),(y0-h,z1-q),(y0-h,z0+q)]
for v in(-1,1): # eight-sided buttons at 2 and 4
    x=lambda y,v=v:78+9.5*min(1,max(0,(62-abs(y))/21))
    parts+=[prism(O(v*45,17.5,9.5,30.5,5),66,lambda y:min(x(y),81.5)-1.5,MD,MD,s=1.4,at=(80,v*45,20)),prism(O(v*46,14.5,12,28,4),66,x,M,ML,s=1.4,at=(84,v*45,20))]
parts+=lugs([(73,33),(78,32),(90,17),(91,15),(91,8),(89,7),(73,7)],46,line((73,64),(90,60)),ML,M,MD,crease=(0,3,5))
B=Band(smooth([(80.3,9),(80.8,13.5),(82.8,17),(87,18.5),(92,17.5),(102,11),(112,2),(124,-11),(140,-31)]),line((82,44.4),(93,44.4),(98,40),(141,37)),13,DARK,EDGE_,'#4a4b50',F,(0,13))
B2=Band(B.C,B.half,13,DARK,EDGE_,'#4a4b50',F,(18,31))
parts+=[B2.parts()[0],B.parts()[1]]
if __name__=='__main__':sheet(13,parts)
