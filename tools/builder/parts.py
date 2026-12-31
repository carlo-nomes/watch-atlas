"""Shared dial parts for Watch Atlas: ring, track, markers, hands.

Input is a dict from a spec file (see README.md), output is a list of named SVG groups.
Units are drawing units; "14.2mm" is converted with the spec's `mm`. Angles are degrees from 12, clockwise. Centre is 100,140.
Nothing has a silent default: a missing or unknown key stops the build and says where."""
import re
from html import escape
from math import sin,cos,pi,radians as D
INK='#15171c'
class SpecError(Exception):pass
def f(v):
    s=('%.2f'%v).rstrip('0').rstrip('.');return '0' if s in('-0','') else s
def P(r,a,c=(0,0)):return (100+c[0]+r*sin(D(a)),140+c[1]-r*cos(D(a)))
def polar(pts,a,c=(0,0)):
    """(across, out) points of a shape that points outwards, turned to angle a"""
    s,k=sin(D(a)),cos(D(a));return [(100+c[0]+x*k+y*s,140+c[1]+x*s-y*k) for x,y in pts]
def poly(pts,fill,line=None,w=0):
    st=f' stroke="{line}" stroke-width="{f(w)}" stroke-linejoin="round"' if line and w else ''
    return '<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{st}/>'
def disc(r,fill,line=None,w=0,at=(100,140)):
    st=f' stroke="{line}" stroke-width="{f(w)}"' if line and w else ''
    return f'<circle cx="{f(at[0])}" cy="{f(at[1])}" r="{f(r)}" fill="{fill}"{st}/>'

class Node:
    """A checked view on one block of the spec. Every key must be known; every key that is read without a fallback must be there."""
    def __init__(s,data,where,ctx):
        if not isinstance(data,dict):raise SpecError(f'{where}: expected a block with keys, got {data!r}')
        s.d,s.where,s.ctx,s.seen=data,where,ctx,set()
    def has(s,k):s.seen.add(k);return s.d.get(k) is not None
    def raw(s,k):
        s.seen.add(k)
        if s.d.get(k) is None:raise SpecError(f'{s.where}.{k} is missing: measure it, or write it down as none')
        if k=='from' and str(s.d[k]).startswith('TODO'):raise SpecError(f'{s.where}.from: name the photo or page these numbers were measured on')
        return s.d[k]
    def num(s,k):return s.ctx.num(s.raw(k),f'{s.where}.{k}')
    def nums(s,k):return [s.ctx.num(v,f'{s.where}.{k}') for v in s.raw(k)]
    def colour(s,k):return s.ctx.colour(s.raw(k),f'{s.where}.{k}')
    def pick(s,k,*ok):
        v=s.raw(k)
        if v not in ok:raise SpecError(f'{s.where}.{k}: {v!r} is not one of {", ".join(map(str,ok))}. New shape? Use its own points.')
        return v
    def sub(s,k):return Node(s.raw(k),f'{s.where}.{k}',s.ctx)
    def subs(s,k):
        v=s.raw(k)
        if v=='none':return []
        if not isinstance(v,list):raise SpecError(f'{s.where}.{k}: expected a list')
        return [Node(x,f'{s.where}.{k}[{i}]',s.ctx) for i,x in enumerate(v)]
    def line(s):
        """outline: [colour, width] or none. Always asked for, so nobody forgets it"""
        s.seen.add('line')
        if 'line' not in s.d:raise SpecError(f'{s.where}.line is missing: write [colour, width], or none')
        v=s.d['line']
        if v in(None,'none'):return None,0
        return s.ctx.colour(v[0],s.where+'.line'),s.ctx.num(v[1],s.where+'.line')
    def done(s):
        extra=set(s.d)-s.seen
        if extra:raise SpecError(f'{s.where}: unknown key {", ".join(sorted(map(str,extra)))}'+(' (a text with a comma inside {} needs quotes)' if any(s.d[k] is None for k in extra) else ''))
