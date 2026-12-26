# Panerai Radiomir 3646 Type D. Case 47 mm = 132 units, so 1 mm = 2.81 units. Middle case 6.3 mm = 18 units; total about 15 mm with the glass (estimate).
# The front comes from draw.py. Back and side after straight photos of a sister watch of the same batch (case number 260691).
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
from math import sin,cos,pi
M,ML,MD='#b9bdc0','#dcdfe1','#8f9498';S,SE,LI='#4a3126','#38241c','#8a6a52'
F=Front('125/front.svg');N=len(F.kids)-1;case=resample(pts(F,11),120)
ngon=lambda r,n=12:[(r*sin(2*pi*i/n),-r*cos(2*pi*i/n)) for i in range(n)]
def wire(v):
    """wire loop: a thin round bar bent in a U, at mid height of the case"""
    def fn(V):
        P=[(-42.5,v*50),(-42.5,v*70.5),(-38.5,v*74.5),(38.5,v*74.5),(42.5,v*70.5),(42.5,v*50)]
        d=pd([V.pr(x,y,9) for x,y in P],False)
        return path(d,s=5.4)+path(d,s=2.6,c=ML)
    return free(fn,(0,v*70,9),None,-2)
parts=[body(ngon(62),[(-3,-2),(-1,-.6),(0,.6),(0,4.6)],ML,bottom=ML,bias=-6),                  # twelve-sided screwed back, nearly as wide as the case
 solid([(grow(case,-5),4),(case,9.5),(case,16),(grow(case,-5),21.5)],M,cap=M,s=1.6,bias=-3),       # cushion case, sides taper to an edge
 body(circle(61),[(-1.2,21.5),(0,22.6),(0,30),(-2.4,31.6)],ML,cap=ML,layer=1),                    # tall, upright polished ring
 flat(F,(14,N),31.8),
 body(circle(55.4),[(0,31.6),(-1.5,35),(-7,38.6),(-17,40.6),(-30,41.4)],GL,s=1.1,layer=1,views=SIDES,bias=5), # domed plastic glass
 turned_part(90,[(64,3.8),(67.6,3.8),(67.7,6.5),(70.6,8.4),(74.4,9.7),(76.6,8),(77.8,4)],13,M,ML,ridges=22,rr=(70.6,74.4,9),ring=.5),
 wire(-1),wire(1)]
curve=smooth([(66,7.5),(72,10.5),(76,10),(84,6),(96,-3),(110,-15),(124,-30),(142,-52)])
parts+=Band(curve,34.5,6.5,S,SE,LI,F,(4,7)).parts()
if __name__=='__main__':
    a=strap_back(64,lambda d:34.5,LI,S,12)
    b=poly(ngon(62),ML,1.5)+C_(58.4,'#c6c9cb',.9,c='#7d8286')
    write_back(125,[0,1,2,3,8,9,10,11],b,F,before=a);sheet(125,parts)
