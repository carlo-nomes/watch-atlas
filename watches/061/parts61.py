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
        if k>.05:o+=path(pd([V.pr(*q0) for q0 in C]),cap,s)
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
    if not ids:
        open(f'{HERE}/{n:03d}/back.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280">{art}</svg>');return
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
# ---------------- extra for watches 61 to 70 ----------------
def flank2(side,L,inside,out,top,bot,ctop,cside,cin=None,n=44,s=1.6,extra=None,crease=None,bias=0):
    """like flank, but the inner edge may also be a function of y"""
    I=inside if callable(inside) else (lambda y:inside)
    ys=[-L+2*L*i/n for i in range(n+1)]
    prof=[(y,top(y)) for y in ys]+[(y,bot(y)) for y in ys[::-1]]
    p=prism(prof,lambda y:side*I(y),lambda y:side*max(out(y),I(y)+.1),ctop,cside,cin or cside,s,crease=crease or (0,n,n+1,2*n+1),at=(side*(I(0)+max(out(0),I(0)))/2,0,(top(0)+bot(0))/2),bias=bias)
    # side faces that follow the curve
    for sg,fn,col in((1,lambda y:side*max(out(y),I(y)+.1),cside),(-1,lambda y:side*I(y),cin or cside)):
        q=[]
        for a,b in zip(ys,ys[1:]):
            f_=[(fn(a),a,bot(a)),(fn(b),b,bot(b)),(fn(b),b,top(b)),(fn(a),a,top(a))];q.append(f_ if normal(f_)[0]*side*sg>0 else f_[::-1])
        if sg==1:p.g[-2]=(q,col,s)
        else:p.g[-1]=(q,col,s)
    p.extra=extra;return p
def ring(cx,cy,layers,side,cap,s=1.4,layer=1,bias=0,n=48,extra=None,views=None):
    """round part anywhere on the watch: layers [(radius,z)...]"""
    return solid([(circle(r,n,cx,cy),z) for r,z in layers],side,cap,s,at=(cx,cy,(layers[0][1]+layers[-1][1])/2),layer=layer,bias=bias,extra=extra,views=views)
def compound(F,ids,zf,V,s=1):
    """front artwork laid on a curved surface; keeps the holes in numerals"""
    import svgelements as E
    a=' '.join(f'{k}="{v}"' for k,v in F.attrs.items());b=''.join(ET.tostring(F.kids[i],encoding='unicode') for i in ids);o=''
    T=E.SVG.parse(io.StringIO(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" width="200" height="280" {a}>{b}</svg>'),reify=False)
    hx=lambda c:None if c is None or c.value is None else c.hex[:7]
    for e in T.elements():
        if isinstance(e,(E.Text,E.SVG,E.Group)) or not isinstance(e,E.Shape):continue
        M=e.transform;kk=abs(float(M.a)*float(M.d)-float(M.b)*float(M.c))**.5;P=abs(E.Path(e));d=''
        for sp in P.as_subpaths():
            sp=E.Path(sp);pts=[];cl=any(isinstance(g,E.Close) for g in sp) or not isinstance(e,E.Path)
            for g in sp:
                if isinstance(g,E.Move):
                    if g.end is not None:pts.append((g.end.x,g.end.y))
                    continue
                n=max(2,min(12,int(ceil(g.length(error=1e-2)/4))+1))
                for k in range(1,n):q=g.point(k/(n-1));pts.append((q.x,q.y))
            if len(pts)>1:d+=pd([V.pr(x-100,y-140,zf(x-100,y-140)) for x,y in pts],cl)
        w=float(re.sub('[^0-9.]','',str(e.values.get('stroke-width') or 1)) or 1)*kk
        if d:o+=path(d,hx(e.fill) or 'none',w*s if hx(e.stroke) else 0,hx(e.stroke) or INK)
    return o
def laid(F,ids,zf,at,layer=2,bias=0):
    p=Part([],at,('turned30','turned50'),lambda V:compound(F,ids,zf,V),bias,layer);return p
def pol(r,a,cx=100,cy=140):return cx+r*sin(D(a)),cy-r*cos(D(a))
def bars_(L,c,w=2.4):
    """plain bars: [(x1,x2,y)...]"""
    return ''.join(P(f'M{f(a)} {f(y)}H{f(b)}','none',w,c,'stroke-linecap="round"') for a,b,y in L)
def info(n,**k):
    json.dump(k,open(f'{HERE}/{n:03d}/views.json','w'),ensure_ascii=False,indent=1)

_fi=Front.__init__
def _init(s,file):
    _fi(s,file);s.attrs.setdefault('stroke-linecap','butt');s.attrs.setdefault('stroke-linejoin','miter')
Front.__init__=_init

def _init2(s,file,_a=_init):
    _a(s,file)
    def walk(e,has):
        has=has or 'stroke-linecap' in e.attrib
        if not has and e.tag==NS+'path' and e.get('stroke') and e.get('fill')=='none':e.set('stroke-linecap','butt')
        for c in e:walk(c,has)
    for k in s.kids:walk(k,False)
Front.__init__=_init2
def _bars(e):
    """thick straight strokes as filled bars, so that every program draws them with square ends"""
    d=e.get('d') or '';w=float(e.get('stroke-width') or 1)
    if e.tag!=NS+'path' or e.get('fill')!='none' or not e.get('stroke') or w<1.8 or e.get('stroke-linecap')=='round':return
    S=re.findall(r'M(-?[\d.]+) (-?[\d.]+)L(-?[\d.]+) (-?[\d.]+)',d)
    if not S or ''.join('M%s %sL%s %s'%s for s in S)!=d:return
    o=''
    for s in S:
        a,b,c,k=map(float,s);l=hypot(c-a,k-b) or 1;x,y=-(k-b)/l*w/2,(c-a)/l*w/2
        o+=f'M{a+x:.2f} {b+y:.2f}L{c+x:.2f} {k+y:.2f}L{c-x:.2f} {k-y:.2f}L{a-x:.2f} {b-y:.2f}Z'
    e.set('d',o);e.set('fill',e.get('stroke'))
    for q in('stroke','stroke-width','stroke-linecap'):e.attrib.pop(q,None)
_i3=Front.__init__
def _init3(s,file):
    _i3(s,file)
    for k in s.kids:
        for e in k.iter():_bars(e)
Front.__init__=_init3
