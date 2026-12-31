# All numbers are in spec.yaml, except the fine teeth on the edge of the ring in the side views.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,radians
parts=make(__file__)
def edge_(V):
    d=''
    for i in range(130):
        a=radians(360*i/130);x,y=sin(a),-cos(a)
        if dot((x,y,0),V.v)>.25:d+=pd([V.pr(73*x,73*y,30),V.pr(73*x,73*y,33.6)],False)
    return path(d,s=.6)
parts.append(free(edge_,(0,0,300),('left','right','top','bottom'),bias=40))
t_=free(edge_,(0,0,38),TURN,bias=200);t_.layer=1;parts.append(t_)
if __name__=='__main__':finish(__file__,parts)
