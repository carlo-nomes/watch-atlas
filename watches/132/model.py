# All numbers are in spec.yaml, except the slotted screws in the outer sides of the lugs, which the builder has no part for.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,pi
parts=make(__file__)
def lug_screw(s,v,x=49.2,y=79,z=1.4,r=2.6):
    """seen only from its own side; size and place from the tilted photo of number 15 (phillips.com lot 208247 photo 1)"""
    def fn(V):
        if s*V.v[0]<.1:return ''
        ring=lambda q:kit.pd([V.pr(s*x,v*y+q*cos(t*pi/12),z+q*sin(t*pi/12)) for t in range(24)])
        return kit.path(ring(r),'#9c7b34',.7)+kit.path(ring(r*.72),'#e6cf8a',.5)+kit.path(kit.pd([V.pr(s*x,v*y-r*.5,z-r*.4),V.pr(s*x,v*y+r*.5,z+r*.4)],False),s=.8)
    return kit.free(fn,(s*x,v*y,z),None,400)
parts+=[lug_screw(s,v) for s in(1,-1) for v in(1,-1)]
if __name__=='__main__':finish(__file__,parts)
