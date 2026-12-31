# All numbers are in spec.yaml, except what the builder has no part for: two rows of beads around the case, the flat loop that holds the strap, and the small round pieces in the case side.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,radians
parts=make(__file__)
N_=68;UP,LOW=29,10                                                  # beads per row, heights of the two rows
def beads_(V):
    o=''
    for z in(LOW,UP):
        d=''
        for i in range(N_):
            a=radians(2.7+360*i/N_);x,y=70.8*sin(a),-70.8*cos(a)
            if dot((x,y,0),V.v)>-2:u,v=V.pr(x,y,z);d+=f'M{u:.1f} {v:.1f}h0'
        o+=path(d,s=5.3)+path(d,s=3.6,c='#94733d')
    return o
parts.append(free(beads_,(0,0,20),bias=-1))
def loop_(V):                                                             # the flat loop between case and strap
    o=''
    for v in(-1,1):
        if V.v[2]>.01:o+=path(pd([V.pr(x,v*y,z) for x,y,z in((-9.8,66,15),(9.8,66,15),(9.8,75,18),(-9.8,75,18))]),'#9a7a45',1.2)
        elif abs(V.v[0])>.5:o+=path(pd([V.pr(0,v*y,z) for y,z in((66,11.5),(76,13.5),(76,18.5),(66,16.5))]),'#7b5f33',1.2)
    return o
parts.append(free(loop_,(0,0,0),('left','right')+TURN,bias=-70))
def ends_(V):                                                             # seen from 12 and 6 the loop lies over the strap
    return path(pd([V.pr(x,0,z) for x,z in((-9.8,11),(9.8,11),(9.8,22),(-9.8,22))]),'#9a7a45',1.2)
parts.append(free(ends_,(0,0,300),('top','bottom'),bias=300))
for a in(45,135,225,315):
    parts.append(kit.rod(a,69,71.4,4,19.5,'#7b5f33','#9a7a45',s=1.1));parts.append(kit.rod(a,71.4,72.2,2,19.5,'#c9c8c4','#dedcd8',s=.9,bias=1))
import watch as W_
back_=W_.write_back
D_=''.join(f'M{-70.8*sin(radians(2.7+360*i/N_)):.1f} {-70.8*cos(radians(2.7+360*i/N_)):.1f}h0' for i in range(N_))
W_.write_back=lambda *a,before='',**k:back_(*a,before=before+f'<g stroke-linecap="round"><path d="{D_}" stroke="#15171c" stroke-width="5.3"/><path d="{D_}" stroke="#94733d" stroke-width="3.6"/></g>',**k)
if __name__=='__main__':finish(__file__,parts)
