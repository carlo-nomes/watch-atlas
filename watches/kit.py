"""View kit. One small 3D model per watch; every view is worked out from it.
Coordinates (same units as the front drawing, but measured from the dial centre):
  x to the right (3 o'clock +), y DOWN (6 o'clock +), z = height above the back of the case, towards the viewer.
Angles in degrees like a clock hand: 0 = 12, 90 = 3, 180 = 6, 270 = 9.
See 029/model.py for a full example and VIEWS.md for how to work."""
import os,re,sys,io,json
from math import sin,cos,radians,hypot,pi,ceil
from shapely.geometry import Polygon,MultiPolygon,LineString
from shapely.ops import unary_union
import xml.etree.ElementTree as ET
HERE=os.path.dirname(os.path.abspath(__file__));INK='#15171c';END=124
D=radians;f=lambda v:('%.2f'%v).rstrip('0').rstrip('.') if abs(v)>.004 else '0'
# ---------------- views ----------------
class View:
    """pr = 3D point -> page, v = direction towards the viewer"""
    def __init__(s,name,pr,v,t=None):s.name,s.pr,s.v,s.t=name,pr,v,t
    def m(s,z):  # affine matrix for flat artwork at height z (front and angled views only)
        c,k=cos(D(s.t)),sin(D(s.t));return f'matrix({f(c)} 0 0 1 {f(-z*k)} 0)'
def turned(t):
    c,k=cos(D(t)),sin(D(t));return View(f'turned{t}',lambda x,y,z:(x*c-z*k,y),(k,0,c),t)
VIEWS={'right':View('right',lambda x,y,z:(-z,y),(1,0,0)),'left':View('left',lambda x,y,z:(z,y),(-1,0,0)),
 'top':View('top',lambda x,y,z:(x,z),(0,-1,0)),'bottom':View('bottom',lambda x,y,z:(x,-z),(0,1,0)),'turned30':turned(30),'turned50':turned(50)}
# ---------------- drawing ----------------
def f1(v):
    v=('%.1f'%v).rstrip('0').rstrip('.');return '0' if v=='-0' else v
def pd(P,close=True):
    o=[]
    for x,y in P:
        q=f'{f1(x)} {f1(y)}'
        if not o or o[-1]!=q:o.append(q)
    return 'M'+'L'.join(o)+('Z' if close else '')
def path(d,fill='none',s=1.7,c=INK):return f'<path d="{d}" fill="{fill}"'+(f' stroke="{c}" stroke-width="{s}"' if s else '')+'/>'
def geom(g,fill,s,c=INK):
    if g.is_empty:return ''
    g=g.simplify(.04)
    G=[p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>.05]
    d=''.join(pd(list(p.exterior.coords)[:-1])+''.join(pd(list(r.coords)[:-1]) for r in p.interiors if Polygon(r).area>.4) for p in G)
    return path(d,fill,s,c).replace('/>',' fill-rule="evenodd"/>') if d else ''
