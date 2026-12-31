# All numbers are in spec.yaml, but for the slot in the crown.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
parts=make(__file__)
# the slot across the end of the crown, which the builder has no part for
parts.append(free(lambda V:path(pd([V.pr(79.5,-3.4,6.4),V.pr(79.5,3.4,12.8)],False),'none',1.3),(79.5,0,9.6),('right',)+TURN,bias=300))
if __name__=='__main__':finish(__file__,parts)
