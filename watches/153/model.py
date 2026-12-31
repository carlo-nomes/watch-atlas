# All numbers are in spec.yaml, except the small round plate on the side at 9, which the builder has no part for.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,pi
parts=make(__file__)
def plate(V):                                   # phillips.com photo of the 9 o'clock side: a small round plate in the middle of the wall
    if V.v[0]>-.01:return ''
    c=lambda r:pd([V.pr(-71.2,r*sin(i*pi/12),12.2+r*cos(i*pi/12)) for i in range(24)])
    return path(c(4),'#ebc7a6',.8)+path(c(2.9),'#d2a27a',.4)
parts.append(free(plate,(0,0,300),('left',)+TURN,bias=300))
if __name__=='__main__':finish(__file__,parts)