def sub(a,b):return tuple(p-q for p,q in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def dot(a,b):return sum(p*q for p,q in zip(a,b))
def normal(F):
    n=[0,0,0]
    for a,b in zip(F,F[1:]+F[:1]):
        k=cross(a,b);n=[p+q for p,q in zip(n,k)]
    return n
def merge(faces,V):
    P=[]
    for F in faces:
        q=Polygon([V.pr(*p) for p in F])
        if not q.is_valid:q=q.buffer(0)
        if q.area>.001:P.append(q.buffer(.02))
    return unary_union(P) if P else Polygon()
class Part:
    """groups: [(faces, fill, stroke width)]; faces have OUTWARD normals. views=None: drawn in every view."""
    def __init__(s,groups,at,views=None,extra=None,bias=0,layer=0):s.g,s.at,s.views,s.extra,s.bias,s.layer=groups,at,views,extra,bias,layer
    def key(s,V):return (s.layer if V.v[2]>.01 else 0,dot(s.at,V.v)+s.bias)
    def svg(s,V):
        o='';L=[]
        for faces,fill,w in s.g:
            vis=[F for F in faces if dot(normal(F),V.v)>1e-6*max(1,sum(abs(c) for p in F for c in p))]
            if vis:L.append((max(sum(dot(p,V.v) for p in F)/len(F) for F in vis),merge(vis,V),fill,w))
        for _,g,fill,w in sorted(L,key=lambda t:t[0]):o+=geom(g,fill,w)
        return o+(s.extra(V) if s.extra else '')
# ---------------- outlines (lists of (x,y), clockwise on the page) ----------------
def circle(r,n=96,cx=0,cy=0):return [(cx+r*sin(2*pi*i/n),cy-r*cos(2*pi*i/n)) for i in range(n)]
def ellipse(rx,ry,n=96):return [(rx*sin(2*pi*i/n),-ry*cos(2*pi*i/n)) for i in range(n)]
def smooth(P,n=6):
    """curve through the points"""
    Q=[P[0]]+list(P)+[P[-1]];o=[]
    for a,b,c,d in zip(Q,Q[1:],Q[2:],Q[3:]):
        for k in range(n):
            t=k/n;o.append(tuple(.5*(2*b[i]+(c[i]-a[i])*t+(2*a[i]-5*b[i]+4*c[i]-d[i])*t*t+(3*b[i]-a[i]-3*c[i]+d[i])*t**3) for i in range(len(b))))
    return o+[P[-1]]
def clockwise(P):
    a=sum(x1*y2-x2*y1 for (x1,y1),(x2,y2) in zip(P,P[1:]+P[:1]));return list(P) if a>0 else list(P)[::-1]
def grow(P,d):
    """outline moved outwards by d (inwards if negative), same number of points where possible"""
    g=Polygon(P).buffer(d,join_style=2);g=max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') else g
    return resample(list(g.exterior.coords)[:-1],len(P))
def resample(P,n):
    """n points at equal distances, starting at the top"""
    P=clockwise(P);k=min(range(len(P)),key=lambda i:(P[i][1],abs(P[i][0])));P=P[k:]+P[:k];L=LineString(P+[P[0]]);return [L.interpolate(i/n,normalized=True).coords[0] for i in range(n)]
# ---------------- solids ----------------
def loft(A,z0,B,z1,side,cap=None,s=1.7,lines=(),knurl=0,line='#15171c',at=None,views=None,bias=0,bottom=None,layer=0):
    """body between outline A at height z0 and outline B at z1 (z1>z0). side/cap = fills. A and B may differ in size (sloped edge).
    lines = heights of fine lines around the side; knurl = number of grooves around it"""
    n=max(len(A),len(B));A=clockwise(A);B=clockwise(B)
    if len(A)!=len(B):A,B=resample(A,n),resample(B,n)
    S=[[(*A[i],z0),(*A[(i+1)%n],z0),(*B[(i+1)%n],z1),(*B[i],z1)] for i in range(n)]
    c=(0,0,(z0+z1)/2)
    # outward: the side faces must point away from the axis
    S=[F if dot(normal(F),(sum(p[0] for p in F),sum(p[1] for p in F),0))>=0 else F[::-1] for F in S]
    G=[(S,side,s)]
    top=[(*p,z1) for p in B];top=top if normal(top)[2]>0 else top[::-1]
    if cap:G.append(([top],cap,s))
    bot=[(*p,z0) for p in A];bot=bot if normal(bot)[2]<0 else bot[::-1]
    if bottom:G.append(([bot],bottom,s))
    def ex(V):
        o=''
        mid=lambda i,k:(A[i][0]+(B[i][0]-A[i][0])*k,A[i][1]+(B[i][1]-A[i][1])*k)
        vis=[dot(normal(F),V.v)>1e-6 for F in S]
        for z in lines:
            k=(z-z0)/(z1-z0);run=[]
            for i in list(range(n))*2:
                if vis[i]:
                    if not run:run=[V.pr(*mid(i,k),z)]
                    run.append(V.pr(*mid((i+1)%n,k),z))
                elif run:
                    if len(run)>2:o+=path(pd(run,False),s=.9,c=line)
                    run=[]
        if knurl:
            RA,RB=resample(A,knurl),resample(B,knurl)
            for i in range(knurl):
                a,b=RA[i],RB[i];h=RA[(i+1)%knurl];g=RA[i-1];t=(h[0]-g[0],h[1]-g[1]);nx=(-t[1]*-1,t[0]*-1)
                if nx[0]*V.v[0]+nx[1]*V.v[1]>.02*hypot(*nx):o+=path(pd([V.pr(*a,z0+.4),V.pr(*b,z1-.4)],False),s=.9,c=line)
        return o
    return Part(G,at or c,views,ex if lines or knurl else None,bias,layer)
def body(outline,profile,side,cap=None,s=1.7,line='#15171c',lines=(),knurl=0,layer=0,views=None,bias=0,bottom=None,at=None):
    """case part with a shaped edge, drawn as ONE smooth piece without lines between the steps.
    profile = [(offset, z), ...] from the lowest to the highest point; offset = how far the edge lies outside (+) or inside (-) the outline.
    Give the ring, glass and everything else that lies ABOVE the lugs layer=1, so that it is drawn over them in the angled views"""
    n=len(outline);L=[(clockwise(outline) if abs(d)<.01 else grow(outline,d),z) for d,z in profile]
    if any(len(a)!=n for a,_ in L) or any(abs(d)>=.01 for d,_ in profile):L=[(resample(a,n),z) for a,z in L]
    P=[loft(a,z0,b,z1,side,s=s) for (a,z0),(b,z1) in zip(L,L[1:])]
    G=[([F for p in P for F in p.g[0][0]],side,s)]
    top=[(*p,L[-1][1]) for p in L[-1][0]];top=top if normal(top)[2]>0 else top[::-1]
    if cap:G.append(([top],cap,s))
    bot=[(*p,L[0][1]) for p in L[0][0]];bot=bot if normal(bot)[2]<0 else bot[::-1]
    if bottom:G.append(([bot],bottom,s))
    ex=None
    if lines or knurl:
        z0,z1=profile[0][1],profile[-1][1];Q=[loft(a,za,b,zb,side,s=s,lines=[z for z in lines if za<z<=zb-.001 or (z==zb)],knurl=knurl if (zb-za)>=.5*(z1-z0) or len(L)==2 else 0,line=line) for (a,za),(b,zb) in zip(L,L[1:])]
        ex=lambda V:''.join(q.extra(V) for q in Q if q.extra)
    return Part(G,at or (0,0,(profile[0][1]+profile[-1][1])/2),views,ex,bias,layer)
def prism(profile,x0,x1,top,outer,inner=None,s=1.5,at=None,views=None,bias=0,crease=()):
    """a lug or similar: side profile [(y,z)...] running from x0 (inside) to x1 (outside). x0 and x1 may be functions of y.
    top/outer/inner = fills. crease = indexes in the profile where a new face begins, so an edge line is drawn there"""
    X0=x0 if callable(x0) else (lambda y:x0);X1=x1 if callable(x1) else (lambda y:x1);n=len(profile)
    I=[(X0(y),y,z) for y,z in profile];O=[(X1(y),y,z) for y,z in profile];sg=1 if O[0][0]>I[0][0] else -1
    c=tuple(sum(p[k] for p in I+O)/(2*n) for k in range(3))
    fo=O if normal(O)[0]*sg>0 else O[::-1];fi=I if normal(I)[0]*sg<0 else I[::-1]
    a=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(profile,profile[1:]+profile[:1]))
    cuts=sorted(set(crease))or[0];run=[]
    for i in range(n):
        j=(i+1)%n;F=[I[i],O[i],O[j],I[j]];d=(profile[j][0]-profile[i][0],profile[j][1]-profile[i][1]);nn=(0,d[1],-d[0]) if a>0 else (0,-d[1],d[0])
        run.append(F if dot(normal(F),nn)>=0 else F[::-1])
    if len(cuts)==1:G=[(run,top,s)]
    else:
        G=[];
        for k,b in enumerate(cuts):
            e=cuts[(k+1)%len(cuts)];idx=range(b,e) if e>b else list(range(b,n))+list(range(0,e));G.append(([run[i] for i in idx],top,s))
    return Part(G+[([fo],outer,s),([fi],inner or outer,s)],at or c,views,None,bias)