class Ctx:
    def __init__(s,mm,colours):s.mm,s.colours=mm,colours
    def num(s,v,where):
        if isinstance(v,bool):raise SpecError(f'{where}: {v!r} is not a number')
        if isinstance(v,(int,float)):return float(v)
        if isinstance(v,str) and v.endswith('mm'):return float(v[:-2])*s.mm
        try:return float(v)                       # -.3 reads as text in yaml
        except (TypeError,ValueError):raise SpecError(f'{where}: {v!r} is not a number') from None
    def colour(s,v,where):
        if isinstance(v,str) and v.startswith('#'):return v
        if v=='ink':return INK
        if v in s.colours:return s.colours[v]
        raise SpecError(f'{where}: colour {v!r} is not in `colours`')

# ---------------- marks: everything that sits on an angle ----------------
ROMAN={1:'I',2:'II',3:'III',4:'IV',5:'V',6:'VI',7:'VII',8:'VIII',9:'IX',10:'X',11:'XI',12:'XII'}
def bar(r0,r1,w,ends,off=0):
    h=w/2
    if ends=='square':return [(off-h,r0),(off-h,r1),(off+h,r1),(off+h,r0)]
    n=range(0,181,30);return [(off-h*cos(D(t)),r1-h+h*sin(D(t))) for t in n]+[(off+h*cos(D(t)),r0+h-h*sin(D(t))) for t in n]
def roman(s,h,thick,thin,serif,stretch=1):
    """strokes of one numeral, centred, as lists of (across, up)"""
    k=h/7.8;hk=k;k=k*stretch;adv={'I':3.1*k,'V':5.1*k,'X':5.3*k};x=-sum(adv[c] for c in s)/2;out=[]
    H=h/2;t,u=thick/2,thin/2
    def st(x0,y0,x1,y1,w):out.append([(x0-w,y0),(x0+w,y0),(x1+w,y1),(x1-w,y1)])
    for c in s:
        m=x+adv[c]/2;x+=adv[c]
        if c=='I':st(m,H,m,-H,t);ends=[(m,H),(m,-H)]
        if c=='V':st(m-1.5*k,H,m+.02*k,-H,t);st(m+1.8*k,H,m+.05*k,-H,u);ends=[(m-1.5*k,H),(m+1.8*k,H)]
        if c=='X':st(m-1.5*k,H,m+1.5*k,-H,t);st(m+1.65*k,H,m-1.65*k,-H,u);ends=[(m-1.5*k,H),(m+1.65*k,H),(m-1.65*k,-H),(m+1.5*k,-H)]
        for ex,ey in ends if serif else ():out.append([(ex-serif/2,ey+.22*hk),(ex+serif/2,ey+.22*hk),(ex+serif/2,ey-.22*hk),(ex-serif/2,ey-.22*hk)])   # same direction as the strokes, or a gap appears where they overlap
    return out
def facing(how,a):
    """turn of a figure at angle a. out: tops outwards. in: tops inwards. upright: as you read it. readable: out, but turned round in the lower half"""
    return {'out':a,'in':a+180,'upright':0,'readable':a if min(a%360,360-a%360)<=90 else a+180}[how]
