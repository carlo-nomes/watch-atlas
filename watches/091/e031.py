# Small additions used by the models 031 to 040 (kit.py itself stays unchanged).
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit import *
from shapely.geometry import Polygon,LineString,Point
def table(T):
    """function through the points [(d, value)...], straight in between"""
    T=sorted(T)
    def f_(d):
        d=abs(d)
        if d<=T[0][0]:return T[0][1]
        for (a,p),(b,q) in zip(T,T[1:]):
            if d<=b:return p+(q-p)*(d-a)/(b-a)
        return T[-1][1]
    return f_
def bend(d0,z0,slope,end=140,n=14,drop=.0062):
    """gentle curve that starts at distance d0, height z0"""
    return [(d0+(end-d0)*i/n,z0-slope*(end-d0)*i/n-drop*((end-d0)*i/n)**2) for i in range(n+1)]
def turned_part(P,z,y=0,side='#ccc',cap='#ddd',ridges=0,s=1.5,cap_r=None,cap2=None,angle=90,n=48,bias=0,line=INK,dome=None):
    """a turned shape (crown) that sticks out at this clock angle: P=[(distance, radius)...]"""
    dx,dy=sin(D(angle)),-cos(D(angle));ax=(dx,dy,0)
    p=lambda r,q,a:(dx*r-dy*q*cos(a),y+dy*r+dx*q*cos(a),z+q*sin(a));G=[]
    A=lambda i:2*pi*i/n;S=[]
    for (r0,q0),(r1,q1) in zip(P,P[1:]):
        for i in range(n):
            F=[p(r0,q0,A(i)),p(r0,q0,A(i+1)),p(r1,q1,A(i+1)),p(r1,q1,A(i))];m=tuple(sum(k[j] for k in F)/4 for j in range(3))
            out=sub(m,p((r0+r1)/2-(q1-q0)*0,0,0));S.append(F if dot(normal(F),(out[0],out[1],out[2]))>=0 else F[::-1])
    G.append((S,side,s))
    C=[p(P[-1][0],P[-1][1],A(i)) for i in range(n)];C=C if dot(normal(C),ax)>0 else C[::-1];G.append(([C],cap,s))
    def ex(V):
        o='';k=dot(ax,V.v)
        for i in range(ridges):
            a=2*pi*(i+.5)/ridges;L=[]
            for (r0,q0),(r1,q1) in zip(P,P[1:]):
                if dot(sub(p(r0,q0,a),p(r0,0,0)),V.v)+max(0,(q0-q1)/max(.01,r1-r0))*q0*k-max(0,(q1-q0)/max(.01,r1-r0))*q0*k>.1*q0 and q0>3:L.append([V.pr(*p(r0+.3,q0,a)),V.pr(*p(r1,q1,a))])
            for l in L:
                if hypot(l[0][0]-l[1][0],l[0][1]-l[1][1])>.6:o+=path(pd(l,False),s=.8,c=line)
            if k>.9:o+=path(pd([V.pr(*p(P[-1][0],P[-1][1],a)),V.pr(*p(P[-1][0],P[-1][1]*.8,a))],False),s=.8,c=line)
        if cap_r and k>.05:o+=path(pd([V.pr(*p(P[-1][0],P[-1][1]*cap_r,A(i))) for i in range(n)]),cap2 or cap,1)
        return o
    r=(P[0][0]+P[-1][0])/2
    return Part(G,p(r,0,0),None,ex,bias)
def solid(outline,z0,z1,side,cap,at=None,s=1.5,bevel=0,**k):
    """flat shape in the plane of the dial, z0 to z1 (crown guards and the like)"""
    c=(sum(p[0] for p in outline)/len(outline),sum(p[1] for p in outline)/len(outline),(z0+z1)/2)
    return body(outline,[(0,z0),(0,z1)] if not bevel else [(0,z0),(0,z1-bevel),(-bevel,z1)],side,cap=cap,s=s,at=at or c,**k)
def band_parts(b,joints=(),line=INK,w=1.1):
    """band with the joints of the links also on its edge"""
    o=[]
    C=b.C;N=[]
    for i,(y,z) in enumerate(C):
        a=C[max(0,i-1)];c=C[min(len(C)-1,i+1)];dy,dz=c[0]-a[0],c[1]-a[1];l=hypot(dy,dz) or 1;N.append((dz/l,-dy/l))
    def nor(y):
        for (a,m),(c,n) in zip(zip(C,N),zip(C[1:],N[1:])):
            if a[0]<=y<=c[0]:t=(y-a[0])/((c[0]-a[0]) or 1);return (m[0]+(n[0]-m[0])*t,m[1]+(n[1]-m[1])*t)
        return N[-1]
    def ex(V,v):
        r=b.svg(V,v);h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
        if h:
            for y in joints:
                if y<b.end-.5:
                    z=b.z(y);n=nor(y);r+=path(pd([V.pr(h*b.half(y),v*y,z),V.pr(h*b.half(y),v*(y+n[0]*b.t),z+n[1]*b.t)],False),s=w,c=line)
        return r
    for v in(-1,1):m=(C[0][0]+b.end)/2;o.append(Part([],(0,v*m,b.z(m)),None,lambda V,v=v:ex(V,v)))
    return o
