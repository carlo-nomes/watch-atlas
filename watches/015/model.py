# Early Swatch. 151 units = 34 mm, so 1 mm = 4.44 units. Thickness 8.75 mm = 39 units.
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,os.path.dirname(H_)]
from kit import *
from extra import *
G,GD='#615b32','#4d4827'
F=Front('015/front.svg');w=edge(F,[4])
low=curve_((0,0),(50,0),(68,-1.5),(86,-6));top=curve_((0,29),(44,29),(60,23.5),(74,13.5),(86,5.5))
notch=lambda V,v:path(pd([V.pr(x,v*y,top(y)+.1) for x,y in((-44,86),(-27,86),(-27,81),(-15,81),(-15,86),(15,86),(15,81),(27,81),(27,86),(44,86))],False),s=1.6)+''.join(path(pd([V.pr(x,v*86.1,top(86)) for x in q],False),s=2.6,c=G) for q in((-25.4,-16.6),(16.6,25.4)))
parts=[
 hull(w,86,[(-4,85.5,low),(0,86,lambda y:low(y)+3),(0,86,lambda y:top(y)-4),(-1.5,86,lambda y:top(y)-1.2),(-4,86,top)],[GD,G,G,G],G,bottom=GD,n=44),
 *[free(lambda V,v=v:notch(V,v) if V.v[2]>.1 or V.v[1]*v>.5 else '',(0,v*80,10),TURN+('top','bottom'),12) for v in(-1,1)],
 body(circle(69.5),[(0,25),(0,34),(-1.5,37.5),(-3.5,39)],'#d9dcda',cap='#c9cac8',layer=1),               # clear glass with a thick edge
 art(F,[6,7],39),art(F,(8,34),38,1),
 rod(90,68,80.5,8.6,13,'#a9a9a4','#c9c9c4',ridges=18),
]
B=Band([(80,8.5),(86,5.5),(100,-1.5),(112,-9),(124,-18.5),(140,-35)],line((80,42.5),(86,42.5),(104,38),(141,36.5)),9.5,G,'#57512c',None,close=False)
parts+=B.parts()
if __name__=='__main__':sheet(15,parts)
