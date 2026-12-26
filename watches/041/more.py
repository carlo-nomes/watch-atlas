"""Extra parts for watches 41 to 50, on top of kit.py."""
import os,sys;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kit
from kit import *
from shapely.geometry import box
from shapely.ops import polygonize
def _svg(s,V):
    # like kit.Part.svg, but leaves out faces that are seen almost exactly edge-on
    o='';L=[]
    for faces,fill,w in s.g:
        vis=[]
        for F in faces:
            n=normal(F);l=dot(n,n)**.5
            if l and dot(n,V.v)/l>.06:vis.append(F)
        if vis:L.append((max(sum(dot(p,V.v) for p in F)/len(F) for F in vis),merge(vis,V),fill,w))
    for _,g,fill,w in sorted(L,key=lambda t:t[0]):o+=geom(g,fill,w)
    return o+(s.extra(V) if s.extra else '')
class Clean(Part):
    svg=_svg
def ticks(x):
    """dashed circles become real tick lines, so that they stay sharp when turned"""
    def one(m):
        t=m.group(0);a=dict(re.findall(r'([\w-]+)="([^"]*)"',t))
        if 'stroke-dasharray' not in a or 'r' not in a:return t
        d=[float(q) for q in re.split('[ ,]+',a['stroke-dasharray'].strip())];r=float(a['r']);w=float(a['stroke-width']);n=round(2*pi*r/sum(d));cx,cy=float(a.get('cx',0)),float(a.get('cy',0))
        o=float(a.get('stroke-dashoffset',0));t0=(d[0]/2-o)/r
        return '<path d="'+''.join(f'M{f(cx+(r-w/2)*cos(t0+2*pi*i/n))} {f(cy+(r-w/2)*sin(t0+2*pi*i/n))}L{f(cx+(r+w/2)*cos(t0+2*pi*i/n))} {f(cy+(r+w/2)*sin(t0+2*pi*i/n))}' for i in range(n))+f'" fill="none" stroke="{a["stroke"]}" stroke-width="{f(d[0])}" stroke-linecap="butt"/>'
    return re.sub(r'<circle[^>]*/>',one,x)
def stitch(b,colour,on_,off):
    """turns the plain lines of this colour in the band pattern into dashes"""
    o=[]
    for P,c,fl,st,w in b.sh:
        if st!=colour:o.append((P,c,fl,st,w));continue
        L=LineString(P);t=0
        while t<L.length:o.append(([L.interpolate(q).coords[0] for q in(t,min(L.length,t+on_))],False,None,st,w));t+=on_+off
    b.sh=o
def lerp(P):
    """function through the points [(d,value)...], straight in between"""
    def q(d):
        if d<=P[0][0]:return P[0][1]
        for (a,p),(b,r) in zip(P,P[1:]):
            if a<=d<=b:return p+(r-p)*(d-a)/(b-a or 1)
        return P[-1][1]
    return q
def solid(rings,side,cap=None,bottom=None,s=1.7,layer=0,views=None,bias=0,at=None,split=None,step=5,zf=None):
    """like body(), but also for outlines with cut-outs and for bent cases. rings=[(outline,z)...] from low to high, all with the same number of points (clockwise).
    side = one fill or a list of fills, one for each band between two rings. zf(x,y,z) bends the whole thing"""
    zf=zf or (lambda x,y,z:z);n=len(rings[0][0]);bands=len(rings)-1;fills=side if isinstance(side,list) else [side]*bands;G=[]
    R=[[(x,y,zf(x,y,z)) for x,y in o] for o,z in rings]
    runs=[]
    for b in range(bands):
        F=[[R[b][i],R[b+1][i],R[b+1][(i+1)%n],R[b][(i+1)%n]] for i in range(n)]
        if runs and runs[-1][1]==fills[b] and not isinstance(side,list):runs[-1][0].extend(F)
        else:runs.append([F,fills[b]])
    # clockwise on a page with y down: outward is to the left of travel. check once
    f=max(runs[0][0],key=lambda q:q[0][1] if False else q[0][0]);sg=1 if normal(f)[0]>=0 else -1
    for F,c in runs:G.append((F if sg>0 else [q[::-1] for q in F],c,s))
    def lid(o,z,up):
        P=Polygon(o);P=P if P.is_valid else P.buffer(0);y0,y1=P.bounds[1],P.bounds[3];o2=[];k=max(1,int((y1-y0)/step)) if zf else 1
        for i in range(k):
            a,b=y0+(y1-y0)*i/k,y0+(y1-y0)*(i+1)/k;g=P.intersection(box(-300,a,300,b))
            for q in (g.geoms if hasattr(g,'geoms') else [g]):
                if q.geom_type!='Polygon' or q.area<.01:continue
                f=[(x,y,zf(x,y,z)) for x,y in list(q.exterior.coords)[:-1]];nz=normal(f)[2];o2.append(f if (nz>0)==up else f[::-1])
        return o2
    if cap:G.append((lid(*rings[-1],True),cap,s))
    if bottom:G.append((lid(*rings[0],False),bottom,s))
    return Clean(G,at or (0,0,(rings[0][1]+rings[-1][1])/2),views,None,bias,layer)