def lugs(profile,inside,outside,top,outer,inner=None,s=1.5,**k):
    """four lugs. profile [(distance from centre, z)...] for the lug at the bottom; inside/outside = x (numbers or functions of the distance)"""
    o=[]
    for h in(-1,1):
        for v in(-1,1):
            fx=lambda q,h=h:(lambda y:h*(q(abs(y)) if callable(q) else q))
            o.append(prism([(v*d,z) for d,z in profile],fx(inside),fx(outside),top,outer,inner,s,**k))
    return o
def rod(angle,r0,r1,radius,z,side,cap,ridges=0,s=1.5,cap_ring=0,views=None,at_xy=None,bias=0):
    """crown, round button or valve: a cylinder that sticks out of the case at this clock angle, from distance r0 to r1.
    at_xy=(x,y): start there instead of on the line through the centre"""
    dx,dy=sin(D(angle)),-cos(D(angle));ox,oy=at_xy or (0,0);n=48
    ring=lambda r,q:[(ox+dx*r+(-dy)*q*cos(2*pi*i/n),oy+dy*r+dx*q*cos(2*pi*i/n),z+q*sin(2*pi*i/n)) for i in range(n)]
    A,B=ring(r0,radius),ring(r1,radius);ax=(dx,dy,0)
    S=[];mid=tuple(sum(p[k] for p in A)/n for k in range(3))
    for i in range(n):
        j=(i+1)%n;F=[A[i],A[j],B[j],B[i]];S.append(F if dot(normal(F),sub(A[i],mid))>=0 else F[::-1])
    C=B if dot(normal(B),ax)>0 else B[::-1];E=A if dot(normal(A),ax)<0 else A[::-1]
    def ex(V):
        o='';k=dot(ax,V.v)
        if ridges:
            for i in range(ridges):
                a=2*pi*(i+.5)/ridges;e=lambda r:(ox+dx*r+(-dy)*radius*cos(a),oy+dy*r+dx*radius*cos(a),z+radius*sin(a))
                out=sub(e(r0),mid)
                if dot(out,V.v)>.12*radius:
                    p,q=V.pr(*e(r0+.4)),V.pr(*e(r1-.5))
                    if hypot(p[0]-q[0],p[1]-q[1])>.8:o+=path(pd([p,q],False),s=.8)
            if k>.9:
                for i in range(ridges):
                    a=2*pi*(i+.5)/ridges;w=lambda q:V.pr(ox+dx*r1+(-dy)*q*cos(a),oy+dy*r1+dx*q*cos(a),z+q*sin(a));o+=path(pd([w(radius),w(radius*.82)],False),s=.8)
        if cap_ring and k>.05:o+=path(pd([V.pr(*p) for p in ring(r1,radius*cap_ring)]),cap,1)
        return o
    return Part([(S,side,s),([C],cap,s),([E],side,s)],(ox+dx*(r0+r1)/2,oy+dy*(r0+r1)/2,z),views,ex,bias)
