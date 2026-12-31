# All numbers are in spec.yaml, except the narrow outer face of the lugs in the turned and side views, which the builder has no part for.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
parts=make(__file__)
zt=plin([(49,23),(58,21.6),(70,16.8),(80,11.4),(87,7.6)])
RIDGE=[(55,53.8),(62,50.2),(72,46.8),(80,43.6),(84.6,41)]      # Sothebys front photo: the sharp line, from the root to the tip
EDGE=[(55,53.8),(62,52),(72,49.8),(79,47.8),(83,45.6),(86.4,41.8)]
def face(h,v):                                                 # fratellowatches.com photo of the crown side: the outer face slopes down from the ridge
    def fn(V):
        if V.v[0]*h<-.6:return ''
        return path(pd([V.pr(h*x,v*d,zt(d)) for d,x in RIDGE]+[V.pr(h*x,v*d,zt(d)-min(3,(d-55)*.3)) for d,x in EDGE[::-1]]),'#9b9d9f',.7)
    return free(fn,(h*55,v*30,14.1),('left','right')+tuple(TURN),bias=1)
parts+=[face(h,v) for h in(-1,1) for v in(-1,1)]
if __name__=='__main__':finish(__file__,parts)
