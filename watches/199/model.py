# All numbers are in spec.yaml, except the pin holes near the tips of the steel block and its closed top in the turned views, which the builder has no part for.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
from math import sin,cos,pi
parts=make(__file__)
def holes(V):                                   # us.braun-clocks.com photo 81fae876: a small round pin hole near each tip, seen from the side
    h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
    return ''.join(path(pd([V.pr(h*46.8,v*84.2+1.4*cos(i*pi/8),9.7+1.4*sin(i*pi/8)) for i in range(16)]),'#3a3d40',.7) for v in(-1,1)) if h else ''
parts.append(free(holes,(0,0,300),('left','right')+TURN,bias=300))
def plate(V):                                  # the flat top of the steel block between the black ring and the strap, seen in the turned views
    return path(pd([V.pr(x,y,15) for x,y in((-46.8,-76.4),(46.8,-76.4),(46.8,76.4),(-46.8,76.4))]),'#c6c7c9',1.7)
parts.append(free(plate,(0,0,5),TURN,bias=-60))
if __name__=='__main__':finish(__file__,parts)
