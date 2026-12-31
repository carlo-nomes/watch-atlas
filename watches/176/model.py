# All numbers are in spec.yaml, except the fine teeth on the edge of the ring in the side views.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,radians
parts=make(__file__)
next(p for p in parts if p.at[1]>30 and p.at[2]==17.4).bias=10            # the crown at 4 stands in front of the case side, also when seen from 3
def edge_(V):
    d=''
    for i in range(120):
        a=radians(3*i);x,y=sin(a),-cos(a)
        if dot((x,y,0),V.v)>.25:d+=pd([V.pr(73*x,73*y,29.4),V.pr(73*x,73*y,34.8)],False)
    return path(d,s=.6)
parts.append(free(edge_,(0,0,300),('left','right','top','bottom'),bias=40))
t_=free(edge_,(0,0,38),TURN,bias=200);t_.layer=1;parts.append(t_)
# seen from behind, the ring sticks out a little past the case and lies behind it
import watch as W_
back_=W_.write_back
W_.write_back=lambda *a,before='',**k:back_(*a,before=before+'<circle r="73" fill="#a3a5a7" stroke="#15171c" stroke-width="1.3"/>',**k)
if __name__=='__main__':finish(__file__,parts)
