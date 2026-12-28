# All numbers are in spec.yaml, except the flat top of the body, which shows past the round ring at 12 and 6 in the turned views.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
from math import sin,cos,pi
parts=make(__file__)
def plate(V):return path(pd([V.pr(71.2*sin(i*pi/48),77.1*cos(i*pi/48),28) for i in range(96)]),'#e6c583',1.5)
parts.append(free(plate,(0,0,26),TURN,bias=0))
if __name__=='__main__':finish(__file__,parts)
