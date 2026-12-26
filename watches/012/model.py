# Reverso Tribute Monoface. 113 units = 24.4 mm, so 1 mm = 4.63 units. Thickness 7.56 mm = 35 units.
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,os.path.dirname(H_)]
from kit import *
from extra import *
M,ML,MD,DARK,EDGE_='#d6d9db','#eff1f2','#a4a9ae','#1e2b4b','#17223c'
F=Front('012/front.svg')
def box(hw,hh):return lambda y:hw
R=[(-9,3.5),(-3.5,6),(-.8,10),(0,15),(0,22),(-1.5,27),(-5,30.5),(-8,31.5)]     # rounded sides of the case that turns over
def bar(yc,h,x,cap,k=0):return hull(lambda y:56.5+x,h,[(a,h,(lambda q:lambda y:q)(z+k)) for a,z in R],[M,M,M,ML,ML,ML,ML],cap,yc=yc,n=2,s=1.2 if x else 1.6,at=(0,yc,16))
parts=[
 hull(lambda y:46,71.5,[(0,71.5,lambda y:0),(0,71.5,lambda y:6)],[M],bottom=M,n=2),                   # flat carrier plate
 bar(0,71,0,M),
 *[bar(v*y,2.3,1.2,ML,.8) for v in(-1,1) for y in(59.2,64,68.8)],                                    # three ridges at each end, running round the sides
 free(lambda V:''.join(path(pd([V.pr(s*56.7,-56,14),V.pr(s*56.7,56,14)],False),s=2.2) for s in(-1,1) if s*V.v[0]>0),(50,0,16),TURN+SIDE), # slot in which the case slides
 art(F,(39,40),31.5),art(F,(41,81),30,1),
 body([(-42,-52),(42,-52),(42,52),(-42,52)],[(0,31.5),(-.5,33.6),(-2,34.6)],'#cfe3ee',s=1.1,layer=1,views=EDGE,bias=5),
]
for v in(-1,1): # sloped steel piece between the lugs
    parts.append(prism([(v*70.5,23),(v*83,10),(v*83,6),(v*70.5,5)],-47,47,MD,MD,at=(0,v*77,12)))
parts+=lugs([(70.5,24),(74,23),(94,5),(95,1),(94,-4.5),(90,-5),(78,-1),(70.5,0)],46.8,line((70,56),(93,51.5),(95,49.5)),ML,M,MD,crease=(0,4,7))
parts+=[rod(90,54,58,6,14,MD,MD),rod(90,57.5,66.5,11.5,14,M,ML,ridges=22,cap_ring=.72)]
B=Band(smooth([(80.5,-3),(81,0),(83,2.4),(87,3.2),(92,2),(101,-2.5),(112,-10.5),(124,-21),(140,-38)]),line((82,42),(98,42),(141,39)),9.5,DARK,EDGE_,'#34466f',F,[0,1,2,3,12,13,14,15])
parts+=B.parts()
if __name__=='__main__':sheet(12,parts)
