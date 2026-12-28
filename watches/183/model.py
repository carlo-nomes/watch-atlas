# All numbers are in spec.yaml, except the closed top of the case between ring and strap in the turned views, which the builder has no part for.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
from math import sin,cos,pi
parts=make(__file__)
def plate(V):                                  # the round top of the case under the ring
    return path(pd([V.pr(70*cos(i*pi/36),70*sin(i*pi/36),24) for i in range(72)]),'#cfcfcd',1.7)
parts.append(free(plate,(0,0,5),TURN,bias=-60))
def wall(V):                                   # the case wall under the ring as far as the strap, so that no background shows between them
    return ''.join(path(pd([V.pr(x,v*y,z) for x,y,z in((-36.4,60,24),(36.4,60,24),(36.4,77,10),(-36.4,77,10))]),'#86888a',0) for v in(-1,1))
parts.append(free(wall,(0,0,4),TURN,bias=-61))
if __name__=='__main__':finish(__file__,parts)