def contour(P):
    """half width of an outline at distance d from the middle (right side)"""
    g=Polygon(P);g=g if g.is_valid else g.buffer(0);B=g.bounds
    def w(y):
        o=[]
        for yy in(y,-y):
            yy=max(B[1]+.05,min(B[3]-.05,yy));q=g.intersection(LineString([(0,yy),(300,yy)]))
            if not q.is_empty:o.append(q.bounds[2])
        return max(o) if o else 0
    T=[(d,w(d)) for d in [i*.5 for i in range(int(2*max(-B[1],B[3]))+1)]];return table(T)
def rails(top,low,inside,outside,ctop,cside,cin,s=1.6,bias=0):
    """case side with both lugs in one piece, left and right. top/low = [(distance, z)...] from the middle to the tip"""
    def dense(L):
        o=[L[0]]
        for (a,p),(b,q) in zip(L,L[1:]):
            m=max(1,int(abs(b-a)//4));o+=[(a+(b-a)*i/m,p+(q-p)*i/m) for i in range(1,m+1)]
        return o
    top,low=dense(top),dense(low)
    prof=[(-d,z) for d,z in top[::-1]]+top[1:]+low[::-1]+[(-d,z) for d,z in low[1:]]
    n=len(top)*2-1
    return [prism(prof,(lambda y,h=h:h*(inside(abs(y)) if callable(inside) else inside)),(lambda y,h=h:h*outside(abs(y))),ctop,cside,cin,s,at=(h*55,0,(top[0][1]+low[0][1])/2),crease=(0,n-1),bias=bias) for h in(-1,1)]
def pin_holes(d,z,x,r=1.5,c='#2a2c31'):
    """pin hole in the outer side of the lugs"""
    def fn(V):
        h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
        if not h:return ''
        return ''.join(path(pd([V.pr(h*x,v*d+r*cos(a*pi/8),z+r*sin(a*pi/8)) for a in range(16)]),c,.8) for v in(-1,1))
    return Part([],(400,0,z),('right','left','turned30','turned50'),fn)
def write_back(n,mirror,after,F=None,before=''):
    """back.svg: mirrored elements of the front, then own drawing with the centre at 0,0"""
    F=F or Front(f'{n:03d}/front.svg');x=F.xml(mirror) if mirror else ''
    x=x.replace('id="','id="m').replace('url(#','url(#m')
    open(f'{HERE}/{n:03d}/back.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280"><g transform="translate(100 140)" stroke-linejoin="round" stroke-linecap="round">{before}<g transform="scale(-1 1)">{x}</g>{after}</g></svg>')
def el(t,fill='none',s=0,c=INK,**a):
    a=''.join(f' {k.replace("_","-")}="{v}"' for k,v in a.items());return f'<{t}{a} fill="{fill}"'+(f' stroke="{c}" stroke-width="{s}"' if s else '')+'/>'
def C_(r,fill='none',s=1.2,x=0,y=0,c=INK):return el('circle',fill,s,c,cx=f(x),cy=f(y),r=f(r))
def arcbar(r,a0,a1,w,c,cx=0,cy=0):
    """lettering bar along the rim, clock angles"""
    p=lambda a:(cx+r*sin(D(a)),cy-r*cos(D(a)));A,B=p(a0),p(a1)
    return f'<path d="M{f(A[0])} {f(A[1])}A{r} {r} 0 {1 if abs(a1-a0)>180 else 0} {1 if a1>a0 else 0} {f(B[0])} {f(B[1])}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def bar(x,y,w,h,c,rot=0):return f'<rect x="{f(x-w/2)}" y="{f(y-h/2)}" width="{f(w)}" height="{f(h)}" rx="{f(h/2)}" fill="{c}"'+(f' transform="rotate({rot} {f(x)} {f(y)})"' if rot else '')+'/>'
def ticks(r0,r1,n,s,c,off=0):
    return '<path d="'+''.join(f'M{f(r0*sin(2*pi*(i+off)/n))} {f(-r0*cos(2*pi*(i+off)/n))}L{f(r1*sin(2*pi*(i+off)/n))} {f(-r1*cos(2*pi*(i+off)/n))}' for i in range(n))+f'" fill="none" stroke="{c}" stroke-width="{s}" stroke-linecap="butt"/>'
def poly(P,fill,s=1.2,c=INK,close=True):return path(pd(P,close),fill,s,c)
def strap_back(d0,half,lining,edge,fold=8,stitch=None,end=146,inset=4.5):
    """underside of a leather strap: lining, and the outer leather folded round the pin"""
    o=''
    for v in(-1,1):
        g=lambda a,b:[(-half(a),v*a),(half(a),v*a),(half(b),v*b),(-half(b),v*b)]
        o+=poly(g(d0,end),lining,2)+poly(g(d0,d0+fold),edge,1.6)
        if stitch:
            for h in(-1,1):o+=f'<path d="M{f(h*(half(d0+fold)-inset))} {f(v*(d0+fold+4))}L{f(h*(half(end)-inset))} {f(v*end)}" fill="none" stroke="{stitch}" stroke-width="1" stroke-dasharray="3.4 2.2" stroke-linecap="butt"/>'
    return o

def dial(F,which,z):
    """like flat(), but always on top of the ring print although it lies a little lower"""
    p=flat(F,which,z);p.bias+=60;return p
