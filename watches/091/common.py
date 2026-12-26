"""Shared helpers of watches 91 to 100: the parts of 001 and 031 plus a few more."""
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,os.path.dirname(H_)]
from p001 import *
from e031 import arcbar,bar,C_,poly,strap_back,write_back,contour,table,pin_holes,band_parts,ticks,dial,bend,el
TURN=('turned30','turned50')
def rrect(w,h,r,n=6,cx=0,cy=0):
    """rounded rectangle, half width w and half height h"""
    o=[]
    for x,y,a in((w-r,-h+r,0),(w-r,h-r,90),(-w+r,h-r,180),(-w+r,-h+r,270)):o+=[(cx+x+r*sin(D(a+90*i/n)),cy+y-r*cos(D(a+90*i/n))) for i in range(n+1)]
    return o
def dense(L,q=4):
    o=[L[0]]
    for (a,p),(b,r) in zip(L,L[1:]):
        m=max(1,int(abs(b-a)//q));o+=[(a+(b-a)*i/m,p+(r-p)*i/m) for i in range(1,m+1)]
    return o
def rails2(top,low,inside,outL,outR,ctop,cside,cin,s=1.6,bias=0,q=4):
    """case side with both lugs, left and right different"""
    top,low=dense(top,q),dense(low,q);prof=[(-d,z) for d,z in top[::-1]]+top[1:]+low[::-1]+[(-d,z) for d,z in low[1:]];n=len(top)*2-1
    return [prism(prof,(lambda y,h=h:h*inside),(lambda y,h=h,o=o:h*o(abs(y))),ctop,cside,cin,s,at=(h*55,0,(top[0][1]+low[0][1])/2),crease=(0,n-1),bias=bias) for h,o in((-1,outL),(1,outR))]
def holes(d,z,x,r=1.7,c='#2a2c31'):
    """pin holes in the outer side of the lugs"""
    def fn(V):
        h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
        return ''.join(path(pd([V.pr(h*x,v*d+r*cos(a*pi/8),z+r*sin(a*pi/8)) for a in range(16)]),c,.8) for v in(-1,1)) if h else ''
    p=Part([],(400,0,z),('right','left')+TURN,fn);p.layer=0;return p
def lay(F,ids,zf,at,views=TURN,layer=0,bias=0,clip=None):
    p=Part([],at,views,lambda V:on(F,ids,zf,V),bias,layer);return p
def lift(p,b):p.bias+=b;return p
def plank2(top,low,inner,outL,outR,ctop,cside,cin,q=4,bias=0,z=14,s=1.6):
    """like rails2, but the outer side is built from many faces, so that bulges also show from 12 and 6"""
    t,l=table(top),table(low);L=top[-1][0];n=int(2*L/q);Y=[-L+2*L*i/n for i in range(n+1)];o=[]
    for h,w in((-1,outL),(1,outR)):
        x=lambda y:h*max(inner+.3,w(abs(y)));g=lambda Q:Q if h>0 else Q[::-1];T,B,O,N=[],[],[],[]
        for a,b in zip(Y,Y[1:]):
            T.append(g([(h*inner,a,t(a)),(x(a),a,t(a)),(x(b),b,t(b)),(h*inner,b,t(b))]));B.append(g([(h*inner,b,l(b)),(x(b),b,l(b)),(x(a),a,l(a)),(h*inner,a,l(a))]))
            O.append(g([(x(a),a,l(a)),(x(b),b,l(b)),(x(b),b,t(b)),(x(a),a,t(a))]));N.append(g([(h*inner,b,l(b)),(h*inner,a,l(a)),(h*inner,a,t(a)),(h*inner,b,t(b))]))
        e=lambda y,k:g([(h*inner,y,l(y)),(x(y),y,l(y)),(x(y),y,t(y)),(h*inner,y,t(y))][::k])
        o.append(Part([(B,cside,s),(N,cin,s),(O,cside,s),([e(-L,1),e(L,-1)],cside,s),(T,ctop,s)],(h*55,0,z),None,None,bias))
    return o
def rsolid(w,h,r,prof,side,cap,**k):
    """rounded rectangle with a shaped edge: prof=[(offset,z)...]"""
    return solid([(rrect(w+d,h+d,max(.6,r+d)),z) for d,z in prof],side,cap,**k)
