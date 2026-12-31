# All numbers are in spec.yaml, except the ends of the fixed strap bars in the lugs, which the builder has no part for.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
from math import sin,cos,pi
parts=make(__file__)
def bars(V):                                   # bulangandsons.eu photo 6: small round ends of the bars in the sides of the lugs
    h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
    return ''.join(path(pd([V.pr(h*46.2,v*80+1.7*cos(i*pi/8),7.4+1.7*sin(i*pi/8)) for i in range(16)]),'#d6d4d1',.8) for v in(-1,1)) if h else ''
parts.append(free(bars,(0,0,300),('left','right')+tuple(TURN),bias=300))
if __name__=='__main__':finish(__file__,parts)