def block(angle,r0,r1,width,z0,z1,side,cap,s=1.4,views=None,at_xy=None,bias=0):
    """rectangular button or guard at this clock angle: from distance r0 to r1, width along the case edge, from height z0 to z1"""
    dx,dy=sin(D(angle)),-cos(D(angle));ox,oy=at_xy or (0,0);w=width/2
    P=lambda r,q,z:(ox+dx*r-dy*q,oy+dy*r+dx*q,z);c=(ox+dx*(r0+r1)/2,oy+dy*(r0+r1)/2,(z0+z1)/2)
    F=[[P(r1,-w,z0),P(r1,w,z0),P(r1,w,z1),P(r1,-w,z1)],[P(r0,-w,z0),P(r0,w,z0),P(r0,w,z1),P(r0,-w,z1)],[P(r0,-w,z1),P(r1,-w,z1),P(r1,w,z1),P(r0,w,z1)],[P(r0,-w,z0),P(r1,-w,z0),P(r1,w,z0),P(r0,w,z0)],[P(r0,-w,z0),P(r1,-w,z0),P(r1,-w,z1),P(r0,-w,z1)],[P(r0,w,z0),P(r1,w,z0),P(r1,w,z1),P(r0,w,z1)]]
    G=[]
    for i,q in enumerate(F):
        m=tuple(sum(p[k] for p in q)/4 for k in range(3));q=q if dot(normal(q),sub(m,c))>0 else q[::-1];G.append(([q],cap if i==0 else side,s))
    return Part(G,c,views,None,bias)
