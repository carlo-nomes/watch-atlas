# Seiko Quartz Astron 35SQ. 144 units = 36 mm, so 1 mm = 4 units. Thickness about 11 mm = 44 units, with the battery cover.
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,os.path.dirname(H_)]
from kit import *
from extra import *
G,GL,GD,DARK,EDGE_='#d9a441','#f1cf74','#b27f2b','#3b2019','#2a1611'
F=Front('014/front.svg');w=edge(F,[11])
top=curve_((0,33),(30,33),(46,30.5),(62,24),(72,18),(77,14));mid=line((0,25),(40,22.5),(77,11.5));low=line((0,8),(50,8),(77,7))
def case(bias=0):return hull(w,77,[(-6,76,low),(0,77,lambda y:low(y)+4),(0,77,mid),(-2.5,76.5,top)],[GD,G,GL],G,bottom=G,notch=(35.5,65),n=48,bias=bias)
C=case()
def near(V): # the lugs on the near side again, over the edge of the strap
    o=''
    for v in(-1,1):
        P=[V.pr(x,v*y,z) for y in(64,66,70,74,77.2) for x in(35.5,w(y)) for z in(low(y),low(y)+4,mid(y),top(y))]
        from shapely.geometry import MultiPoint
        k=f'n14{V.name}{v+1}';o+=f'<clipPath id="{k}">{path(pd(list(MultiPoint(P).convex_hull.buffer(.85).exterior.coords)[:-1]),"#000",0)}</clipPath><g clip-path="url(#{k})">{C.svg(V)}</g>'
    return o
parts=[
 slab(circle(32,60,16,31),0,6,GL,cap=GL,bottom=GL,shrink=.86,at=(0,0,-20)),                             # raised battery cover, off centre
 body(circle(45),[(-1,5.5),(0,8.5)],G,bottom=G,at=(0,0,-10)),
 C,free(near,(0,0,0),TURN,60),
 drape(F,[12],lambda x,y:top(y)+.2,(0,0,20),bias=8,k=1),
 body(circle(64),[(0,24),(0,34),(-.8,37.5),(-3,39)],GL,cap=GL,layer=1),
 body(circle(57),[(0,39),(-.8,41.5),(-4,43.6)],'#dfe9ef',s=1.2,layer=1,views=EDGE,bias=5),
 art(F,[14],39),art(F,(15,len(F.kids)-1),37.5,1),drape(F,[1,5],lambda x,y:10,(0,0,-30)),
 rod(90,66,77.8,8.6,20,G,GL,ridges=20,cap_ring=.8),
]
cu=smooth([(73,9),(73.4,12.5),(75,15.2),(79,16),(88,12.5),(100,5),(112,-4.5),(124,-15.5),(140,-33)])
B=lambda v,p:Band(cu,line((73,34.5),(141,31)),9,DARK,EDGE_,'#8a6a55',F,p).parts(v)
for v in(EDGE,TURN):
    b=[B(v,[6,7,8])[0],B(v,[2,3,4])[1]]
    for p in b:p.bias=40 if v==TURN else 0
    parts[:0]=b
if __name__=='__main__':sheet(14,parts)
