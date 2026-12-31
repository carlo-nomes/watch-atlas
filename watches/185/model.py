# All numbers are in spec.yaml, except the holes for the strap bars, which the builder has no part for.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
from math import sin,cos,pi
parts=make(__file__)
def holes(V):                                   # oliverandclarke.com OC1060, angled photo of the crown side: a small hole for the strap pin near each tip
    h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
    return ''.join(path(pd([V.pr(h*48.2,v*82.6+1.5*cos(i*pi/8),5+1.5*sin(i*pi/8)) for i in range(16)]),'#2c2d30',.7) for v in(-1,1)) if h else ''
parts.append(free(holes,(0,0,300),('left','right')+TURN,bias=300))
if __name__=='__main__':finish(__file__,parts)