CAP={'sans':.716,'serif':.662}   # height of a capital, as a share of the font size
def mark(n,a,c=(0,0),label=None):
    """one mark at angle a"""
    sh=n.pick('shape','bar','dot','triangle','numeral','points');o=''
    if sh=='bar':
        r0,r1,w=n.num('from'),n.num('to'),n.num('width');e=n.pick('ends','square','round');fill=n.colour('fill');L=n.line()
        gap=n.num('double') if n.has('double') else 0
        for off in((-gap/2,gap/2) if gap else (0,)):
            o+=poly(polar(bar(r0,r1,w,e,off),a,c),fill,*L)
            if n.has('strip'):
                q=n.sub('strip');i,ie=q.num('side'),q.num('end');o+=poly(polar(bar(r0+ie,r1-ie,w-2*i,e,off),a,c),q.colour('fill'));q.done()
    if sh=='dot':o=disc(n.num('size'),n.colour('fill'),*n.line(),at=P(n.num('at'),a,c))
    if sh=='triangle':
        b,t,w=n.num('base'),n.num('tip'),n.num('width')
        o=poly(polar([(-w/2,b),(w/2,b),(0,t)],a,c),n.colour('fill'),*n.line())
    if sh=='points':o=poly(polar([(n.ctx.num(x,n.where),n.ctx.num(y,n.where)) for x,y in n.raw('points')],a,c),n.colour('fill'),*n.line())
    if sh=='numeral':
        style=n.pick('style','sans','serif','roman');h,at=n.num('height'),n.num('at');turn=facing(n.pick('facing','out','in','upright','readable'),a);x,y=P(at,a,c);fill=n.colour('fill')
        t=str(n.raw('text') if n.has('text') else label)
        if style=='roman':
            if t.isdigit():
                t=ROMAN[int(t)]
                if t=='IV':t=n.pick('four','IV','IIII')
            n.seen.add('four')
            d=''
            for q in roman(t,h,n.num('thick'),n.num('thin'),n.num('serif'),n.num('stretch') if n.has('stretch') else 1):
                d+='M'+'L'.join(f'{f(x+px*cos(D(turn))+py*sin(D(turn)))} {f(y+px*sin(D(turn))-py*cos(D(turn)))}' for px,py in q)+'Z'
            o=f'<path d="{d}" fill="{fill}"/>'
        else:
            size=h/CAP[style];fam='Times New Roman, Liberation Serif, serif' if style=='serif' else 'Arial, Helvetica, sans-serif'
            w=n.num('width')*(len(t)/2 if len(t)!=2 else 1)          # width of two figures
            bold=n.pick('weight','normal','bold');st=n.num('stroke')
            o=f'<text x="{f(x)}" y="{f(y+h/2)}" font-family="{fam}" font-weight="{bold}" font-size="{f(size)}" text-anchor="middle" textLength="{f(w)}" lengthAdjust="spacingAndGlyphs" fill="{fill}"'+(f' stroke="{fill}" stroke-width="{f(st)}"' if st else '')+f' transform="rotate({f(turn)} {f(x)} {f(y)})">{escape(t)}</text>'
    n.done();return o
def marks(n,c=(0,0)):
    own={}
    """a group of equal marks. count and first (first in degrees), or minutes: a list"""
    if n.has('minutes'):A=[(m*6,m) for m in n.nums('minutes')]
    elif n.has('labels'):A=[(n.ctx.num(q[0],n.where),str(q[1])) for q in n.raw('labels')];own={i:n.ctx.num(q[2],n.where) for i,q in enumerate(n.raw('labels')) if len(q)>2}            # [angle, text] or [angle, text, distance]
    elif n.has('speeds'):A=[((21600/v)%360,f'{v:g}') for v in n.nums('speeds')]                  # tachymeter: 60 stands at 12
    else:
        k,a0=int(n.num('count')),n.num('first');skip=[round(x,3) for x in n.nums('skip')] if n.has('skip') else []
        A=[(a0+360*i/k,i) for i in range(k)];A=[(a,i) for a,i in A if round(a%360,3) not in skip]
        if n.has('skip_every'):e=int(n.num('skip_every'));A=[(a,i) for a,i in A if i%e]
    rest={k:v for k,v in n.d.items() if k not in('minutes','count','first','skip','skip_every','labels','speeds')};out='';paths={}
    if n.d.get('shape')=='bar' and n.d.get('ends')=='square' and n.d.get('line') in(None,'none') and 'line' in n.d and not n.d.get('strip') and not n.d.get('double'):
        q=Node(rest,n.where,n.ctx);q.raw('shape'),q.raw('ends');q.line();r0,r1,w,fill=q.num('from'),q.num('to'),q.num('width'),q.colour('fill');q.done()
        d=''.join(f'M{f(P(r0,a,c)[0])} {f(P(r0,a,c)[1])}L{f(P(r1,a,c)[0])} {f(P(r1,a,c)[1])}' for a,_ in A)
        return f'<path d="{d}" fill="none" stroke="{fill}" stroke-width="{f(w)}" stroke-linecap="butt"/>'
    for j,(a,i) in enumerate(A):out+=mark(Node({**rest,'at':own[j]} if j in own else rest,n.where,n.ctx),a,c,label=f'{i:g}' if n.has('minutes') else i if isinstance(i,str) else i or 12)
    return out

