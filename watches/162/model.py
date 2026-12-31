# All numbers are in spec.yaml. Here only the shape of the case side: a rounded wall that curves inwards to the back, which the builder draws as an upright wall.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
import body as B_
def bridge_(L,out,top,bot,ctop,cside,extra=None):
    d=[L*sin(pi*i/60) for i in range(31)]
    right=[(out(y),-y) for y in d[::-1]]+[(out(y),y) for y in d[1:]]
    p=body(right+[(-x,y) for x,y in right[::-1]],[(-8.4,1.6),(-6.6,4),(-4.4,7),(-2.6,10.4),(-1.2,14),(-.3,17.6),(0,21),(-.4,23.6),(-1.2,25.6),(-2.2,27)],cside,cap=ctop,s=1.6,bias=30);p.extra=extra;return p
B_.bridge=bridge_
parts=make(__file__)
if __name__=='__main__':finish(__file__,parts)
