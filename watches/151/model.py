# All numbers are in spec.yaml, except the raised waves in the sunken case sides, which the builder has no part for.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,pi,radians
parts=make(__file__)
# phillips.com lot 237424 photos 1 and 2: a sunken panel on each side of the crown and one long panel on the left (clock angles)
PANELS=[(53,79.6),(100.4,127),(233,307)];LOW,HIGH,R=12.4,27.2,70.6
def waves(s):
    def fn(V):
        if s*V.v[0]<.1:return ''
        pt=lambda a,z:V.pr(R*sin(radians(a)),-R*cos(radians(a)),z);o=''
        for a0,a1 in PANELS:
            if (a0<180)!=(s>0):continue
            n=max(1,round((a1-a0-3)/5));st=(a1-a0-3)/n
            o+=kit.path(kit.pd([pt(a0+(a1-a0)*i/20,LOW-1) for i in range(21)]+[pt(a1-(a1-a0)*i/20,HIGH+1) for i in range(21)]),'#a9abaf',.9)
            w=[kit.pd([pt(a0+1.5+st*(k+.15)+st*.7*(t/12+.16*sin(2*pi*t/12)),LOW+.6+(HIGH-LOW-1.2)*t/12) for t in range(13)],False) for k in range(n)]
            o+=''.join(kit.path(d,s=2.6,c='#494b4f') for d in w)+''.join(kit.path(d,s=1.6,c='#e3e4e6') for d in w)
        return o
    return kit.free(fn,(s*60,0,18),None,0)
parts+=[waves(1),waves(-1)]
if __name__=='__main__':finish(__file__,parts)
