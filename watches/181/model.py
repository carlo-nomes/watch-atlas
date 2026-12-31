# All numbers are in spec.yaml, except the coarse teeth of the ring, the 14 flat sides of the glass ring in the side and turned views, and finer steps for the round ends of the case.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,radians,pi
import body as B_
def bridge_(L,out,top,bot,ctop,cside,extra=None,n=48,s=1.7):             # the builder's case without lugs, with more steps near 12 and 6, so that the round ends stay round when turned
    ys=[-L*cos(pi*i/n) for i in range(n+1)]
    p=B_.prism([(y,top(y)) for y in ys]+[(y,bot(y)) for y in ys[::-1]],lambda y:-out(y),out,ctop,cside,cside,s,at=(0,0,(top(0)+bot(0))/2),crease=(0,n,n+1,2*n+1))
    side_=[]
    for h in(-1,1):
        q=[]
        for a,b in zip(ys,ys[1:]):
            f_=[(h*out(a),a,bot(a)),(h*out(b),b,bot(b)),(h*out(b),b,top(b)),(h*out(a),a,top(a))];q.append(f_ if B_.normal(f_)[0]*h>0 else f_[::-1])
        side_.append((q,cside,s))
    p.g=p.g[:-2]+side_;p.extra=extra;return p
B_.bridge=bridge_
parts=make(__file__)
G_=[radians(7.6+360*i/14) for i in range(15)];at_=lambda a,r:(r*sin(a),-r*cos(a))
def edge_(V):
    o=''
    for i in range(90):                                                  # teeth
        x,y=at_(radians(4*i),73.2)
        if dot((x,y,0),V.v)>.22:o+=path(pd([V.pr(x,y,33.6),V.pr(x,y,38.2)],False),s=1.9)
    for i,(a,b) in enumerate(zip(G_,G_[1:])):                            # the flat sides: shallow arches, as on the level photo
        m=(a+b)/2
        if dot((sin(m),-cos(m),0),V.v)>.12:o+=path(pd([V.pr(*at_(a+(b-a)*t/8,61.1),44+3.8*(1-(t/4-1)**2)**.5) for t in range(9)]),('#f0f0f0','#a5a4a5')[i%2],.6)
    return o
parts.append(free(edge_,(0,0,300),('left','right','top','bottom'),bias=40))
def teeth_(V):
    o=''
    for i in range(90):
        x,y=at_(radians(4*i),73.2)
        if dot((x,y,0),V.v)>.22:o+=path(pd([V.pr(x,y,33.6),V.pr(x,y,38.2)],False),s=1.9)
    return o
t_=free(teeth_,(0,0,38),TURN,bias=200);t_.layer=1;parts.append(t_)
def nut_(V):                                                             # the polished ring round the glass, seen turned
    ci=lambda r,z:[V.pr(x,y,z) for x,y in circle(r,72)];hull=lambda A,B:Polygon(A).union(Polygon(B)).convex_hull
    o=geom(hull(ci(62.6,40),ci(62.6,43.4)),'#c4c3c4',1)
    P=[at_(a,61.6) for a in G_[:14]];o+=geom(hull([V.pr(x,y,43.6) for x,y in P],[V.pr(x,y,48) for x,y in P]),'#a5a4a5',1)
    for i,(a,b) in enumerate(zip(G_,G_[1:])):
        m=(a+b)/2
        if dot((sin(m),-cos(m),0),V.v)>.05:o+=path(pd([V.pr(*at_(a,61.6),43.6),V.pr(*at_(b,61.6),43.6),V.pr(*at_(b,61.6),48),V.pr(*at_(a,61.6),48)]),('#d3d2d1','#8f8d8e')[i%2],.7)
    return o+path(pd([V.pr(x,y,48) for x,y in P]),'#e6e6e6',.9)+path(pd(ci(57,50)),'#c4c3c4',.5)
n_=free(nut_,(0,0,48),TURN,bias=350);n_.layer=2;parts.append(n_)
parts.append(free(lambda V:path(pd([V.pr(x,84,z) for x,z in((-1.6,16.4),(1.6,16.4),(1.6,21.4),(-1.6,21.4))]),'#d3d2d1',0),(0,0,300),('top','bottom'),bias=60))   # no seam where the two halves of the round end meet
# seen from behind, the toothed ring sticks out a little past the case and lies behind it
import watch as W_
back_=W_.write_back
W_.write_back=lambda *a,before='',**k:back_(*a,before=before+'<circle r="73" fill="#7d7c7d" stroke="#15171c" stroke-width="1.3"/>',**k)
if __name__=='__main__':finish(__file__,parts)
