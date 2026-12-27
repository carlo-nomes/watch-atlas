"""Free drawing items: for the back of a watch, for movements behind glass and for anything special on a dial.
Everything is placed from the centre of the watch: x to the right, y down, as you look at it."""
from parts import *
from parts import poly as pg
import dialparts as dp
KINDS=('shape','teeth','notches','screws','text','bar','around','pattern','rotor','wheel','jewels','balance','line')
def spot(q):return tuple(q.nums('centre')) if q.has('centre') else (0,0)
def moved(s,c):return s if c==(0,0) else f'<g transform="translate({f(c[0])} {f(c[1])})">{s}</g>'
def screw(x,y,r,a,fill,slot,line=(INK,1)):
    u,v=r*.72*sin(D(a)),r*.72*cos(D(a));return disc(r,fill,*line,at=(100+x,140+y))+f'<path d="M{f(100+x-u)} {f(140+y+v)}L{f(100+x+u)} {f(140+y-v)}" fill="none" stroke="{slot}" stroke-width="{f(max(.8,r*.3))}"/>'
def item(q):
    k=q.pick('kind',*KINDS);o=''
    if k=='shape':o=moved(area(q),spot(q))                                 # any outline: plates, windows, bridges
    if k=='line':
        p=[(q.ctx.num(a,q.where),q.ctx.num(b,q.where)) for a,b in q.raw('through')];p=smooth(p) if q.has('curved') else p
        o='<path d="M'+'L'.join(f'{f(100+x)} {f(140+y)}' for x,y in p)+f'" fill="none" stroke="{q.colour("colour")}" stroke-width="{f(q.num("width"))}" stroke-linecap="round" stroke-linejoin="round"/>'
    if k=='teeth':
        n,a,b=int(q.num('count')),q.num('from'),q.num('to');c=spot(q)
        o='<path d="'+''.join('M%s %sL%s %s'%(*map(f,P(a,360*i/n,c)),*map(f,P(b,360*i/n,c))) for i in range(n))+f'" fill="none" stroke="{q.colour("colour")}" stroke-width="{f(q.num("width"))}"/>'
    if k=='notches':                                                       # cut-outs for the opening tool
        n,a0,r,w,h=int(q.num('count')),q.num('first'),q.num('at'),q.num('width'),q.num('height');c=q.colour('fill');L=q.line()
        o=''.join(pg(polar([(-w/2,r-h/2),(-w/2,r+h/2),(w/2,r+h/2),(w/2,r-h/2)],a0+360*i/n),c,*L) for i in range(n))
    if k=='screws':
        c,s,r=q.colour('fill'),q.colour('slot'),q.num('size')
        o=''.join(screw(*[q.ctx.num(v,q.where) for v in p[:2]],r,q.ctx.num(p[2],q.where),c,s) for p in q.raw('at'))        # x, y, angle of the slot
    if k in('text','bar','around'):
        n=Node({'from':'item','lines':[{**q.d}]},q.where,q.ctx);o=''.join(s for _,s in dp.lettering(n));q.seen|=set(q.d)
    if k=='pattern':
        n=Node({a:b for a,b in q.d.items() if a!='kind'}|{'kind':q.raw('pattern')},q.where,q.ctx);n.d.pop('pattern',None);o=pattern(n);q.seen|=set(q.d)
    if k=='rotor':                                                         # winding weight: a ring segment with arms to the hub
        r1,r0,a0,a1,h=q.num('outer'),q.num('inner'),q.num('a0'),q.num('a1'),q.num('hub');c=q.colour('fill');L=q.line();w=q.num('arm')
        if a1<=a0:raise SpecError(f'{q.where}: a1 must be larger than a0 (clockwise)')
        from shapely.geometry import Polygon,LineString,Point
        A=[a0+(a1-a0)*i/48 for i in range(49)];g=Polygon([(r1*sin(D(a)),-r1*cos(D(a))) for a in A]+[(r0*sin(D(a)),-r0*cos(D(a))) for a in A[::-1]]).buffer(0)
        for a in(q.nums('arms') if q.has('arms') else [(a0+a1)/2]):g=g.union(LineString([(0,0),((r0+1)*sin(D(a)),-(r0+1)*cos(D(a)))]).buffer(w/2,cap_style='flat'))
        g=g.union(Point(0,0).buffer(h,24));g=max(g.geoms,key=lambda t:t.area) if hasattr(g,'geoms') else g
        d=''.join('M'+'L'.join(f'{f(100+x)} {f(140+y)}' for x,y in list(e.coords)[:-1])+'Z' for e in(g.exterior,*g.interiors))
        o=f'<path d="{d}" fill="{c}" fill-rule="evenodd"'+(f' stroke="{L[0]}" stroke-width="{f(L[1])}" stroke-linejoin="round"' if L[0] else '')+'/>'
        if q.raw('axle')!='none':z=q.sub('axle');o+=disc(z.num('r'),z.colour('fill'),*z.line());z.done()
    if k in('wheel','balance'):
        c=spot(q);r=q.num('r');fill=q.colour('fill');at=(100+c[0],140+c[1])
        if k=='wheel':
            o=disc(r,fill,*q.line(),at=at)
            if q.raw('teeth')!='none':n=int(q.num('teeth'));o+='<path d="'+''.join('M%s %sL%s %s'%(*map(f,P(r-.2,360*i/n,c)),*map(f,P(r-1.6,360*i/n,c))) for i in range(n))+f'" fill="none" stroke="{INK}" stroke-width=".6"/>'
            o+=disc(q.num('hub'),fill,INK,.8,at=at)
        else:                                                              # balance: open ring with two spokes
            w=q.num('width');o=disc(r,'none',INK,w+1.4,at=at)+disc(r,'none',fill,w,at=at);a=q.num('turn');o+=f'<path d="M%s %sL%s %s" fill="none" stroke="{fill}" stroke-width="{f(w*.8)}"/>'%(*map(f,P(r,a,c)),*map(f,P(r,a+180,c)))+disc(w*.9,fill,INK,.6,at=at)
    if k=='jewels':
        r=q.num('r');c,rim=q.colour('fill'),q.colour('rim');o=''.join(disc(r+.9,rim,INK,.5,at=(100+x,140+y))+disc(r,c,at=(100+x,140+y)) for x,y in[[q.ctx.num(v,q.where) for v in p] for p in q.raw('at')])
    q.done();return o
def drawing(items):return ''.join(item(q) for q in items)
