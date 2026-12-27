# All numbers are in spec.yaml. Only the teeth on the side of the turning ring are drawn here: they come in groups of seven with plain stretches between them.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
parts=make(__file__)
def grooves(V):
    o=''
    for k in range(12):
        for j in range(-3,4):
            a=D(30*k+3.25*j);x,y=sin(a),-cos(a)
            if x*V.v[0]+y*V.v[1]>.12:o+=path(pd([V.pr(72.1*x,72.1*y,36.2),V.pr(72.1*x,72.1*y,41.8)],False),s=1,c='#77797c')
    return o
g_=free(grooves,(0,0,40),('left','right','top','bottom')+TURN,bias=2);g_.layer=1;parts.append(g_)
if __name__=='__main__':finish(__file__,parts)
