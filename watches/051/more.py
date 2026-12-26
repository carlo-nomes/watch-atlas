"""Extra helpers for watches 51 to 60, on top of a copy of 001/parts.py"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from parts import *
def slab(P,z0,z1,side,cap=None,bottom=None,shrink=1,s=1.5,at=None,views=None,bias=0,layer=0):
    """flat piece with any outline at any place. shrink = size of the lower side compared with the upper side"""
    P=clockwise(P);n=len(P);cx,cy=sum(p[0] for p in P)/n,sum(p[1] for p in P)/n
    A=[(cx+(x-cx)*shrink,cy+(y-cy)*shrink,z0) for x,y in P];B=[(x,y,z1) for x,y in P]
    G=[([[A[i],A[(i+1)%n],B[(i+1)%n],B[i]] for i in range(n)],side,s)]
    if cap:G.append(([B],cap,s))
    if bottom:G.append(([A[::-1]],bottom,s))
    return Part(G,at or (cx,cy,(z0+z1)/2),views,None,bias,layer)

def half(P,n=4):
    """half width of a symmetrical case from points (|y|, x)"""
    return lin(P)
def mark(L,V,close=True,fill='none',s=1,c=INK):
    """3D points as one shape"""
    return path(pd([V.pr(*p) for p in L],close),fill,s,c)
def layer_free(fn,at,views=None,bias=0,layer=0):
    p=free(fn,at,views,bias);p.layer=layer;return p
_flank=flank
def flank(side,L,inside,out,top,bot,ctop,cside,cin=None,hole=None,art=None,F=None,n=44,s=1.6):
    """like flank() in parts.py, but the outer face follows the curve, so it is also right from 12 and 6"""
    p=_flank(side,L,inside,out,top,bot,ctop,cside,cin,hole,art,F,n,s);ys=[-L+2*L*i/n for i in range(n+1)];q=[]
    for a,b in zip(ys,ys[1:]):
        f_=[(side*out(a),a,bot(a)),(side*out(b),b,bot(b)),(side*out(b),b,top(b)),(side*out(a),a,top(a))];q.append(f_ if normal(f_)[0]*side>0 else f_[::-1])
    p.g=p.g[:-2]+[(q,cside,s)]+p.g[-1:];return p
class Flat_top(Part):
    """solid with any outline: sides first, then the top face over them"""
    def svg(s,V):
        o=''
        for faces,fill,w in s.g:
            vis=[F for F in faces if dot(normal(F),V.v)>1e-6*max(1,sum(abs(c) for p in F for c in p))]
            if vis:o+=geom(merge(vis,V),fill,w)
        return o+(s.extra(V) if s.extra else '')
def plate3(P,z0,z1,side,cap,s=1.5,at=(0,0,0),layer=0,bias=0,edges=()):
    """straight-sided piece; edges = numbers of the corner points that get an upright line"""
    q=solid([(P,z0),(P,z1)],side,cap,s,at=at,layer=layer,bias=bias);g=[q.g[-1],q.g[0]]+([q.g[1]] if cap else [])
    P=clockwise(P);n=len(P)
    def ex(V):
        if V.v[2]>.01 and 0:return ''
        o=''
        for i in edges:
            a,b,c=P[i-1],P[i],P[(i+1)%n]
            for u,w in((a,b),(b,c)):
                nx,ny=w[1]-u[1],-(w[0]-u[0])
                if nx*V.v[0]+ny*V.v[1]>.02*hypot(nx,ny):
                    if V.v[2]<.01:o+=path(pd([V.pr(*b,z0),V.pr(*b,z1)],False),s=.9)
                    break
        return o
    r=Flat_top(g,q.at,None,ex if edges else None,bias,layer);return r
_Br=Bracelet
class Bracelet(_Br):
    """square=True: the first link is cut straight where it meets the case"""
    def __init__(s,*a,square=False,**k):
        super().__init__(*a,**k)
        if square:
            f0,y0=s.IN,s.C[0][0]
            s.IN=lambda cut=0:[(max(y,y0),z) for y,z in f0(cut)]
