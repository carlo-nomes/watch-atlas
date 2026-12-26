"""Extra parts for watches 1 to 10, built on kit.py (kit.py itself is not changed)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit import *
from shapely.geometry import box
import math
ST,SL,SD,SW='#bdc2c6','#d3d6d9','#9da3a9','#eceef0'
LIN='#6f757b'
def lin(pts):
    """height or width as a function of |y|, through points, smoothed"""
    P=smooth(pts)
    def g(y):
        y=abs(y)
        if y<=P[0][0]:return P[0][1]
        for (a,p),(b,q) in zip(P,P[1:]):
            if a<=y<=b and b>a:return p+(q-p)*(y-a)/(b-a)
        return P[-1][1]
    return g
def on(F,ids,zf,V,s=1,keep=None):
    """front artwork laid on a curved surface: zf(x,y) = height"""
    o=''
    for pts,cl,fl,st,w in F.shapes(ids):
        if keep:
            if not cl:continue
            g=Polygon(pts).buffer(0).intersection(keep)
            for q in (g.geoms if hasattr(g,'geoms') else [g]):
                if q.geom_type=='Polygon' and q.area>.3:o+=path(pd([V.pr(x,y,zf(x,y)) for x,y in list(q.exterior.coords)[:-1]]),fl or 'none',w*s if st else 0,st or INK)
            continue
        o+=path(pd([V.pr(x,y,zf(x,y)) for x,y in pts],cl),fl if cl and fl else 'none',w*s if st else 0,st or INK)
    return o
def drape(F,ids,zf,at,layer=0,bias=0,keep=None):
    p=Part([],at,('turned30','turned50'),lambda V:on(F,ids,zf,V,keep=keep),bias,layer);return p
def flank(side,L,inside,out,top,bot,ctop,cside,cin=None,hole=None,art=None,F=None,n=44,s=1.6):
    """one long case side with its two lugs, from tip to tip. out/top/bot = functions of y"""
    ys=[-L+2*L*i/n for i in range(n+1)]
    prof=[(y,top(y)) for y in ys]+[(y,bot(y)) for y in ys[::-1]]
    p=prism(prof,side*inside,lambda y:side*out(y),ctop,cside,cin or cside,s,crease=(0,n,n+1,2*n+1),at=(side*(inside+max(out(0),inside))/2,0,(top(0)+bot(0))/2))
    def ex(V):
        o=''
        if art and V.v[2]>.01:o+=on(F,art,lambda x,y:top(y),V)
        if hole and V.v[0]*side>.01:
            y0,z0,r=hole
            for v in(-1,1):o+=path(pd([V.pr(side*out(y0),v*y0+r*cos(2*pi*i/16),z0+r*sin(2*pi*i/16)) for i in range(16)]),INK,.8)
        return o
    p.extra=ex;return p
def solid(layers,side,cap=None,s=1.6,at=None,layer=0,bias=0,bottom=None,views=None,extra=None):
    """[(outline, z)...] with the same number of points; the outline may lie anywhere and may be hollowed"""
    G=[];A=[(clockwise(P),z) for P,z in layers];n=len(A[0][0])
    for (P,z0),(Q,z1) in zip(A,A[1:]):
        for i in range(n):
            j=(i+1)%n;f_=[(*P[i],z0),(*P[j],z0),(*Q[j],z1),(*Q[i],z1)]
            ex,ey=P[j][0]-P[i][0],P[j][1]-P[i][1];N=normal(f_)
            if abs(ex)+abs(ey)<1e-6:continue
            G.append(f_ if N[0]*ey-N[1]*ex>=-1e-9 else f_[::-1])
    gs=[(G,side,s)];T=[(*p,A[-1][1]) for p in A[-1][0]];T=T if normal(T)[2]>0 else T[::-1]
    if cap:gs.append(([T],cap,s))
    B=[(*p,A[0][1]) for p in A[0][0]];B=B if normal(B)[2]<0 else B[::-1]
    gs.append(([B],bottom or side,s))
    P=A[0][0];c=(sum(p[0] for p in P)/n,sum(p[1] for p in P)/n,(A[0][1]+A[-1][1])/2)
    return Part(gs,at or c,views,extra,bias,layer)
def turned_part(angle,prof,z,side,cap,at_xy=(0,0),n=40,s=1.5,ridges=0,rr=None,bias=0,phase=0,lw=.8,ring=0):
    """crown or button from a profile [(distance, radius)...] from the case outwards. n=6 gives a six-sided one"""
    dx,dy=sin(D(angle)),-cos(D(angle));ox,oy=at_xy
    pt=lambda r,q,a:(ox+dx*r-dy*q*cos(a),oy+dy*r+dx*q*cos(a),z+q*sin(a))
    S=[]
    for (r0,q0),(r1,q1) in zip(prof,prof[1:]):
        for i in range(n):
            a,b=2*pi*i/n+phase,2*pi*(i+1)/n+phase;f_=[pt(r0,q0,a),pt(r0,q0,b),pt(r1,q1,b),pt(r1,q1,a)];m=(a+b)/2
            out=(-dy*cos(m)*(r1-r0)+dx*(q0-q1),dx*cos(m)*(r1-r0)+dy*(q0-q1),sin(m)*(r1-r0));N=normal(f_)
            S.append(f_ if dot(N,out)>=0 else f_[::-1])
    r,q=prof[-1];q_=q;C=[pt(r,q,2*pi*i/n+phase) for i in range(n)];C=C if dot(normal(C),(dx,dy,0))>0 else C[::-1]
    def ex(V):
        o='';k=dot((dx,dy,0),V.v)
        if ridges:
            a0,a1,q=rr
            for i in range(ridges):
                a=2*pi*(i+.5)/ridges;nn=(-dy*cos(a),dx*cos(a),sin(a))
                if dot(nn,V.v)>.12:
                    p1,p2=V.pr(*pt(a0+.4,q,a)),V.pr(*pt(a1-.4,q,a))
                    if hypot(p1[0]-p2[0],p1[1]-p2[1])>.8:o+=path(pd([p1,p2],False),s=lw)
                if k>.9:o+=path(pd([V.pr(*pt(a1,q,a)),V.pr(*pt(a1,q*.86,a))],False),s=lw)
        if ring and k>.05:o+=path(pd([V.pr(*pt(r,q_*ring,2*pi*i/36)) for i in range(36)]),'none',.9)
        return o
    return Part([(S,side,s),([C],cap,s)],(ox+dx*(prof[0][0]+r)/2,oy+dy*(prof[0][0]+r)/2,z),None,ex,bias)
class Bracelet(Band):
    """a Band that also shows the link joints on its edge"""
    def __init__(s,*a,joints=(),jc=INK,**k):super().__init__(*a,**k);s.j=joints;s.jc=jc
    def svg(s,V,v):
        o=super().svg(V,v);h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
        if h:
            C=s.C
            for y in s.j:
                for i in range(len(C)-1):
                    (a,p),(b,q)=C[i],C[i+1]
                    if a<=y<b:
                        l=hypot(b-a,q-p);z=p+(q-p)*(y-a)/(b-a);n=((q-p)/l,-(b-a)/l)
                        o+=path(pd([V.pr(h*s.half(y),v*y,z),V.pr(h*s.half(y),v*(y+n[0]*s.t),z+n[1]*s.t)],False),s=1.1,c=s.jc);break
        return o
def dome(R,prof,layer=3):
    """rim of a raised glass in the angled views: only a thin line"""
    def fn(V):
        P=[Polygon([V.pr(x,y,z) for x,y in circle(R+d,72)]) for d,z in prof]
        U=P[0]
        for a,b in zip(P,P[1:]):U=unary_union([U,a.union(b).convex_hull])
        t=[V.pr(x,y,prof[-1][1]) for x,y in circle(R+prof[-1][0],72)]
        return geom(U,'none',.8,'#8b9399')
    p=free(fn,(0,0,prof[-1][1]),('turned30','turned50'),60);p.layer=layer;return p
_x=Front.xml
def _ticks(m):
    """a dashed circle as separate filled ticks, so that the round line ends of the sheet cannot spoil it"""
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[0]));g=lambda k:float(a.get(k,0));da,db=[float(v) for v in re.split('[ ,]+',a['stroke-dasharray'].strip())[:2]]
    r,w=g('r'),g('stroke-width')/2;n=round(2*pi*r/(da+db));h=da/r/2;o=''
    for i in range(n):
        t=(i*(da+db)-g('stroke-dashoffset')+da/2)/r;q=lambda R,u:f"{g('cx')+R*cos(u):.1f} {g('cy')+R*sin(u):.1f}" if n>150 else f"{g('cx')+R*cos(u):.2f} {g('cy')+R*sin(u):.2f}"
        o+=f'M{q(r-w,t)}L{q(r+w,t)}'
    return f'<path d="{o}" fill="none" stroke="{a["stroke"]}" stroke-width="{da:.2f}" stroke-linecap="butt"/>' if n>400 else f'<path d="{o}" fill="none" stroke="{a["stroke"]}" stroke-width="{da:.2f}"/>'
Front.xml=lambda s,w:re.sub(r'<circle[^>]*stroke-dasharray[^>]*>(</circle>)?',_ticks,_x(s,w))
SIDES=('left','right','top','bottom')
GL='#cfe3ee'
def rays(P,extra=()):
    """points of an outline on fixed rays from the centre, so that two similar outlines match"""
    from shapely.geometry import LineString as LS
    g=Polygon(P).exterior;A=sorted(set([i*3 for i in range(120)]+list(extra)));o=[]
    for a in A:
        q=g.intersection(LS([(0,0),(300*sin(D(a)),-300*cos(D(a)))]));q=q.geoms[0] if hasattr(q,'geoms') else q
        o.append((q.x,q.y))
    return o
# ---------------- back drawings ----------------
import subprocess
def back(n,ids,art,opts=''):
    """mirrored front elements plus the hand drawn caseback"""
    subprocess.run([sys.executable,os.path.join(HERE,'kit.py'),'back',str(n),*ids.split()],check=True)
    p=f'{HERE}/{n:03d}/back.svg';s=open(p).read();open(p,'w').write(s.replace('<!-- back of the case goes here, not mirrored -->',art))
def C(r,fill='none',s=1,c=INK,x=100,y=140,more=''):return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"'+(f' stroke="{c}" stroke-width="{s}"' if s else '')+f' {more}/>\n'
def P(d,fill='none',s=1,c=INK,more=''):return f'<path d="{d}" fill="{fill}"'+(f' stroke="{c}" stroke-width="{s}"' if s else '')+f' stroke-linejoin="round" {more}/>\n'
def teeth(r0,r1,n,c=INK,s=.9):
    return P(''.join(f'M{f(100+r0*sin(2*pi*i/n))} {f(140-r0*cos(2*pi*i/n))}L{f(100+r1*sin(2*pi*i/n))} {f(140-r1*cos(2*pi*i/n))}' for i in range(n)),'none',s,c)
def arcbar(r,a,b,w,c):
    p=lambda t:f'{f(100+r*sin(D(t)))} {f(140-r*cos(D(t)))}'
    return P(f'M{p(a)}A{r} {r} 0 {1 if abs(b-a)>180 else 0} {1 if b>a else 0} {p(b)}','none',w,c,'stroke-linecap="round"')
def screw(x,y,r,a,fill=SL,s=1):
    dx,dy=r*.95*cos(D(a)),r*.95*sin(D(a));return C(r,fill,s,x=x,y=y)+P(f'M{f(x-dx)} {f(y-dy)}L{f(x+dx)} {f(y+dy)}','none',1.2)
def plate(half,y1,y2,rise,fill=SL):
    """underside of the end link between the lugs, with a curved inner edge"""
    o=''
    for v in(1,-1):o+=P(f'M{100-half} {f(140+v*y2)}V{f(140+v*y1)}Q100 {f(140+v*(y1+rise))} {100+half} {f(140+v*y1)}V{f(140+v*y2)}Z',fill,1.2)
    return o
def oyster_back(fl,flat_r,n,R,rim):
    """Rolex screw-down back: flat rim, fluted edge, sloped polished zone, flat brushed centre"""
    return C(R,ST,1.4)+C(rim,SL,.9)+C(fl+3.2,SD,1)+teeth(fl,fl+3,n,s=1)+C(fl-.2,SW,1)+C(flat_r,ST,.9)
def pts(F,i):
    """exact points of the largest shape of a front element"""
    return max(F.shapes([i]),key=lambda q:abs(Polygon(q[0]).area) if len(q[0])>3 else 0)[0]
def plin(P):
    """like lin, but with straight pieces"""
    def g(y):
        y=abs(y)
        if y<=P[0][0]:return P[0][1]
        for (a,p),(b,q) in zip(P,P[1:]):
            if a<=y<=b and b>a:return p+(q-p)*(y-a)/(b-a)
        return P[-1][1]
    return g
def bridge(L,out,top,bot,ctop,cside,extra=None,n=40,s=1.7):
    """a case without lugs that runs on into the bracelet: one curved piece from end to end"""
    ys=[-L+2*L*i/n for i in range(n+1)]
    p=prism([(y,top(y)) for y in ys]+[(y,bot(y)) for y in ys[::-1]],lambda y:-out(y),out,ctop,cside,cside,s,at=(0,0,(top(0)+bot(0))/2),crease=(0,n,n+1,2*n+1))
    side_=[]
    for h in(-1,1):
        q=[]
        for a,b in zip(ys,ys[1:]):
            f_=[(h*out(a),a,bot(a)),(h*out(b),b,bot(b)),(h*out(b),b,top(b)),(h*out(a),a,top(a))];q.append(f_ if normal(f_)[0]*h>0 else f_[::-1])
        side_.append((q,cside,s))
    p.g=p.g[:-2]+side_;p.extra=extra;return p
def lines(L,V,s=1,c=INK):
    """thin lines: L = [((x,y,z),(x,y,z), outward direction)]"""
    return ''.join(path(pd([V.pr(*a),V.pr(*b)],False),s=s,c=c) for a,b,d in L if dot(d,V.v)>.05)
def spot(c,r,side,V,slot=None,fill=SL,s=1):
    """round screw or hole on a side face that looks to the left (-1) or right (+1)"""
    if V.v[0]*side<.05:return ''
    o=path(pd([V.pr(c[0],c[1]+r*cos(2*pi*i/20),c[2]+r*sin(2*pi*i/20)) for i in range(20)]),fill,s)
    if slot is not None:o+=path(pd([V.pr(c[0],c[1]+k*r*cos(D(slot)),c[2]+k*r*sin(D(slot))) for k in(-.9,.9)],False),s=1.1)
    return o

# ---------------- extra tools for 71 to 80 ----------------
def strap_curve(s,z,drop=1):
    """strap closed round its pin just past distance s at height z, then bending away gently (same curve as watch 29)"""
    B=[(0,0),(.5,2.7),(2.1,4.6),(5.3,5.4),(8.8,5),(16.1,1.8),(27.6,-5),(39.1,-13.3),(50.8,-23),(66.8,-38),(84,-55)]
    return smooth([(s+a,z+(b if b>0 else b*drop)) for a,b in B])
def edge_x(P):
    """half width of an outline as a function of y, right side"""
    from shapely.geometry import LineString as LS
    g=Polygon(P)
    def fn(y,h=1):
        q=g.intersection(LS([(0,y),(h*200,y)]))
        return 0 if q.is_empty else max(abs(q.bounds[0]),abs(q.bounds[2]))
    T={i/2:fn(i/2) for i in range(-200,201)}
    def out(y):
        a=max(-100,min(99.5,int(y*2//1)/2));k=(y-a)*2;return T[a]*(1-k)+T[a+.5]*k
    return out
def placed(cx,cy,up,k):
    """photo point -> back drawing. up = direction of 12 o'clock on the photo, k = units per pixel"""
    l=hypot(*up);ux,uy=up[0]/l,up[1]/l
    return lambda x,y:(100+((x-cx)*-uy+(y-cy)*ux)*k,140-((x-cx)*ux+(y-cy)*uy)*k)
