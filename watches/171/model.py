# All numbers are in spec.yaml, except the closed top of the case between ring and strap in the turned views, which the builder has no part for.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
from math import sin,cos,pi
parts=make(__file__)
def plate(V):                                  # the round top of the case under the ring
    return path(pd([V.pr(69*cos(i*pi/36),69*sin(i*pi/36),24) for i in range(72)]),'#d3d6d9',1.7)
parts.append(free(plate,(0,0,5),TURN,bias=-60))
if __name__=='__main__':finish(__file__,parts)
