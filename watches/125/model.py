# Panerai Radiomir 3646. Case 47 mm = 132 units, so 1 mm = 2.81 units. Thickness about 15 mm with the domed glass = 42 units (estimate from an angled photo).
# The front comes from draw.py. The back is described by the auction house as twelve-sided; no straight back photo of this watch was found.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
from math import sin,cos,pi
M,ML,MD='#b9bdc0','#dcdfe1','#8f9498';S,SE,LI='#4a3126','#38241c','#8a6a52'
F=Front('125/front.svg');N=len(F.kids)-1;case=resample(pts(F,11),120)
ngon=lambda r,n=12:[(r*sin(2*pi*(i+.5)/n),-r*cos(2*pi*(i+.5)/n)) for i in range(n)]
def wire(v):
    """wire loop: a thin round bar bent in a U, at mid height of the case"""
    def fn(V):
        P=[(-42.5,v*58),(-42.5,v*70.5),(-38.5,v*74.5),(38.5,v*74.5),(42.5,v*70.5),(42.5,v*58)]
        d=pd([V.pr(x,y,9) for x,y in P],False)
        return path(d,s=5.4)+path(d,s=2.6,c=ML)
    return free(fn,(0,v*70,9),None,-2)
parts=[body(ngon(50),[(-3,0),(-1.5,1.4),(0,4.5)],ML,bottom=ML,bias=-6),                       # twelve-sided screwed back
 body(circle(56),[(0,4),(0,6)],M,s=1.3,bias=-5),
 solid([(grow(case,-5),5.5),(case,9),(case,17),(grow(case,-4),22)],M,cap=M,s=1.6,bias=-3),         # cushion case with rounded edges
 body(circle(61),[(0,21.5),(-1.5,25),(-5.6,27)],ML,cap=ML,layer=1),                              # sloped polished ring
 flat(F,(14,N),27.2),
 body(circle(55.4),[(0,27),(-.6,33),(-4,38),(-12,41),(-26,42)],GL,s=1.1,layer=1,views=SIDES,bias=5), # high domed plastic glass
 turned_part(90,[(64,3.4),(67.4,3.4),(67.6,6.4),(70,8.4),(76,7.8),(78.6,5.2)],13,M,ML,ridges=22,rr=(69,77,8),ring=.5),
 wire(-1),wire(1)]
curve=smooth([(66,7.5),(72,10.5),(76,10),(84,6),(96,-3),(110,-15),(124,-30),(142,-52)])
parts+=Band(curve,34.5,6.5,S,SE,LI,F,(4,7)).parts()
if __name__=='__main__':
    a=strap_back(64,lambda d:34.5,LI,S,12)
    b=C_(57,M,1.2)+poly(ngon(51),ML,1.5)+C_(42,'#c6c9cb',.9,c='#7d8286')
    write_back(125,[0,1,2,3,8,9,10,11],b,F,before=a);sheet(125,parts)
