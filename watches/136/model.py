# The numbers are in spec.yaml. Added here, because the builder has no part for them: the slotted screw in the side of each lug, and the scalloped end of the crown.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
parts=make(__file__)
def lug_screws(V):
    """one slotted screw in the outer side of every lug, near the tip (gold 1521.30 on 1stDibs, both sides; Kibble Watches, photo 7)"""
    h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0;o='';y0,z0,r=71.6,4.7,2.6
    for v,a in((-1,95),(1,20)):
        pt=lambda q,t:V.pr(h*42.2,v*y0+q*cos(t),z0+q*sin(t))
        o+=path(pd([pt(r,2*pi*i/24) for i in range(24)]),'#d9b566',.9)+path(pd([pt(r*.8,D(a)),pt(-r*.8,D(a))],False),s=1.1,c='#4a3a18')
    return o if h else ''
parts.append(free(lug_screws,(0,0,300),('left','right')+TURN,bias=300))
def crown_end(V):
    if V.v[0]<=.01:return ''
    P=[(7.3-.75*abs(cos(6*t)),t) for t in(2*pi*i/96 for i in range(96))];return path(pd([V.pr(82.3,q*cos(t),10.6+q*sin(t)) for q,t in P]),'#ecca82',.9)
parts.append(free(crown_end,(0,0,301),('right',)+TURN,bias=301))
if __name__=='__main__':finish(__file__,parts)