def inset(o,d):
    """outline moved by d, point by point, so that the points keep belonging together (no twisted sides)"""
    q=Polygon(o).buffer(d,join_style=2);q=max(q.geoms,key=lambda g:g.area) if hasattr(q,'geoms') else q;n=len(o);R=[]
    from shapely.geometry import Point
    for i,(x,y) in enumerate(o):
        a,b=o[i-1],o[(i+1)%n];u=hypot(x-a[0],y-a[1]) or 1;w=hypot(b[0]-x,b[1]-y) or 1
        nx=(y-a[1])/u+(b[1]-y)/w;ny=-(x-a[0])/u-(b[0]-x)/w;l=nx*nx+ny*ny or 1;k=min(2/l,1.2)*d
        t=q.exterior.interpolate(q.exterior.project(Point(x+nx*k,y+ny*k)));R.append((t.x,t.y))
    return R
def grown(o,ds):
    """[(outline,z)...] from one convex outline and a profile [(offset,z)...]"""
    n=len(o);base=resample(o,n);return [(base if abs(d)<.01 else grow(o,d),z) for d,z in ds]
def line3(pts,w=1,c=INK,at=(0,0,0),views=None,bias=0,layer=0,face=None,close=False,fill='none'):
    """a line (or shape) through 3D points; face = outward direction, so that it is hidden when it looks away"""
    def fn(V):
        if face and dot(face,V.v)<=.02:return ''
        return path(pd([V.pr(*p) for p in pts],close),fill,w,c)
    p=Part([],at,views,fn,bias);p.layer=layer;return p
def disc3(c,r,ax,fill,w=1,at=None,bias=0,layer=0,ink=INK,views=None,slot=None,n=28):
    """round hole or screw on a side: centre c, axis ax ('x','-x','y','-y','z'), slot = angle of a slot"""
    s=-1 if ax[0]=='-' else 1;a=ax[-1];d={'x':(s,0,0),'y':(0,s,0),'z':(0,0,s)}[a]
    e=lambda q,t:(c[0]+(0 if a=='x' else q*cos(t)),c[1]+(q*sin(t) if a!='y' else 0) if a!='x' else c[1]+q*cos(t),c[2]+(q*sin(t) if a!='z' else 0))
    def fn(V):
        if dot(d,V.v)<=.02:return ''
        o=path(pd([V.pr(*e(r,2*pi*i/n)) for i in range(n)]),fill,w,ink)
        if slot is not None:o+=path(pd([V.pr(*e(r*.85,D(slot))),V.pr(*e(-r*.85,D(slot)))],False),s=w*1.2,c=ink)
        return o
    p=Part([],at or c,views,fn,bias);p.layer=layer;return p
def joints(b,ds,w=1.1,c=INK,holes=None):
    """link joints on the edge of a bracelet: b = Band, ds = distances from the centre. holes=(offset,r): pin dots halfway"""
    def one(v):
        def fn(V):
            h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
            if not h:return ''
            o=''
            for y in ds:
                if y<b.C[0][0] or y>=b.end-.5:continue
                e=.5;sl=(b.z(y+e)-b.z(y-e))/(2*e);l=hypot(1,sl);ny,nz=sl/l,-1/l;x=h*b.half(y)
                o+=path(pd([V.pr(x,v*y,b.z(y)),V.pr(x,v*(y+ny*b.t),b.z(y)+nz*b.t)],False),s=w,c=c)
            return o
        return Part([],(0,v*(b.C[0][0]+b.end)/2,b.z((b.C[0][0]+b.end)/2)),None,fn,.01)
    return [one(-1),one(1)]
def art(front,which,z,hole=None,z_hole=None,wall='#15171c',views=('turned30','turned50'),order=0,s=1.4):
    """flat artwork lying deep in an opening: hole = outline of the opening at height z_hole (number or function of x,y); art outside the hole is cut off"""
    xs=ticks(front.xml(which));k='d'+front.uid+'_'+re.sub(r'\W+','_',str(which)).strip('_');kit.DEFS[k]=xs
    def fn(V):
        u=f'<use href="#{k}" transform="{V.m(z)}"/>'
        if not hole:return u
        zh=z_hole if callable(z_hole) else (lambda x,y:z_hole);d=pd([V.pr(x,y,zh(x,y)) for x,y in hole]);i=f'h{k}{V.name}'
        return f'<clipPath id="{i}"><path d="{d}"/></clipPath>'+path(d,wall,0)+f'<g clip-path="url(#{i})">{u}</g>'+path(d,'none',s)
    p=Part([],(0,0,z),views,fn,z+3*order);p.layer=2;return p
def hide(pts,fill,w,at,face,bias=.2):
    """covers a seam between two parts of the same metal"""
    def fn(V):
        if dot(face,V.v)<=.02:return ''
        return path(pd([V.pr(*p) for p in pts],False),'none',w,fill).replace('/>',' stroke-linecap="butt"/>')
    return Part([],at,None,fn,bias)
def col(F,i):return F.kids[i].get('fill')
def on(F,ids,zf,face,w=1,at=(0,0,0),bias=0,layer=0,views=None,cut=None):
    """elements of the front drawing laid on a bent surface: zf(x,y) = its height, face = outward direction, or a function of the view that says if it is seen"""
    S=F.shapes(ids)
    def fn(V):
        if (not face(V)) if callable(face) else dot(face,V.v)<=.02:return ''
        return ''.join(path(pd([V.pr(x,y,zf(x,y)) for x,y in p],c),fl if c and fl else 'none',q*w if st else 0,st or INK) for p,c,fl,st,q in S)
    p=Part([],at,views,fn,bias);p.layer=layer;return p
def moved(p,dx):
    """the same part, shifted sideways"""
    e=p.extra;q=Part([],p.at,p.views,lambda V:(lambda a:f'<g transform="translate({f(a[0])} {f(a[1])})">{e(V)}</g>')(V.pr(dx,0,0)),p.bias,p.layer);return q