# ---------------- outlines ----------------
def rounded_box(w,h,r,m=10):
    """rectangle with round corners, centred, clockwise, y down"""
    if r<=0:return [(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]
    r=min(r,w/2,h/2);o=[]
    for x,y,a in((w/2-r,-h/2+r,0),(w/2-r,h/2-r,90),(-w/2+r,h/2-r,180),(-w/2+r,-h/2+r,270)):o+=[(x+r*sin(D(a+90*i/m)),y-r*cos(D(a+90*i/m))) for i in range(m+1)]
    return o
def figure_width(t,w,h,where):
    """browsers stretch figures to the given width: a width meant for two figures makes one figure twice too wide"""
    if str(t).isdigit() and w and h and not .4<w/len(str(t))/h<1.15:raise SpecError(f'{where}: {t} is {w} wide and {h} high, so each figure would be stretched. A normal figure is about {h*.78:.1f} wide here')
def fine(P,step=2.):
    """extra points on long straight sides, so that corners stay where they are when an outline is spread evenly"""
    o=[]
    for (a,b),(c,d) in zip(P,P[1:]+P[:1]):k=max(1,int(((c-a)**2+(d-b)**2)**.5/step));o+=[(a+(c-a)*i/k,b+(d-b)*i/k) for i in range(k)]
    return o
def outline(n,m=96,dense=True):
    """r (round) | width, height, corner | corners with bulge (one reach for all sides, or one for each) and soft | points"""
    if n.has('r'):r=n.num('r');return [(r*sin(2*pi*i/m),-r*cos(2*pi*i/m)) for i in range(m)]
    if n.has('width'):return rounded_box(n.num('width'),n.num('height'),n.num('corner'))
    if n.has('corners'):
        C=[(n.ctx.num(a,n.where),n.ctx.num(b,n.where)) for a,b in n.raw('corners')];b=n.raw('bulge');B=[None if b=='none' else n.ctx.num(b[i%len(b)] if isinstance(b,list) else b,n.where+'.bulge') for i in range(len(C))];o=[]
        for i,(p,q) in enumerate(zip(C,C[1:]+C[:1])):
            c=((p[0]+q[0])/2,(p[1]+q[1])/2);r=(c[0]**2+c[1]**2)**.5;k=1 if B[i] is None else (2*B[i]-r)/r;c=(c[0]*k,c[1]*k)
            o+=[tuple((1-t)**2*p[j]+2*t*(1-t)*c[j]+t*t*q[j] for j in(0,1)) for t in(u/16 for u in range(16))] if B[i] else [p]
        if n.has('soft'):
            from shapely.geometry import Polygon
            s=n.num('soft');o=list(Polygon(o).buffer(-s,quad_segs=8).buffer(s,quad_segs=8).exterior.coords)[:-1]
        return fine(o) if dense and None in B else o
    if n.has('points'):
        o=[(n.ctx.num(a,n.where),n.ctx.num(b,n.where)) for a,b in n.raw('points')]
        return smooth(o+o[:1])[:-1] if n.has('curved') else fine(o) if dense else o
    raise SpecError(f'{n.where}: give the outline: r, or width, height and corner, or corners and bulge, or points')
def area(n,fill=None,line=None):
    """the outline as a filled shape. fade: another colour at the edge"""
    L=n.line() if line is None else line;c=('none' if n.raw('fill')=='none' else n.colour('fill')) if fill is None else fill;pre=''
    if n.has('fade'):
        i=f'f{n.ctx.watch}-'+re.sub(r'\W+','-',n.where);pre=f'<defs><radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="100" cy="140" r="{f(max((x*x+y*y)**.5 for x,y in outline(n)))}"><stop offset=".35" stop-color="{c}"/><stop offset="1" stop-color="{n.colour("fade")}"/></radialGradient></defs>';c=f'url(#{i})'
    if n.has('r'):return pre+disc(n.num('r'),c,*L)
    return pre+poly([(100+x,140+y) for x,y in outline(n,dense=False)],c,*L)
def pattern(n):
    """lines within an outline: squares, stripes, waves, rings, rays. Cut off exactly at the edge"""
    from shapely.geometry import LineString,Polygon,MultiLineString
    from shapely.ops import unary_union
    k=n.pick('kind','squares','stripes','waves','rings','rays');c,w=n.colour('colour'),n.num('line_width');g=Polygon(outline(n)).buffer(0);t=n.num('turn') if n.has('turn') else 0;L=[];R=max(abs(v) for v in g.bounds)*1.5
    if n.has('leave_out'):
        for q in n.subs('leave_out'):x,y=q.nums('centre') if q.has('centre') else (0,0);g=g.difference(Polygon([(a+x,b+y) for a,b in outline(q)]).buffer(0));q.done()
    def tn(p):return (p[0]*cos(D(t))-p[1]*sin(D(t)),p[0]*sin(D(t))+p[1]*cos(D(t)))
    if k in('squares','stripes','waves'):
        s=n.num('step');o=n.num('offset') if n.has('offset') else 0;m=int(R/s)+1;amp,wl=(n.num('height'),n.num('length')) if k=='waves' else (0,1)
        for i in range(-m,m+1):
            y=i*s+o;L.append([tn((x,y+amp*sin(2*pi*x/wl))) for x in ([-R+R*j/60 for j in range(121)] if amp else (-R,R))])
            if k=='squares':L.append([tn((y,-R)),tn((y,R))])
    if k=='rings':
        r=n.num('first')
        while r<R:L.append([(r*sin(D(3*i)),-r*cos(D(3*i))) for i in range(121)]);r+=n.num('step')
    if k=='rays':
        r0,m=n.num('inner'),int(n.num('count'));L=[[(r0*sin(2*pi*i/m),-r0*cos(2*pi*i/m)),(R*sin(2*pi*i/m),-R*cos(2*pi*i/m))] for i in range(m)]
    n.done();d=''
    for l in L:
        q=LineString(l).intersection(g)
        for p in getattr(q,'geoms',[q]):
            if p.geom_type=='LineString' and p.length>.3:d+='M'+'L'.join(f'{f(100+x)} {f(140+y)}' for x,y in p.coords)
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{f(w)}"/>'

# ---------------- ring ----------------
def corners(pts,bulge):
    """closed outline through corner points; bulge = reach of the middle of each side, or none for straight sides"""
    n=len(pts);d=f'M{f(100+pts[0][0])} {f(140+pts[0][1])}'
    for i in range(n):
        a,b=pts[i],pts[(i+1)%n]
        if bulge:
            m=((a[0]+b[0])/2,(a[1]+b[1])/2);l=(m[0]**2+m[1]**2)**.5;k=(2*bulge-l)/l;d+=f'Q{f(100+m[0]*k)} {f(140+m[1]*k)} {f(100+b[0])} {f(140+b[1])}'
        else:d+=f'L{f(100+b[0])} {f(140+b[1])}'
    return d+'Z'
def ring(n):
    n.raw('from');out=[];last=None
    for i,q in enumerate(n.subs('layers')):
        if q.has('corners'):
            pts=[(q.ctx.num(x,q.where),q.ctx.num(y,q.where)) for x,y in q.raw('corners')];b=q.num('bulge') if q.raw('bulge')!='none' else None;l=q.line()
            s=f'<path d="{corners(pts,b)}" fill="{q.colour("fill")}"'+(f' stroke="{l[0]}" stroke-width="{f(l[1])}" stroke-linejoin="round"' if l[0] else '')+'/>'
            if q.has('corner_lines'):
                w=q.num('corner_lines')
                s+='<path d="'+''.join(f'M{f(100+a)} {f(140+b_)}L{f(100+x)} {f(140+y)}' for (a,b_),(x,y) in zip(pts,last))+f'" fill="none" stroke="{INK}" stroke-width="{f(w)}"/>'
            last=pts
        else:s=area(q)
        q.done();out.append(('ring',s))
        if i==0:
            if not n.has('edge'):raise SpecError(n.where+'.edge is missing: smooth, or count and size of the teeth')
            if n.raw('edge')!='smooth':
                e=n.sub('edge');k,r0,r1,w=int(e.num('count')),e.num('from'),e.num('to'),e.num('width');c=e.colour('fill');e.done()
                d=''.join(f'M{f(P(r0,360*j/k)[0])} {f(P(r0,360*j/k)[1])}L{f(P(r1,360*j/k)[0])} {f(P(r1,360*j/k)[1])}' for j in range(k))
                out.append(('ring-edge',f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{f(w)}"/>'))
    if n.raw('scale')!='none':out+=[('ring-scale',marks(q)) for q in n.subs('scale')]
    if n.raw('screws')!='none':
        q=n.sub('screws');k,a0,r,z=int(q.num('count')),q.num('first'),q.num('at'),q.num('size');head=q.pick('head','round','six-sided');fill,sc,sw,sl=q.colour('fill'),q.colour('slot_colour'),q.num('slot_width'),q.num('slot_length');L=q.line()
        slot=q.raw('slot');turns=[a0+360*j/k+{'along':90,'across':0}[slot] for j in range(k)] if slot in('along','across') else q.nums('slot')
        if len(turns)!=k:raise SpecError(q.where+'.slot: one angle for each screw')
        for j in range(k):
            a=a0+360*j/k;x,y=P(r,a)
            s=disc(z,fill,*L,at=(x,y)) if head=='round' else poly([(x+z*sin(D(a+60*i)),y-z*cos(D(a+60*i))) for i in range(6)],fill,*L)
            u,v=sl/2*sin(D(turns[j])),sl/2*cos(D(turns[j]));out.append(('ring-screw',s+f'<path d="M{f(x-u)} {f(y+v)}L{f(x+u)} {f(y-v)}" fill="none" stroke="{sc}" stroke-width="{f(sw)}"/>'))
        q.done()
    n.done();return out

# ---------------- track and markers ----------------
def track(n):
    n.raw('from');o=[]
    if n.raw('circles')!='none':
        for q in n.subs('circles'):l=q.line();o.append(('track',disc(q.num('r'),'none',*l)));q.done()
    if n.raw('marks')!='none':o+=[('track',marks(q)) for q in n.subs('marks')]
    if n.has('box'):o+=[('track',box_track(n.sub('box')))]
    n.done();return o
def ray_hit(a,hw,hh):
    dx,dy=sin(D(a)),-cos(D(a));t=min(hw/abs(dx) if abs(dx)>1e-9 else 1e9,hh/abs(dy) if abs(dy)>1e-9 else 1e9);return dx*t,dy*t
def box_track(n):
    """railway minute track around a rectangular dial: two rectangles, a line at each minute, a block at the fives"""
    a,b=[v/2 for v in n.nums('inner')];A,B=[v/2 for v in n.nums('outer')];c,w,bw=n.colour('colour'),n.num('line_width'),n.num('block')/2;n.done();d='';k=''
    for x,y in((A,B),(a,b)):d+=f'M{f(100-x)} {f(140-y)}H{f(100+x)}V{f(140+y)}H{f(100-x)}Z'
    for i in range(60):
        x0,y0=ray_hit(i*6,a,b);side=abs(abs(x0)-a)<.01
        x1,y1=(A*(1 if x0>0 else -1),y0*A/a) if side else (x0*B/b,B*(1 if y0>0 else -1))
        if i%5:d+=f'M{f(100+x0)} {f(140+y0)}L{f(100+x1)} {f(140+y1)}'
        else:u,v=(0,bw) if side else (bw,0);k+='M'+'L'.join(f'{f(100+x)} {f(140+y)}' for x,y in((x0-u,y0-v),(x0+u,y0+v),(x1+u*1.1,y1+v*1.1),(x1-u*1.1,y1-v*1.1)))+'Z'
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{f(w)}" stroke-linecap="butt" stroke-linejoin="miter"/><path d="{k}" fill="{c}"/>'
def fan(n):
    """Roman numerals that fan out from the centre of a rectangular dial, feet inwards. list: [side, numeral, place along that side]"""
    (xi,yi),(xo,yo)=n.nums('inner'),n.nums('outer');h=n.num('thick')/2;u=n.num('thin')/2;sf=n.num('serif');c=n.colour('fill');out=[]
    m={'top':lambda c0,q,v:((c0+q)*(1+v*(yo-yi)/yi),-yi-v*(yo-yi)),'bottom':lambda c0,q,v:((c0-q)*(1+v*(yo-yi)/yi),yi+v*(yo-yi)),'right':lambda c0,q,v:(xi+v*(xo-xi),(c0+q)*(1+v*(xo-xi)/xi)),'left':lambda c0,q,v:(-xi-v*(xo-xi),(c0-q)*(1+v*(xo-xi)/xi))}
    for side,t,c0 in n.raw('list'):
        S=[];x=0;gap=0
        for ch in str(t):
            if ch=='I':S.append((x+h,x+h,h));gap=1;x+=2*h+1
            elif ch=='V':S+=[(x+3.1,x+h,h),(x+3.1,x+5.6,u)];gap=1;x+=7.2
            elif ch=='X':S+=[(x+5.4,x+h,h),(x+.6,x+5.8,u)];gap=1.25;x+=7.65
            else:raise SpecError(f'{n.where}: {t!r} is not a Roman numeral')
        w=x-gap;g=m[side];d='';e=''
        for a,b,k in[(p-w/2,q-w/2,k) for p,q,k in S]:
            d+='M'+'L'.join(f'{f(100+X)} {f(140+Y)}' for X,Y in(g(c0,a-k,0),g(c0,a+k,0),g(c0,b+k,1),g(c0,b-k,1)))+'Z'
            for q,v in((a,0),(b,1)):p,r=g(c0,q-k-sf,v),g(c0,q+k+sf,v);e+=f'M{f(100+p[0])} {f(140+p[1])}L{f(100+r[0])} {f(140+r[1])}'
        out.append(('marker-numeral',f'<g><path d="{d}" fill="{c}"/><path d="{e}" fill="none" stroke="{c}" stroke-width=".45" stroke-linecap="butt"/></g>'))
    n.done();return out
def markers(n):
    """each: the ordinary hour. except: {12: {...}, 3: none}"""
    n.raw('from')
    if n.has('fan'):o=fan(n.sub('fan'));n.done();return o
    each=n.raw('each');ex=n.raw('except');ex={} if ex=='none' else ex;o=[]
    for h in range(1,13):
        q=ex.get(h,each)
        if q=='none' or q is None:continue
        if q is not each and 'shape' not in q and each!='none':q={**each,**q}
        o.append((f'marker-{h}',mark(Node(q,f'{n.where}.{h}',n.ctx),h*30%360,label=h)))
    n.done();return o

# ---------------- hands ----------------
def smooth(P_,n=6):
    """curve through points (Catmull-Rom)"""
    Q=[P_[0],*P_,P_[-1]];o=[]
    for a,b,c,d in zip(Q,Q[1:],Q[2:],Q[3:]):
        for i in range(n):
            t=i/n;o.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in(0,1)))
    return o+[P_[-1]]
def profile(n):
    """half shape of a hand: [(distance from the centre, half width)]"""
    sh=n.pick('shape','baton','pencil','dauphine','sword','leaf','points')
    if sh=='points':
        L=[(n.ctx.num(a,n.where),n.ctx.num(b,n.where)) for a,b in n.raw('points')];return smooth(L) if n.raw('curved') else L
    L,w=n.num('length'),n.num('width')/2;t=n.num('tail');tail=[] if not t or sh=='baton' else [(-t,n.num('tail_width')/2)]
    if sh=='baton':
        if n.pick('ends','square','round')=='square':return [(-t,w),(L,w)]
        if t:raise SpecError(n.where+'.tail: a baton with round ends starts at `start`; give a negative start for a tail')
        s=n.num('start');a=[(L-w+w*sin(D(x)),w*cos(D(x))) for x in range(0,91,30)];return [(s+w-w*cos(D(x)),w*sin(D(x))) for x in range(0,91,30)]+a
    if sh=='pencil':return tail+[(0,n.num('base_width')/2),(n.num('shoulder'),w),(L,0)]
    m,b=n.num('widest_at'),n.num('base_width')/2;tip=n.num('tip_width')/2
    if sh in('dauphine','sword'):return tail+[(0,b),(m,w),(L,tip)]
    s=n.num('start');return [(s,b)]+[(s+(m-s)*i/4,b+(w-b)*i/4) for i in(1,2,3)]+[(m+(L-m)*i/8,tip+(w-tip)*(1-(i/8)**2)) for i in range(9)]      # leaf
def one_hand(n,a,c=(0,0)):
    L=profile(n);o='';fill=n.colour('fill');line=n.line();both=lambda q:[(w,d) for d,w in q]+[(-w,d) for d,w in q[::-1] if w>1e-6]
    if n.has('neck'):q=n.sub('neck');o+=poly(polar(bar(0,q.num('to'),q.num('width'),'square'),a,c),fill,*line);q.done()
    o+=poly(polar(both(L),a,c),fill,*line)
    if n.has('strip'):
        for q in(n.subs('strip') if isinstance(n.d['strip'],list) else [n.sub('strip')]):
            if q.has('from'):o+=poly(polar(bar(q.num('from'),q.num('to'),q.num('width'),q.pick('ends','square','round')),a,c),q.colour('fill'))
            else:o+=poly(polar([(x,d) for x,d in both([(d,w) for d,w in q.raw('points')])],a,c),q.colour('fill'))
            q.done()
    if n.has('extras'):
        for q in n.subs('extras'):
            if q.pick('shape','lozenge','disc')=='disc':o+=disc(q.num('size'),q.colour('fill'),*q.line(),at=P(q.num('at'),a,c))
            else:r0,r1,w=q.num('from'),q.num('to'),q.num('width');o+=poly(polar([(0,r0),(w/2,(r0+r1)/2),(0,r1),(-w/2,(r0+r1)/2)],a,c),q.colour('fill'),*q.line())
            q.done()
    n.done();return o
def hands(n):
    n.raw('from');T=list(map(int,str(n.raw('time')).split(':')));h,m=T[0],T[1]+(T[2]/60 if len(T)>2 else 0);s=n.raw('seconds');A={'hour':(h%12)*30+m/2,'minute':m*6,'second':None if s=='none' else n.num('seconds')*6};o=[]
    order=n.raw('order')
    for k in('stopwatch','stopwatch_minutes','zone','alarm','date'):       # their angle is given, not worked out from the time
        if n.has(k) and n.raw(k)!='none':q=dict(n.raw(k));A[k]=Node(q,f'{n.where}.{k}',n.ctx).num('angle')
    for k in A:
        if k not in order and n.has(k) and n.raw(k)!='none':raise SpecError(f'{n.where}.order leaves out {k}')
    for k in order:
        if k not in A:raise SpecError(f'{n.where}.{k} is missing')
        if A[k] is None:raise SpecError(n.where+'.seconds is none, but there is a second hand')
        o.append((f'hand-{k}',one_hand(Node({a:b for a,b in n.raw(k).items() if a!='angle'},f'{n.where}.{k}',n.ctx),A[k])))
    for q in n.subs('hub'):o.append(('hub',disc(q.num('r'),q.colour('fill'),*q.line())));q.done()
    n.seen|={'hour','minute','second'};n.done();return o
PARTS={'ring':ring,'track':track,'markers':markers,'hands':hands}
