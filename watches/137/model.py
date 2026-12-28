# All numbers are in spec.yaml, except the steel loop at 12, which the builder has no part for (it only knows a wire loop at both ends).
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
from shapely.geometry import MultiPoint
from math import sin,cos,pi
parts=make(__file__)
del parts[2:6]                                  # the builder's own wire loops, which this watch does not have
# watch-spare.com photo 1 (front) and 1stdibs.com photos DSC_0499 and DSC_0503 (height): middle line of one arm, x, distance, height, half width
ARM=[(51.8,48.5,10.4,5.2),(51.6,54,10,5.1),(49.6,60.4,9.4,4.9),(46,66.4,8.7,4.8),(41,71.6,8,4.8),(35.6,75.4,7.4,4.7)]
def arm(h):
    def fn(V):
        B=[MultiPoint([V.pr(h*x+w*cos(a)*cos(b),-d+w*sin(a)*cos(b),z+w*.82*sin(b)) for a in[i*pi/8 for i in range(16)] for b in(-1.57,-1,-.5,0,.5,1,1.57)]).convex_hull for x,d,z,w in ARM]
        return geom(unary_union([a.union(b).convex_hull for a,b in zip(B,B[1:])]),'#cfceca',1.5)
    return fn
for h in(-1,1):
    side='right' if h>0 else 'left'
    parts.append(free(arm(h),(h*52,-60,9),(side,),bias=400))
    parts.append(free(arm(h),(h*52,-60,9),('top',),bias=5))
    parts.append(free(arm(h),(h*52,-60,9),TURN,bias=20 if h>0 else -60))
if __name__=='__main__':finish(__file__,parts)
