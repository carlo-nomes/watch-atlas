# All numbers are in spec.yaml, except the leather pad behind the case, the two loops that hold it and the ridges on the side of the ring, which the builder has no part for.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,radians
from shapely.geometry import MultiPoint
parts=make(__file__)
# analogshift.com photo 1: half width of the pad at each distance from the centre
PAD=[(0,84.6),(12,84),(25,82),(36,77.6),(50,70.6),(60,65),(72,59.4),(85,56.8),(95,55.4),(110,54),(146,53)]
for _ in range(3):PAD=[PAD[0]]+[(a[0]*(1-t)+b[0]*t,a[1]*(1-t)+b[1]*t) for a,b in zip(PAD,PAD[1:]) for t in(.25,.75)]+[PAD[-1]]      # soft curves, no corners
LOW=[(0,-1),(66,-1),(78,-1.2),(88,-1.6),(95,-3.4),(102,-7.6),(108,-12.6),(122,-24.6),(146,-47)]
for _ in range(2):LOW=[LOW[0]]+[(a[0]*(1-t)+b[0]*t,a[1]*(1-t)+b[1]*t) for a,b in zip(LOW,LOW[1:]) for t in(.25,.75)]+[LOW[-1]]
def low(d):return plinr(LOW,d)
def rim(ins,lo,hi):
    R=[(plinr(PAD,y)-ins,y) for y in range(lo,hi+1,2)];return R
def side(ins,s,a=-146,b=146):return [(s*(plinr(PAD,abs(y))-ins),y) for y in range(a,b+1,2)]
o=side(0,1)+side(0,-1)[::-1];END=124      # the other views stop here, like the strap
flat_='<path data-part="pad" d="'+pd([(100+x,140+y) for x,y in o])+'" fill="#23282b" stroke="#15171c" stroke-width="1.7"/>'+''.join('<path data-part="pad" d="'+pd([(100+x,140+y) for x,y in side(6,s)],False)+'" fill="none" stroke="#0c0d0f" stroke-width="1.2" stroke-dasharray="4 1.6"/>' for s in(1,-1))
# analogshift.com photos 2 and 5: the loops are wider than the strap and go through the pad on both sides
LW,L0,L1=46,111,121
loops_=''.join(f'<rect data-part="loop" x="{100-LW}" y="{y}" width="{2*LW}" height="{L1-L0}" rx="1.2" fill="#2c3135" stroke="#15171c" stroke-width="1.2"/>' for y in(140-L1,140+L0))
STRAP=[(95,4),(108,-5),(122,-17),(146,-40)]
def loop(V):
    s='';top=lambda d:plinr(STRAP,d)+1.3
    for v in(-1,1):
        h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
        if h:s+=path(pd([V.pr(h*LW,v*L0,top(L0)),V.pr(h*LW,v*L1,top(L1)),V.pr(h*LW,v*L1,low(L1)),V.pr(h*LW,v*L0,low(L0))]),'#1b1f22',1.1)
        if V.v[2]>.05 or V.v[1]*v>.05:s+=path(pd([V.pr(a,v*b,top(b)) for a,b in((-LW,L0),(LW,L0),(LW,L1),(-LW,L1))]),'#2c3135',1.2)
    return s
f_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg');t_=open(f_).read();i_=t_.index('>',t_.index('<svg'))+1;open(f_,'w').write(t_[:i_]+flat_+t_[i_:].replace('</svg>',loops_+'</svg>'))
def pad(V):
    U=[]
    for y in range(-END,END,4):
        a,b=y,y+4;Q=[(s*plinr(PAD,abs(v)),v,low(abs(v))-t) for v in(a,b) for s in(1,-1) for t in(0,5)]
        U.append(MultiPoint([V.pr(*q) for q in Q]).convex_hull)
    s=geom(unary_union(U),'#1b1f22',1.7)
    if V.v[2]>.05:
        s+=path(pd([V.pr(x,y,low(abs(y))) for x,y in side(0,1,-END,END)+side(0,-1,-END,END)[::-1]]),'#23282b',.8)
        for k in(1,-1):s+=path(pd([V.pr(x,y,low(abs(y))) for x,y in side(6,k,-END,END)],False),s=1).replace('<path','<path stroke-dasharray="4 1.6"')
    return s
p_=free(pad,(0,0,-60),('left','right','top','bottom')+tuple(TURN),bias=-900);parts.insert(0,p_)
parts.append(free(loop,(0,0,300),('left','right','top','bottom')+tuple(TURN),bias=310))
def ridges(V):
    d=''
    for i in range(160):
        a=radians(2.25*i);x,y=sin(a),-cos(a)
        if dot((x,y,0),V.v)>.12:d+=pd([V.pr(73*x,73*y,25.6),V.pr(73*x,73*y,31.4)],False)
    s=path(d,s=.9)
    if V.v[1]<-.5:s+=path(pd([V.pr(x,-73,z) for x,z in((-2.7,26.5),(2.7,26.5),(2.7,33),(-2.7,33))]),'#c4161c',.6)
    return s
parts.append(free(ridges,(0,0,300),('left','right','top','bottom'),bias=40))
t_=free(ridges,(0,0,27),TURN,bias=200);t_.layer=1;parts.append(t_)
if __name__=='__main__':finish(__file__,parts)
