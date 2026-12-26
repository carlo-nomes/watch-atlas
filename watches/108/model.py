# Jaeger-LeCoultre Reverso Tribute Duoface Q3908420. 113 units = 25.5 mm, so 1 mm = 4.43 units. Thickness 9.2 mm = 41 units.
# front.svg and back.svg come from draw.py (back.svg shows the second face, with the case turned over in its frame). Side after an angled dealer photo.
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));W_=os.path.dirname(H_);sys.path[:0]=[os.path.join(W_,'012'),W_]
from kit import *
from extra import *
M,ML,MD,DARK,EDGE_='#d6d9db','#eff1f2','#a4a9ae','#27334f','#1a2338'
F=Front('108/front.svg');N=len(F.kids)-1
R=[(-9,4),(-3.5,7),(-.8,11.6),(0,17.5),(0,25.6),(-1.5,31.5),(-5,35.5),(-8,36.7)]     # rounded sides of the case that turns over
def bar(yc,h,x,cap,k=0):return hull(lambda y:56.5+x,h,[(a,h,(lambda q:lambda y:q)(z+k)) for a,z in R],[M,M,M,ML,ML,ML,ML],cap,yc=yc,n=2,s=1.2 if x else 1.6,at=(0,yc,18))
parts=[
 hull(lambda y:46,68.6,[(0,68.6,lambda y:0),(0,68.6,lambda y:7)],[M],bottom=M,n=2),                   # flat carrier plate of the frame
 bar(0,68.2,0,M),
 *[bar(v*y,2.2,1.2,ML,.8) for v in(-1,1) for y in(56.4,61.1,65.8)],                                  # three ridges at each end, running round the sides
 free(lambda V:''.join(path(pd([V.pr(s*56.7,-53,16.5),V.pr(s*56.7,53,16.5)],False),s=2.2) for s in(-1,1) if s*V.v[0]>0),(50,0,18),TURN+SIDE), # slot in which the case slides
 art(F,(7,7),36.7),art(F,(8,N),35.2,1),
 body([(-41,-50.4),(41,-50.4),(41,50.4),(-41,50.4)],[(0,36.7),(-.5,39.4),(-2,40.6)],'#cfe3ee',s=1.1,layer=1,views=EDGE,bias=5),
]
for v in(-1,1): # sloped steel end piece between the lugs
    parts.append(prism([(v*68.2,26.8),(v*81.5,11.6),(v*81.5,7),(v*68.2,5.8)],-43,43,MD,MD,at=(0,v*75,14)))
parts+=lugs([(68.2,28),(72,26.8),(92.5,5.8),(93.5,1.2),(92.5,-5.2),(88,-5.8),(76,-1.2),(68.2,0)],43.2,line((68,56.5),(92,49.4),(93.5,48.3)),ML,M,MD,crease=(0,4,7))
parts+=[rod(90,54,58,6,16.5,MD,MD),rod(90,57.2,66.4,10.7,16.5,M,ML,ridges=22,cap_ring=.72)]
B=Band(smooth([(80,-3.5),(80.5,0),(82.5,2.8),(86.5,3.7),(92,2.3),(101,-2.9),(112,-12),(124,-24),(140,-44)]),line((80,42),(98,41.5),(143,39.5)),9.5,DARK,EDGE_,'#34466f',F,[0,1])
parts+=B.parts()
if __name__=='__main__':sheet(108,parts)
