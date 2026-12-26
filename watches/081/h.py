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
# ---------------- own additions for 81 to 90 ----------------
TURN=('turned30','turned50')
def strap(d0,zpin,half,thick,fill,edge,lining,F,ids,drop=1.0):
    """leather strap, end closed round the pin at height zpin; same gentle bend as watch 29"""
    o=[(0,-2.6),(.5,.1),(2.1,2),(5.3,2.8),(8.8,2.4),(16.1,-.8),(27.6,-7.6),(39.1,-15.9),(50.8,-25.6),(66.8,-40.6),(80,-54)]
    k=thick/8
    return Band(smooth([(d0+a,zpin+(b*k if b>0 or a<3 else b*drop)+(.0)) for a,b in o]),half,thick,fill,edge,lining,F,ids).parts()
def slab(P,top,bot,ctop,cside,cin,half,s=1.8,wall=None):
    """a case that runs into its lugs without a seam: outline P (may have notches), heights are functions of |y|.
    The walls of the notch are a separate part for the turned views, so the band lies over the far wall and under the near lug"""
    P=clockwise(P);n=len(P);W=[];S=[];E=[];F_=[]   # F_ = walls of the far lugs that look to the right
    for i in range(n):
        a,b=P[i],P[(i+1)%n]
        if hypot(a[0]-b[0],a[1]-b[1])<.05:continue
        f_=[(*a,bot(a[1])),(*b,bot(b[1])),(*b,top(b[1])),(*a,top(a[1]))];ex,ey=b[0]-a[0],b[1]-a[1];N=normal(f_)
        f_=f_ if N[0]*ey-N[1]*ex>=0 else f_[::-1];mx=(a[0]+b[0])/2;my=(a[1]+b[1])/2
        if mx<0 and abs(my)>half and normal(f_)[0]>=-1e-3*sum(abs(c) for q in f_ for c in q):F_.append(f_)
        if abs(mx)<=half+.4:W.append(f_)
        elif abs(ey)<abs(ex)*.8 and abs(my)>60:E.append(f_)
        else:S.append(f_)
    T=[(*p,top(p[1])) for p in P];T=T if normal(T)[2]>0 else T[::-1]
    z=(top(0)+bot(0))/2;wl=wall or cin
    a=Part([(W+F_,wl,s)],(0,0,z),TURN,None,-40)
    b=Part([([q for q in S+E if q not in F_],cside,s),([T],ctop,s)],(0,0,z),TURN,None,40)
    c=Part([(W,wl,s),(S,cside,s),(E,ctop,s)],(0,0,z),SIDES,None,5)
    return [a,b,c]
def lining(half,d0,fold,lin,stitch=None):
    """underside of the strap in the back view: lining, with the outer leather folded round the pin"""
    o=''
    for v in(1,-1):
        y0,y1=140+v*(d0+fold),140+v*150
        o+=P(f'M{100-half} {f(y0)}V{f(y1)}H{100+half}V{f(y0)}Z',lin,1)
        if stitch:o+=P(f'M{100-half+5} {f(y0+v*4)}V{f(y1)}M{100+half-5} {f(y0+v*4)}V{f(y1)}','none',1.1,stitch,'stroke-dasharray="3.5 2.4"')
    return o
def ncirc(F,first,z,layer_top=None):return flat(F,(first,len(F.kids)-1),z)
def poly(n,r,rot=0):return 'M'+'L'.join(f'{f(100+r*sin(2*pi*(i+rot)/n))} {f(140-r*cos(2*pi*(i+rot)/n))}' for i in range(n))+'Z'
def bar(x,y,w,h=2.4,c=SD):return f'<rect x="{f(x-w/2)}" y="{f(y-h/2)}" width="{f(w)}" height="{h}" rx="{h/2}" fill="{c}"/>\n'
def pinhole(y,z,x,side,r=2):
    def fn(V):return ''.join(spot((side*x,v*y,z),r,side,V,fill=INK,s=.6) for v in(-1,1))
    p=free(fn,(side*x,0,z),None,60);return p
def gear(x,y,r,n,fill,ring=None,s=.9):
    o=P('M'+'L'.join(f'{f(x+(r+(1.3 if i%2 else 0))*sin(pi*i/n))} {f(y-(r+(1.3 if i%2 else 0))*cos(pi*i/n))}' for i in range(2*n))+'Z',fill,s)
    return o+(C(ring,'none',.8,x=x,y=y) if ring else '')
def jewel(x,y,r=2.2,rim='#d9b04a'):return C(r+1.2,rim,.8,x=x,y=y)+C(r,'#b3264a',.6,x=x,y=y)
def fl(F,ids,z,o=0):
    """flat artwork with a fixed drawing order: higher o = drawn later"""
    p=flat(F,ids,z);p.bias=300+100*o;return p
def glass_(R,prof,fill='#d9e6ec'):
    """raised glass in the turned views, drawn under the dial art: only the part that sticks out past the ring stays visible"""
    def fn(V):
        P_=[Polygon([V.pr(x,y,z) for x,y in circle(R+d,72)]) for d,z in prof];U=P_[0]
        for a,b in zip(P_,P_[1:]):U=unary_union([U,a.union(b).convex_hull])
        return geom(U,fill,1.1)
    p=free(fn,(0,0,prof[-1][1]),TURN,120);p.layer=1;return p
def crown2(*a,front=44,**k):
    """crown for a case drawn with slab(): two copies with their own drawing order"""
    p=turned_part(*a,bias=front,**k);p.views=TURN;q=turned_part(*a,bias=-3,**k);q.views=SIDES;return [p,q]