# ---------------- the front drawing, taken apart ----------------
NS='{http://www.w3.org/2000/svg}';ET.register_namespace('','http://www.w3.org/2000/svg')
class Front:
    """front = Front('029/front.svg'); its top-level elements are numbered (python3 kit.py list 29)"""
    def __init__(s,file):
        s.root=ET.parse(os.path.join(HERE,file)).getroot();s.kids=[k for k in s.root if k.tag!=NS+'title'];s.uid=re.sub(r'\W','',file.split('/')[0])
        s.attrs={k:v for k,v in s.root.attrib.items() if k in('font-family','text-anchor','font-weight','stroke-linejoin','stroke-linecap','fill','stroke','stroke-width')}
    def xml(s,which):
        """elements as text, centred. which = list of numbers, or (first, last)"""
        ids=list(range(which[0],which[1]+1)) if isinstance(which,tuple) else which
        a=' '.join(f'{k}="{v}"' for k,v in s.attrs.items());b=''.join(re.sub(r' xmlns(:\w+)?="[^"]*"','',ET.tostring(s.kids[i],encoding='unicode')) for i in ids)
        return f'<g transform="translate(-100 -140)" {a}>{b}</g>'
    def shapes(s,which):
        """the same elements as lists of points, centred: [(points, closed, fill, stroke, width)]"""
        import svgelements as E
        ids=list(range(which[0],which[1]+1)) if isinstance(which,tuple) else which
        a=' '.join(f'{k}="{v}"' for k,v in s.attrs.items());b=''.join(ET.tostring(s.kids[i],encoding='unicode') for i in ids)
        T=E.SVG.parse(io.StringIO(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" width="200" height="280" {a}>{b}</svg>'),reify=False);o=[]
        for e in T.elements():
            if isinstance(e,(E.Text,E.SVG,E.Group)) or not isinstance(e,E.Shape):continue
            P=E.Path(e);M=P.transform;M=e.transform;kk=abs(float(M.a)*float(M.d)-float(M.b)*float(M.c))**.5;P=abs(P)
            for sp in P.as_subpaths():
                sp=E.Path(sp);pts=[]
                for g in sp:
                    if isinstance(g,E.Move):
                        if g.end is not None:pts.append((g.end.x,g.end.y))
                        continue
                    L=max(5,min(24,int(ceil(g.length(error=1e-2)/3.5))+1)) if not isinstance(g,(E.Line,E.Close)) else max(2,int(ceil(abs((g.end or g.start)-g.start)/4))+1)
                    for k in range(1,L):q=g.point(k/(L-1));pts.append((q.x,q.y))
                cl=any(isinstance(g,E.Close) for g in sp) or isinstance(e,(E.Rect,E.Circle,E.Ellipse,E.Polygon))
                hx=lambda c:None if c is None or c.value is None else c.hex[:7]
                if len(pts)>1:o.append(([(x-100,y-140) for x,y in pts],cl,hx(e.fill),hx(e.stroke),float(re.sub('[^0-9.]','',str(e.values.get('stroke-width') or 1)) or 1)*kk))
        return o
    def outline(s,i,n=96):
        """points of the largest shape in element i, for loft()"""
        S=s.shapes([i]);return resample(max(S,key=lambda q:abs(Polygon(q[0]).area) if len(q[0])>3 else 0)[0],n)
# ---------------- band ----------------
class Band:
    """curve = outer face [(distance from centre, z)...], starting at the end that is fixed to the case. thick = thickness.
    half width = number or function of the distance. pattern = band elements of the front drawing (a Front and element numbers)."""
    def __init__(s,curve,half,thick,fill,edge,lining=None,front=None,pattern=None,s_=1.6,end=END,close=True):
        C=[p for p in curve];s.C=[p for p in C if p[0]<=end+.01]
        if s.C[-1][0]<end-.5:
            for a,b in zip(C,C[1:]):
                if a[0]<=end<=b[0]:s.C.append((end,a[1]+(b[1]-a[1])*(end-a[0])/(b[0]-a[0])));break
        s.half=half if callable(half) else (lambda y:half);s.t,s.fill,s.edge,s.lin,s.w,s.end=thick,fill,edge,lining,s_,end
        s.sh=front.shapes(pattern) if front and pattern else [];N=[]
        for i,(y,z) in enumerate(s.C):
            a=s.C[max(0,i-1)];b=s.C[min(len(s.C)-1,i+1)];dy,dz=b[0]-a[0],b[1]-a[1];l=hypot(dy,dz) or 1;N.append((dz/l,-dy/l))
        k=max(range(len(s.C)),key=lambda i:s.C[i][1]) if close else 0
        s.k=k;s.IN=lambda cut=0:[(y+n[0]*(s.t-cut),z+n[1]*(s.t-cut)) for (y,z),n in list(zip(s.C,N))[k:]]
    def z(s,y):
        y=abs(y);C=s.C
        if y<=C[0][0]:return C[0][1]
        for (a,p),(b,q) in zip(C,C[1:]):
            if a<=y<=b and b>a:return p+(q-p)*(y-a)/(b-a)
        return C[-1][1]
    def parts(s,views=None):return [Part([],(0,v*(s.C[0][0]+s.end)/2,s.z((s.C[0][0]+s.end)/2)),views,lambda V,v=v:s.svg(V,v)) for v in(-1,1)]
    def svg(s,V,v):
        o='';P=lambda h,L:[V.pr(h*s.half(y),v*y,z) for y,z in L]
        h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
        if h:
            o+=path(pd(P(h,s.C)+P(h,s.IN())[::-1]),s.edge,s.w)
            if s.lin:o+=path(pd(P(h,s.IN(1.7))+P(h,s.IN())[::-1]),s.lin,.7)
        CC=s.C[s.k:] if abs(V.v[1])>.5 else s.C
        face=P(-1,CC)+P(1,CC)[::-1];g=Polygon(face)
        if not g.is_valid:g=g.buffer(0)
        seen=V.v[2]>.01 or V.v[1]*v>.5
        if seen and g.area>6:
            i=f'b{abs(hash((V.name,v,s.C[-1])))%99999}';d=pd(face)
            if V.v[1]*v>.5: # from 12 or 6 only the part that bends away is seen
                o+=geom(g,s.fill,s.w)
            else:o+=path(d,s.fill,s.w)
            o+=f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">'
            for pts,cl,fl,st,w in s.sh:
                ys=[y for _,y in pts]
                if max(ys)*v<=0 or min(abs(y) for y in ys)>s.end:continue
                o+=path(pd([V.pr(x,y,s.z(y)) for x,y in pts],cl),fl if cl and fl else 'none',w*.9 if st else 0,st or INK)
            o+='</g>'+(path(d,'none',s.w))
        return o
DEFS={}
def flat(front,which,z,views=('turned30','turned50')):
    """flat artwork (ring print, dial, hands) at height z, for the angled views"""
    xs=front.xml(which)
    k='d'+front.uid+'_'+re.sub(r'\W+','_',str(which)).strip('_');DEFS[k]=xs
    return Part([],(0,0,z),views,lambda V:f'<use href="#{k}" transform="{V.m(z)}" stroke-linecap="butt" stroke-linejoin="miter"/>',bias=z,layer=2)
def free(fn,at,views=None,bias=0):
    """anything else: fn(V) returns svg; use V.pr(x,y,z)"""
    return Part([],at,views,fn,bias)
def one_path(m):
    d=re.findall(r' d="([^"]*)"',m[0]);return re.sub(r' d="[^"]*"',lambda _:f' d="{"".join(d)}"',re.match(r'<path [^>]*/>',m[0])[0],count=1)
def render(parts,V):
    o='<g stroke-linejoin="round" stroke-linecap="round">'+''.join(p.svg(V) for p in sorted([p for p in parts if not p.views or V.name in p.views],key=lambda p:p.key(V)))+'</g>'
    return re.sub(r'<path d="[^"]*" (fill="none"[^>]*)/>(?:<path d="[^"]*" \1/>)+',one_path,o)      # neighbouring lines with the same look become one path: same picture, smaller file
# ---------------- sheet ----------------
def inner_svg(file):
    r=ET.parse(os.path.join(HERE,file)).getroot();a=' '.join(f'{k}="{v}"' for k,v in r.attrib.items() if k!='viewBox' and not k.startswith('{') and k not in('width','height'))
    return f'<g transform="translate(-100 -140)" {a}>'+''.join(re.sub(r' xmlns(:\w+)?="[^"]*"','',ET.tostring(k,encoding='unicode')) for k in r if k.tag!=NS+'title')+'</g>'
def sheet(n,parts,label='Bottom'):
    d=f'{n:03d}';W,H=660,868;FX,FY=236,244;o=''
    g=lambda x,y,b:f'<g transform="translate({x} {y})">{b}</g>'
    L=lambda x,y,t:f'<text x="{x}" y="{y}" font-family="Arial,Helvetica,sans-serif" font-size="19" font-weight="700" fill="{INK}" text-anchor="middle">{t}</text>'
    clip=f'<clipPath id="cut{d}"><rect x="-100" y="-{END}" width="200" height="{2*END}"/></clipPath>'
    cut=lambda b:f'<g clip-path="url(#cut{d})">{b}</g>'
    o+=g(FX,FY,cut(f'<use href="#front{d}"/>'))+g(FX+318,FY,cut(inner_svg(f'{d}/back.svg')))
    o+=g(FX-168,FY,render(parts,VIEWS['left']))+g(FX+166,FY,render(parts,VIEWS['right']))
    o+=g(FX,52,render(parts,VIEWS['top']))+g(FX,470,render(parts,VIEWS['bottom']))
    o+=g(178,694,render(parts,VIEWS['turned30']))+g(486,694,render(parts,VIEWS['turned50']))
    y=FY+148;o+=L(FX-168,y,'Left')+L(FX,y,'Front')+L(FX+166,y,'Right')+L(FX+318,y,'Back')+L(FX-160,58,'Top')+L(FX-160,476,'Bottom')+L(178,846,'Turned 30°')+L(486,846,'Turned 50°')
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><defs><g id="front{d}">{inner_svg(f'{d}/front.svg')}</g>{"".join(f'<g id="{k}">{v}</g>' for k,v in DEFS.items())}</defs>{clip}<rect width="{W}" height="{H}" fill="#fff"/>{o}</svg>'
    open(f'{HERE}/{d}/sheet.svg','w').write(svg)
    import cairosvg;cairosvg.svg2png(bytestring=svg.encode(),write_to=f'{HERE}/{d}/sheet.png',output_width=1500)
    b=len(svg.encode());print(f'{n}: sheet.svg {b//1024} KB'+('  TOO BIG, keep under 200: look for fine patterns, dense scales or many small links' if b>200*1024 else ''))
if __name__=='__main__':
    if sys.argv[1]=='back':
        # python3 kit.py back 29 0-4 6   writes a first back.svg with these front elements mirrored
        n=int(sys.argv[2]);ids=[];F=Front(f'{n:03d}/front.svg')
        for a in sys.argv[3:]:
            p=a.split('-');ids+=list(range(int(p[0]),int(p[-1])+1))
        a=' '.join(f'{k}="{v}"' for k,v in F.attrs.items());b='\n'.join(re.sub(r' xmlns(:\w+)?="[^"]*"','',ET.tostring(F.kids[i],encoding='unicode')) for i in ids).replace('id="','id="m').replace('url(#','url(#m').replace('href="#','href="#m')
        open(f'{HERE}/{n:03d}/back.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" {a}><g transform="translate(200 0) scale(-1 1)">{b}</g>\n<!-- back of the case goes here, not mirrored -->\n</svg>')
    if sys.argv[1]=='list':
        F=Front(f'{int(sys.argv[2]):03d}/front.svg')
        for i,k in enumerate(F.kids):print(i,re.sub(r' xmlns="[^"]*"','',ET.tostring(k,encoding='unicode'))[:150].replace('\n',' '))
