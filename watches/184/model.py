# All numbers are in spec.yaml, except the pin holes in the sides of the lugs, which the builder has no part for.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
from math import sin,cos,pi
parts=make(__file__)
def holes(V):                                   # analogshift.com photo of the crown side: a round hole near each tip
    h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
    return ''.join(path(pd([V.pr(h*48,v*83.6+1.9*cos(i*pi/8),6.4+1.9*sin(i*pi/8)) for i in range(16)]),'#3a3d40',.8) for v in(-1,1)) if h else ''
parts.append(free(holes,(0,0,300),('left','right')+tuple(TURN),bias=300))
if __name__=='__main__':finish(__file__,parts)