def poly(q,L,fill,s=1,c=INK,round_=True):
    pp=[q(x,y) for x,y in L]
    if round_:
        n=len(pp);pp=smooth(pp[-1:]+pp+pp[:2],5);pp=pp[5:5+5*n]
    return f'<path d="{pd(pp)}" fill="{fill}" stroke="{c}" stroke-width="{s}" stroke-linejoin="round"/>\n'
def dot_(q,x,y,r,fill,s=.7,c=INK):X,Y=q(x,y);return C(r,fill,s,c,x=X,y=Y)
def scr(q,x,y,r,a,fill='#8f959a'):X,Y=q(x,y);return screw(X,Y,r,a,fill,.8)
def gear(q,x,y,r,fill,n=40,s=.9,c=INK,spokes=0):
    X,Y=q(x,y);P_=[(X+(r if i%2 else r-1.5)*sin(pi*i/n),Y-(r if i%2 else r-1.5)*cos(pi*i/n)) for i in range(2*n)]
    return f'<path d="{pd(P_)}" fill="{fill}" stroke="{c}" stroke-width="{s}" stroke-linejoin="round"/>\n'
def clipped(id_,r,art):return f'<clipPath id="{id_}"><circle cx="100" cy="140" r="{r}"/></clipPath><g clip-path="url(#{id_})">{art}</g>'
def lining(half,y0,y1,out,lin,fold=8,st=None,half2=None):
    """underside of a strap: folded end in the outer leather, then the lining"""
    o='';h2=half2 or half
    for v in(1,-1):
        Y=lambda y:f(140+v*y)
        o+=P(f'M{100-half} {Y(y0)}H{100+half}L{100+h2} {Y(y1)}H{100-h2}Z',lin,1.8)+P(f'M{100-half} {Y(y0)}H{100+half}V{Y(y0+fold)}H{100-half}Z',out,1.6)
        if st:o+=P(f'M{100-half+4.5} {Y(y0+fold+5)}V{Y(y1)}M{100+half-4.5} {Y(y0+fold+5)}V{Y(y1)}','none',1,st,'stroke-dasharray="4 3" stroke-linecap="butt"')
    return o
