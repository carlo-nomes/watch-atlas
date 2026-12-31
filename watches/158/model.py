# All numbers are in spec.yaml. Here only what the builder has no part for: the notches as seen on the edge of the ring, and the facets of the crown.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,radians,pi
import body
turned_=body.turned_part
def faceted(angle,prof,z,side,cap,ridges=0,rr=None,**k):                 # crown: dark triangles with their base at the case and their point outwards
    p=turned_(angle,prof,z,side,cap,**k);old=p.extra;a0,a1,q=rr;pt=lambda x,t:(x,q*cos(t),z+q*sin(t))
    def ex(V):
        o=''
        for i in range(ridges):
            t=2*pi*i/ridges;w=.8*pi/ridges
            if cos(t)*V.v[1]+sin(t)*V.v[2]>.2:o+=path(pd([V.pr(*pt(a0+.3,t-w)),V.pr(*pt(a1-.5,t)),V.pr(*pt(a0+.3,t+w))]),'#77797d',.6)
            if V.v[0]>.9:o+=path(pd([V.pr(*pt(a1,t)),V.pr(a1,.88*q*cos(t),z+.88*q*sin(t))],False),s=.8)
        return o+(old(V) if old else '')
    p.extra=ex;return p
body.turned_part=faceted
lay_=body.lay
def hidden(*a,**k):p=lay_(*a,**k);p.views=('top','bottom');return p                       # the bevel of the lugs: the builder would lay it over the strap at the far side and under the near lug
body.lay=hidden
parts=make(__file__)
at_=lambda a,r:(r*sin(radians(a)),-r*cos(radians(a)))
def notch(V,slope):                                                      # one V every 15 degrees: open at the edge, its point near the glass
    o=''
    for i in range(24):
        a=15*i;x,y=at_(a,73.4)
        if dot((x,y,0),V.v)<=.12:continue
        p=lambda b,r,z:V.pr(*at_(b,r),z)
        if slope:o+=path(pd([p(a-1.8,73.4,30.2),p(a,67.8,33.9),p(a,73.4,27.6)]),'#b9bbbe',.6)+path(pd([p(a+1.8,73.4,30.2),p(a,67.8,33.9),p(a,73.4,27.6)]),'#55575c',.6)
        else:o+=path(pd([p(a-1.8,73.4,30.2),p(a,72.7,30.6),p(a,73.4,27.6)]),'#b9bbbe',.5)+path(pd([p(a+1.8,73.4,30.2),p(a,72.7,30.6),p(a,73.4,27.6)]),'#55575c',.5)
    return o
parts.append(free(lambda V:notch(V,True),(0,0,300),('left','right','top','bottom'),bias=40))
import yaml
S_=yaml.safe_load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'spec.yaml')))['case'];bev=S_['facets'][0]['points'];top_=plin([tuple(p) for p in S_['top']])
def bevel(V):                                                            # only the lugs on the near side show it
    h=1 if V.v[0]>0 else -1
    return ''.join(path(pd([V.pr(h*x,v*d,top_(d)) for d,x in bev]),'#f4f5f4',s=.5,c='#a3a5a8') for v in(-1,1))
parts.append(free(bevel,(0,0,0),TURN,bias=320))
t_=free(lambda V:notch(V,False),(0,0,38),TURN,bias=200);t_.layer=1;parts.append(t_)
# seen from behind, the ring sticks out a little past the case and lies behind it and behind the strap
import watch as W_
back_=W_.write_back
W_.write_back=lambda *a,before='',**k:back_(*a,before='<circle r="73.2" fill="#a3a5a8" stroke="#15171c" stroke-width="1.4"/>'+before,**k)
if __name__=='__main__':finish(__file__,parts)
