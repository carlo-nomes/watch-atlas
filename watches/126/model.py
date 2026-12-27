# All numbers are in spec.yaml, except the fine groove and the lower edge of the wall, which the builder has no part for.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
from math import sin,cos,pi
parts=make(__file__)
def groove(V):                                  # Monochrome photo 2255: a thin line a little below the middle of the wall, between the lugs; the crown interrupts it
    h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
    if not h:return ''
    runs=[(-46,46)] if h<0 else [(-46,-7),(7,46)];s=''
    for z,w in((12.9,.9),(9.6,1.2)):             # the groove, and the edge where the wall turns in to the back
        o=''
        for a,b in runs:
            Q=[V.pr(h*73*cos((a+(b-a)*i/12)*pi/180),73*sin((a+(b-a)*i/12)*pi/180),z) for i in range(13)]
            o+='M'+'L'.join(f'{q[0]:.1f} {q[1]:.1f}' for q in Q)
        s+=f'<path d="{o}" fill="none" stroke="#5d6064" stroke-width="{w}"/>'
    return s
parts.append(free(groove,(0,0,300),('left','right')+TURN,bias=300))
if __name__=='__main__':finish(__file__,parts)
