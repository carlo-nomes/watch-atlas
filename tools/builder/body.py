"""Case, lugs, crown, buttons and band. One set of numbers gives the front drawing AND the 3D parts for all other views.
x to the right, distances d along 12-6 from the centre, z = height above the back of the case. Needs the kit in watches/."""
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','watches');sys.path[:0]=[os.path.abspath(R),os.path.abspath(R+'/091')]
import kit
from common import *                       # flank, plank2, bridge, body, turned_part, Band, Bracelet, flat, free ...
from shapely.geometry import Polygon as Poly,box as Box
from shapely.ops import unary_union as union
from parts import SpecError,Node,f as fm,disc,P as at_angle
from parts import poly as pg,outline,area,rounded_box
FRONT=kit.View('front',lambda x,y,z:(x,y),(0,0,1))
def pairs(n,k):return [(n.ctx.num(a,n.where),n.ctx.num(b,n.where)) for a,b in n.raw(k)]
def curve_or_line(n,k,curved):
    """height or half width as a function of the distance, through measured points"""
    p=pairs(n,k)
    if [a for a,_ in p]!=sorted(a for a,_ in p):raise SpecError(f'{n.where}.{k}: distances must run outwards')
    return (lin if curved else plin)(p),p
def shape(pts,fill,line,w):return pg([(100+x,140+y) for x,y in pts],fill,line,w)
def stroke(d,c,w,dash=None):return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{fm(w)}"'+(f' stroke-dasharray="{dash}"' if dash else '')+' stroke-linejoin="round"/>'
def M(*p):return 'M'+'L'.join(f'{fm(100+x)} {fm(140+y)}' for x,y in p)
def four(pts):return [[(h*x,v*d) for d,x in pts] for h in(-1,1) for v in(-1,1)]
def studs(n,out,z_of=None):
    """raised blocks on links or case ends: at (distances), x, width, height, corner"""
    a,x,w,h,r=n.nums('at'),n.num('x'),n.num('width'),n.num('height'),n.num('corner');c=n.colour('fill');L=n.line();sl=''
    if n.has('slots'):                                                 # screws: one angle for each, as you read them (left, right, next row)
        A=n.nums('slots');P_=[(s*x,v*d) for v in(-1,1) for d in(a if v>0 else a[::-1]) for s in(-1,1)];k=w*.36
        if len(A)!=len(P_):raise SpecError(f'{n.where}.slots: {len(P_)} angles needed')
        sl=stroke(''.join(M((X-k*sin(D(t)),Y+k*cos(D(t))),(X+k*sin(D(t)),Y-k*cos(D(t)))) for (X,Y),t in zip(P_,A)),INK,max(.7,w*.2))
    n.done()
    return ''.join(f'<rect x="{fm(100+s*x-w/2)}" y="{fm(140+v*d-h/2)}" width="{fm(w)}" height="{fm(h)}" rx="{fm(r)}" fill="{c}"'+(f' stroke="{L[0]}" stroke-width="{fm(L[1])}"' if L[0] else '')+'/>' for v in(-1,1) for d in a for s in(-1,1))+sl

# ---------------- case ----------------
def side_marks(n,case):
    """side_lines: upright edges on the case sides at these distances from the middle. side_slots: dark openings in the crown side, for buttons"""
    P=[];out,zt,zb=case.out,case.zt,case.zb
    if n.has('side_lines') and n.raw('side_lines')!='none':
        for d in n.nums('side_lines'):
            for h in(-1,1):P.append(free(lambda V,h=h,d=d:''.join(path(pd([V.pr(h*out(d),v*d,zb(d)),V.pr(h*out(d),v*d,zt(d))],False),s=1.2) for v in(-1,1)) if h*V.v[0]>.01 else '',(h*66,0,18),('left','right')+TURN,bias=2))
    if n.has('side_slots') and n.raw('side_slots')!='none':
        for q in n.subs('side_slots'):
            a,b,lo,hi,c=q.num('d0'),q.num('d1'),q.num('low'),q.num('high'),q.colour('fill');q.done();s_=-1 if b<0 else 1;r=min(1.4,(hi-lo)/3)
            Y=[a,a+.8*s_*(1 if abs(b)>abs(a) else -1)]+[a+(b-a)*i/10 for i in range(1,10)]+[b];w=lambda y:r if y in(a,b) else 0
            P.append(free(lambda V,Y=Y,lo=lo,hi=hi,c=c,w=w:'' if V.v[0]<=.01 else path(pd([V.pr(out(abs(y)),y,hi-w(y)) for y in Y]+[V.pr(out(abs(y)),y,lo+w(y)) for y in Y[::-1]]),c,.5),(66,(a+b)/2,(lo+hi)/2),('right',)+TURN,bias=-6))
    return P
def lugs4(p,p2,inner,out,wall,top,side,under):
    """four separate lugs that start at the case wall, `wall` units from the middle. plank2 draws one strip from tip to tip, right across the case side"""
    t,l=plin(p),plin(p2);L=p[-1][0];Y=[wall+(L-wall)*i/24 for i in range(25)];o=[]
    for h in(-1,1):
        for v in(-1,1):
            a_=lambda y:(h*inner(y),v*y);b_=lambda y:(h*out(y),v*y);g=lambda Q:Q if h*v>0 else Q[::-1];T,U,O,N=[],[],[],[]
            for a,b in zip(Y,Y[1:]):
                ta,tb,la,lb=t(a),t(b),l(a),l(b);ia,ib,oa,ob=a_(a),a_(b),b_(a),b_(b)
                T.append(g([(*ia,ta),(*oa,ta),(*ob,tb),(*ib,tb)]));U.append(g([(*ib,lb),(*ob,lb),(*oa,la),(*ia,la)]))
                O.append(g([(*oa,la),(*ob,lb),(*ob,tb),(*oa,ta)]));N.append(g([(*ib,lb),(*ia,la),(*ia,ta),(*ib,tb)]))
            E=g([(*a_(L),t(L)),(*b_(L),t(L)),(*b_(L),l(L)),(*a_(L),l(L))])
            o.append(Part([(U,side,1.6),(N,under,1.6),(O,side,1.6),([E],side,1.6),(T,top,1.6)],(h*55,v*30,14),None,None,0))
    return o
class Case:
    """kind flanks: case sides that run into the lugs. kind lugs: a round case with separate lugs. kind ends: no lugs, the case runs on to the first link"""
    def __init__(s,n):
        n.raw('from');s.kind=n.pick('kind','flanks','lugs','ends','bars','wires','prism');s.front=[];s.parts=[];s.under=[];s.closed=[(0,0),(1,0),(0,1)];q=n.sub('fill');top,side,under=q.colour('top'),q.colour('side'),q.colour('under');q.done();line=n.line()
        if s.kind in('flanks','ends','bars'):
            out,p=curve_or_line(n,'sides',n.raw('curved'));s.L=p[-1][0];s.end=p[-1][1];n.seen.add('tip_width')
            zt,_=curve_or_line(n,'top',n.raw('curved') if s.kind=='bars' else s.kind=='flanks');zb,_=curve_or_line(n,'below',n.raw('curved') if s.kind=='bars' else s.kind=='flanks')
            s.zt=zt;s.out,s.zb=out,zb
            ds=sorted({0,s.L,*[a for a,_ in p],*[s.L*i/60 for i in range(61)]});right=[(out(d),-d) for d in ds[::-1]]+[(out(d),d) for d in ds[1:]]
        if s.kind=='flanks':
            s.inside=n.num('lug_gap')/2
            # the lug tip: from the last point of the side straight in to the inner edge of the lug
            inner=[(s.inside,-s.L)] if s.inside<out(s.L) else [];ring=inner+right+[(x,-y) for x,y in inner]
            root=n.num('lug_root')       # where the space between the lugs begins, hidden under the ring
            pts=[(s.inside,-root)]+ring+[(s.inside,root)];pts+=[(-x,y) for x,y in pts[::-1]]
            s.outline=Poly(pts).buffer(0);s.front.append(('case',shape(pts,top,*line)))
            w_=lambda y:max(out(y),s.inside+.2);D_=sorted({*[round(s.L*i/40,3) for i in range(41)],*[a for a,_ in p]});s.parts+=plank2([(d,zt(d)) for d in D_],[(d,zb(d)) for d in D_],s.inside,w_,w_,top,side,under,q=3)
            s.parts+=side_marks(n,s)
            q=n.sub('middle');s.closed=outline(q)
            if max(x for x,_ in s.closed)<out(0)-7:raise SpecError(f'{q.where}: it ends {out(0)-max(x for x,_ in s.closed):.0f} units inside the case sides, so the case would be open from 12 and 6. Make it nearly as wide as the case')
            s.parts.append(body(s.closed,[(0,q.num('low')),(0,q.num('high'))],under,bias=-20));q.done()
        if s.kind=='bars':                                               # two separate side bars with the closed middle of the case between them, as on a Tank
            s.inside=n.num('lug_gap')/2;q=n.sub('middle');s.closed=outline(q);lo,hi=q.num('low'),q.num('high');ml=q.line();q.done()
            s.front.append(('case-middle',shape(s.closed,top,*ml)));s.parts.append(solid([(s.closed,lo),(s.closed,hi)],side,top,1.6,bias=-6))
            for h in(1,-1):
                b=[(h*s.inside,-s.L)]+[(h*x,y) for x,y in right]+[(h*s.inside,s.L)];s.front.append(('case',shape(b,top,*line)));s.outline=Poly(b).buffer(0) if h>0 else s.outline.union(Poly(b).buffer(0))
                s.parts.append(flank(h,s.L,s.inside,(lambda y:max(out(y),s.inside+.2)),zt,zb,top,side,under,None))
            s.outline=s.outline.union(Poly(s.closed).buffer(0))
        if s.kind=='prism':                                              # straight walls and sharp corners, no lugs
            o=outline(n,dense=False);lo,hi=n.num('low'),n.num('high');cs=n.colour('corner_side') if n.has('corner_side') else side;s.closed=outline(n);s.outline=Poly(o).buffer(0);s.L=max(y for _,y in o);s.inside=min(max(x for x,y in o if abs(y-s.L)<.6),max(x for x,_ in o));s.front.append(('case',shape(o,top,*line)));G=[]
            for p_,q_ in zip(o,o[1:]+o[:1]):
                f_=[(*p_,lo),(*q_,lo),(*q_,hi),(*p_,hi)];f_=f_ if dot(normal(f_),(p_[0]+q_[0],p_[1]+q_[1],0))>0 else f_[::-1];slant=abs(p_[0]-q_[0])>.5 and abs(p_[1]-q_[1])>.5;G.append(([f_],cs if slant else side,1.6))
            t_=[(*p_,hi) for p_ in o];G.append(([t_ if normal(t_)[2]>0 else t_[::-1]],top,1.6));s.parts.append(Part(G,(0,0,(lo+hi)/2)))
        if s.kind=='wires':                                              # closed body with wire loops
            q=n.sub('body');o=outline(q);prof=pairs(q,'profile');q.done();s.outline=Poly(o).buffer(0);s.closed=o;s.front.append(('case',shape(o,top,*line)));s.parts.append(body(o,prof,side,cap=top,s=1.6,bias=-3))
            q=n.sub('wire');x,s.L,c,w,z,root=q.num('x'),q.num('reach'),q.num('corner'),q.num('thickness'),q.num('z'),q.num('root');wc=q.colour('fill');q.done();s.inside=x-w/2
            U=lambda v:[(-x,v*root),(-x,v*(s.L-c)),(-x+c*.3,v*(s.L-c*.3)),(-x+c,v*s.L),(x-c,v*s.L),(x-c*.3,v*(s.L-c*.3)),(x,v*(s.L-c)),(x,v*root)]
            for v in(-1,1):
                d=M(*U(v));s.under.append(('lug',stroke(d,INK,w+2.6)+stroke(d,wc,w)))
                fn=lambda V,v=v:(lambda d:path(d,s=w+2.6)+path(d,s=w,c=wc))(pd([V.pr(a,b,z) for a,b in U(v)],False))
                s.parts+=[free(fn,(0,v*s.L*.95,z),('top','bottom'),-2),free(fn,(0,v*s.L*.95,z),('left','right')+TURN,-90)]      # behind the case and inside the fold of the strap
        if s.kind=='ends':
            pts=right+[(-x,y) for x,y in right[::-1]];s.inside=s.end;s.outline=Poly(pts).buffer(0);s.front.append(('case',shape(pts,top,*line)))
            s.fold=None
            if n.raw('slope')!='none':        # the end of the case slopes down beyond this distance
                q=n.sub('slope');d0=q.num('from');fill=q.colour('fill');l=q.line();q.done()
                E=[d for d in ds if d>=d0]
                s.front.append(('case-ends',''.join(shape([(-out(d0),v*d0),(out(d0),v*d0)]+[(out(d),v*d) for d in E]+[(-out(d),v*d) for d in E[::-1]],fill,*l) for v in(-1,1))))
            s.top_fn=zt;s.bridge=(s.L,out,zt,zb,top,side)
        if s.kind=='lugs':
            q=n.sub('body');bo=outline(q);prof=pairs(q,'profile');s.closed=bo;s.outline=Poly(bo).buffer(0);s.parts.append(body(bo,prof,side,s=1.5,bias=-3));rr=q.num('r') if q.has('r') else None;q.done()
            zt,p=curve_or_line(n,'top',False);zb,p2=curve_or_line(n,'below',False);s.L=p[-1][0];s.inside=n.num('lug_gap')/2;wo,wp=curve_or_line(n,'lug_outside',False);root=n.num('lug_root');c=n.num('corner');wall=n.num('lug_wall') if n.has('lug_wall') else None
            li=pairs(n,'lug_inside') if n.has('lug_inside') else None;inn=plin(li) if li else (lambda y:s.inside)      # the inner edge, when the lugs come closer together towards their tips
            for h in(-1,1):
                for v in(-1,1):
                    o=([(h*inn(root),v*root)]+[(h*i_,v*d) for d,i_ in li or [] if root<d<s.L-c])+[(h*inn(s.L-c),v*(s.L-c)),(h*(s.inside+c*.3),v*(s.L-c*.3)),(h*(s.inside+c),v*s.L),(h*(wo(s.L)-c),v*s.L),(h*(wo(s.L)-c*.3),v*(s.L-c*.3)),(h*wo(s.L-c),v*(s.L-c))]+[(h*x,v*d) for d,x in wp[::-1] if root<d<s.L-c]+[(h*wo(root),v*root)]
                    s.front.append(('lug',shape(o,top,*line)));s.outline=s.outline.union(Poly(o).buffer(0))
            s.front.append(('case',disc(rr,side,*line) if rr else shape(bo,top,*line)));s.parts+=plank2(p,p2,s.inside,wo,wo,top,side,under) if wall is None else lugs4(p,p2,inn,wo,wall,top,side,under)
        if n.raw('facets')!='none':
            d=''
            for q in n.subs('facets'):
                p=pairs(q,'points')                                    # (distance, half width) along one lug, drawn four times
                if q.has('fill'):s.front.append(('case-facet',''.join(shape(g,q.colour('fill'),*q.line()) for g in four(p))))
                else:l=q.line();s.front.append(('case-facet',stroke(''.join(M(*g) for g in four(p)),*l)))
                q.done()
        if n.raw('studs')!='none':s.front.append(('case-studs',studs(n.sub('studs'),s.L)))
        q=n.sub('back');s.parts.insert(0,body(outline(q),pairs(q,'profile'),q.colour('fill'),bottom=q.colour('fill'),bias=-22));q.done()
        n.done()
    def finish(s,F):
        """parts that need the finished front drawing"""
        if s.kind!='ends':
            ids=[i for i,k in enumerate(F.kids) if k.get('data-part') in('case-facet','case-studs')]
            ids+=[i for i,k in enumerate(F.kids) if k.get('data-z')=='case']
            if ids and s.kind in('flanks','bars'):s.parts.append(lay(F,ids,lambda x,y:s.zt(y),(0,0,s.zt(0)),bias=60 if s.kind=='bars' else 0))
            return s.parts
        L,out,zt,zb,top,side=s.bridge;ids=[i for i,k in enumerate(F.kids) if k.get('data-part') in('case-ends','case-studs','case-facet')]
        ex=lambda V:on(F,ids,lambda x,y:zt(y),V) if V.v[2]>.01 else ''
        return s.parts[:1]+[bridge(L,out,zt,zb,top,side,ex)]+s.parts[1:]

# ---------------- crown and buttons ----------------
def knob(n):
    """crown or button at a clock angle. profile: [distance from the centre, half width], from the case outwards"""
    n.raw('from') if 'from' in n.d else None
    a=n.num('angle');at=tuple(n.nums('start')) if n.has('start') else (0,0);z=n.num('z');side,cap=n.colour('fill'),n.colour('cap');sh=n.pick('shape','round','six-sided','block')
    if sh=='block':
        r0,r1,w,z0,z1=n.num('inner'),n.num('outer'),n.num('width'),n.num('low'),n.num('high');n.done();p=block(a,r0,r1,w,z0,z1,side,cap,at_xy=at)
    else:
        prof=pairs(n,'profile');neck=None
        if n.has('neck'):                                                # a thinner stem in another colour: profile up to this distance
            q=n.sub('neck');e=q.num('until');c=q.colour('fill');q.done();a_=[p for p in prof if p[0]<=e];b_=[p for p in prof if p[0]>=e];neck=turned_part(a,a_[:-1] if len(a_)>2 and a_[-1][0]==a_[-2][0] else a_,z,c,c,at_xy=at,bias=-4);prof=[p for p in b_ if p[0]>e or p is b_[-1] or p==a_[-1]]
        turn=D(n.num('turn')) if sh=='six-sided' else 0;k=dict(n=6,phase=turn) if sh=='six-sided' else {};edges=None   # turn 0: a flat face to the front
        if n.raw('ridges')!='none' and sh=='six-sided':q=n.sub('ridges');edges=(q.num('inner'),q.num('outer'),q.num('width'));q.done()
        elif n.raw('ridges')!='none':q=n.sub('ridges');k.update(ridges=int(q.num('count')),rr=(q.num('inner'),q.num('outer'),max(w for d,w in prof if q.num('inner')<=d<=q.num('outer'))),lw=q.num('width'));q.done()
        ring=n.num('cap_ring') if n.raw('cap_ring')!='none' else 0;n.done();p=turned_part(a,prof,z,side,cap,at_xy=at,ring=ring,bias=-3,**k)
        if edges:                                                        # the corner lines of a six-sided crown
            i,o,w=edges;rad=lambda d:next((q0+(q1-q0)*(d-d0)/(d1-d0) for (d0,q0),(d1,q1) in zip(prof[::-1][1:],prof[::-1]) if d0<=d<=d1 and d1>d0),prof[-1][1]);dx,dy=sin(D(a)),-cos(D(a));old=p.extra
            pt=lambda d,t:(at[0]+dx*d-dy*rad(d)*cos(t),at[1]+dy*d+dx*rad(d)*cos(t),z+rad(d)*sin(t))
            def ex(V):
                q=''
                for j in range(6):
                    t=turn+j*pi/3;nn=(-dy*cos(t),dx*cos(t),sin(t))
                    if dot(nn,V.v)>.2:q+=path(pd([V.pr(*pt(i,t)),V.pr(*pt(o,t))],False),s=w)
                return q+(old(V) if old else '')
            p.extra=ex
        if neck:
            cap_=p;p=[neck,cap_]
    P_=p if isinstance(p,list) else [p]
    return P_,'<g transform="translate(100 140)" stroke-linejoin="round" stroke-linecap="round">'+''.join(q.svg(FRONT) for q in P_)+'</g>'
def guards(n):
    """crown guards or other fixed pieces beside the case: own outline and height"""
    p=pairs(n,'points');lo,hi=n.num('low'),n.num('high');c=n.colour('fill');l=n.line();n.done()
    return solid([(p,lo),(p,hi)],c,c,1.4),shape(p,c,*l),Poly(p).buffer(0)

# ---------------- band ----------------
class Strap:
    def __init__(s,n,case):
        n.raw('from');s.kind=n.pick('kind','links','leather','rubber','fabric');half,p=curve_or_line(n,'half',False);s.half=half;q=n.sub('fill');face,edge=q.colour('face'),q.colour('edge');lin_=q.colour('lining') if q.raw('lining')!='none' else None;q.done();line=n.line()
        how=n.pick('joins','end-link','pins','case-end','moulded');s.start=n.num('start');E=146.;s.front=[];s.k=dict(thick=n.num('thickness'),fill=face,edge=edge,lining=lin_)
        s.curve=smooth(pairs(n,'curve'));s.joints=[]
        ds=lambda a,b:sorted({a,b,*[d+e for d,_ in p for e in(0,.01) if a<d+e<b]})
        area_=lambda a,b:[(x*h,d) for h,D_ in((1,ds(a,b)),(-1,ds(a,b)[::-1])) for d in D_ for x in(half(d),)]
        both=lambda pts:[[(x,v*d) for x,d in pts] for v in(-1,1)];s.outline=union([Poly(g).buffer(0) for g in both(area_(s.start,E))]);g=''
        if n.has('steps'):                                             # links that get narrower step by step: [from, to, half width], outside first
            for r in n.raw('steps'):
                a,b,w=[n.ctx.num(v,n.where) for v in r]
                for h in both([(w,a),(w,b),(-w,b),(-w,a)]):g+=shape(h,face,*line)
                s.joints.append(b)
        else:
            for h in both(area_(s.start,E)):g+=shape(h,face,*line)
        rv=''
        if s.kind=='links' and n.raw('rivets')!='none':
            q=n.sub('rivets');r,o=q.num('r'),q.num('out');s.rivets=q.nums('at');c=q.colour('fill');l=q.line();q.done();s.rv=(r,c)
            rv=''.join(disc(r,c,*l,at=(100+h*(half(d)+o),140+v*d)) for v in(-1,1) for d in s.rivets for h in(-1,1))
        else:s.rivets=[]
        s.front.append(('band',f'<g>{rv}{g}</g>'))
        def rows(n):
            out=[]
            for q in n.subs('rows'):                                    # rows of links: from x to x, first and last distance, joints
                x0,x1=q.num('x0'),q.num('x1');c=q.colour('fill');l=q.line();mirror=q.raw('mirror');t=''
                if q.has('links'):                                       # separate links or beads: [from, to] each, with round corners
                    r=q.num('corner');g=[]
                    for a,b in q.raw('links'):
                        a,b=q.ctx.num(a,q.where),q.ctx.num(b,q.where);g+=[[(h*((x0+x1)/2+X),v*((a+b)/2+Y)) for X,Y in rounded_box(abs(x1-x0),b-a,r,3)] for v in(-1,1) for h in((1,-1) if mirror else (1,))]
                    q.done();out.append(('band-row','<path d="'+''.join(M(*k)+'Z' for k in g)+f'" fill="{c}"'+(f' stroke="{l[0]}" stroke-width="{fm(l[1])}" stroke-linejoin="round"' if l[0] else '')+'/>'));continue
                a,b=q.num('d0'),q.num('d1');J=q.nums('joints') if q.raw('joints')!='none' else [];q.done()
                for v in(-1,1):
                    for h in((1,-1) if mirror else (1,)):t+=shape([(h*x0,v*a),(h*x1,v*a),(h*x1,v*b),(h*x0,v*b)],c,*l)+(stroke(''.join(M((h*x0,v*j),(h*x1,v*j)) for j in J),*l) if J and l[0] else '')
                out.append(('band-row',f'<g>{t}</g>'))
            return out
        links_=s.kind=='links'
        if links_ or n.has('rows'):
            J=n.nums('joints') if n.has('joints') and n.raw('joints')!='none' else [];s.joints+=J
            if J:q=n.line();s.front.append(('band-joints',stroke(''.join(M((-half(j),v*j),(half(j),v*j)) for j in J for v in(-1,1)),q[0],1.2)))
            s.front+=rows(n)
            if links_:n.raw('studs')
        if not links_:
            if n.raw('grain')!='none':
                q=n.sub('grain');how_=q.pick('kind','crocodile','lines');c=q.colour('colour');w=q.num('width');d=''
                if how_=='crocodile':                                   # large scales between two borders, small ones along the sides
                    m,step,sm=q.num('middle')/2,q.num('scale'),q.num('small');import random;rnd=random.Random(int(q.num('seed')));a=s.start+step*.8
                    for v in(-1,1):
                        d+=''.join(M((h*m,v*(s.start+2)),(h*(m-1.5),v*E)) for h in(-1,1));y=a;i=0
                        while y<E:
                            j=rnd.uniform(-.6,.6);x=rnd.uniform(-7,7);d+=f'M{fm(100-m)} {fm(140+v*y)}Q{fm(100+x-12)} {fm(140+v*(y+1.6+j))} {fm(100+x)} {fm(140+v*(y-.4))}T{fm(100+m)} {fm(140+v*(y+.6))}'
                            x2=rnd.uniform(-9,9);d+=M((x2,v*max(s.start+.8,y-step*.97)),(x2,v*(y-.6)));y+=step*(1+j*.1)
                        y=s.start+4
                        while y<E:d+=''.join(M((h*(half(y)-1),v*y),(h*m,v*(y+1))) for h in(-1,1));y+=sm
                else:
                    for x in q.nums('at'):d+=''.join(M((x,v*s.start),(x,v*E)) for v in(-1,1))
                q.done();s.front.append(('band-grain',stroke(d,c,w)))
            if n.has('stripes'):
                for q in n.subs('stripes'):                              # coloured stripes along the band: from x to x
                    a,b=q.num('x0'),q.num('x1');c=q.colour('fill');q.done();s.front.append(('band-stripe',''.join(shape([(a,v*s.start),(b,v*s.start),(b,v*E),(a,v*E)],c,None,0) for v in(-1,1))))
                s.front.append(('band-edge',''.join(shape(h,'none',*line) for h in both(area_(s.start,E)))))
            if n.raw('stitching')!='none':
                q=n.sub('stitching');i=q.num('inset');a=q.num('start');c=q.colour('colour');w=q.num('width');dash=q.raw('dash');cross=q.raw('across');q.done()
                p_=[float(t) for t in str(dash).split()] if dash!='none' else [];on_,off_=(p_+p_)[:2] if p_ else (E,1);d=''
                if cross!='only':                                          # each stitch is its own line, so they also show as stitches in the other views
                    y=a
                    while y<E:e_=min(E,y+on_);d+=''.join(M((h*(half(y)-i),v*y),(h*(half(e_)-i),v*e_)) for h in(-1,1) for v in(-1,1));y+=on_+off_
                if cross:
                    x=-(half(a)-i)
                    while x<half(a)-i:e_=min(half(a)-i,x+on_);d+=''.join(M((x,v*a),(e_,v*a)) for v in(-1,1));x+=on_+off_
                s.front.append(('band-stitching',stroke(d,c,w)))
        s.sections=[]
        if n.has('sections'):                                            # a stretch in another material, such as a metal end piece on a rubber strap
            for q in n.subs('sections'):
                a,b=q.num('d0'),q.num('d1');c,e=q.colour('fill'),q.colour('edge');l=q.line();dp=[(q.ctx.num(u,q.where),q.ctx.num(v,q.where)) for u,v in q.raw('depth')] if q.has('depth') else [(0,s.k['thick'])];q.done();s.sections.append((a,b,e,dp));s.front.append(('band-section',''.join(shape(g,c,*l) for g in both(area_(a,b)))))
        if n.has('studs') and n.raw('studs')!='none':s.front.append(('band-studs',studs(n.sub('studs'),E)))
        n.seen.add('inside');s.inside=''
        if isinstance(n.d.get('inside'),dict):
            q=n.sub('inside');q.raw('from');s.inside=''.join(x for _,x in rows(q))+(studs(q.sub('studs'),E) if q.raw('studs')!='none' else '');q.done()
        gap=n.raw('gap');n.seen|={'stripes','grain','stitching','rows','studs','rivets','joints'};n.done();s.check(case,how,gap,n)
    def check(s,case,how,gap,n):
        """the band must reach the case. A visible space needs a measured `gap`"""
        lim=min(case.inside,min(s.half(d) for d in(s.start,s.start+5)))-.6;seen=0
        for v in(-1,1):
            win=Box(-lim,min(v*30,v*case.L),lim,max(v*30,v*case.L));open_=win.difference(union([case.outline.buffer(.05),s.outline.buffer(.05),Poly(case.cover).buffer(0)]));seen=max(seen,open_.area/(2*lim))
        if gap=='none' and seen>.12:raise SpecError(f'{n.where}: there is a space of about {seen:.1f} units between band and case. Move `start`, or give the measured `gap`')
        if gap!='none' and abs(n.ctx.num(gap,n.where)-seen)>1:raise SpecError(f'{n.where}.gap is {gap}, but the drawing has {seen:.1f}')
        if how in('end-link','pins','moulded') and s.half(s.start+3)>case.inside+.6:raise SpecError(f'{n.where}: the band is wider ({s.half(s.start+3)*2:.1f}) than the space between the lugs ({case.inside*2:.1f})')
    def parts(s,F):
        ids=[i for i,k in enumerate(F.kids) if (k.get('data-part') or '').startswith('band') or k.get('data-z')=='band'];B=Bracelet(s.curve,s.half,front=F,pattern=ids,joints=sorted(set(s.joints)),**s.k);o=B.parts()
        for a,b,e,dp in s.sections:                                       # its side, at these depths below the face
            def sd(V,a=a,b=b,e=e,dp=dp):
                h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0;o_=''
                if not h:return ''
                D_=[a+(b-a)*i/8 for i in range(9)]
                def at(d,t):k=B.z(d+.5)-B.z(d-.5);l=hypot(1,k);return d+k/l*t,B.z(d)-t/l
                for v in(-1,1):
                    for u,w in dp:Q=[at(d,u) for d in D_]+[at(d,w) for d in D_[::-1]];o_+=path(pd([V.pr(h*s.half(max(a,min(b,y))),v*y,z) for y,z in Q]),e,1)
                return o_
            o.append(free(sd,(0,0,300),('left','right')+TURN,bias=300))
        if s.rivets:
            r,c=s.rv
            def rv(V):
                h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
                return ''.join(path(pd([V.pr(h*s.half(y),v*y+r*1.1*cos(i*pi/8),B.z(y)-s.k['thick']/2+r*1.1*sin(i*pi/8)) for i in range(16)]),c,.9) for v in(-1,1) for y in s.rivets if y<kit.END-2) if h else ''
            o.append(free(rv,(0,0,300),('left','right')+TURN,bias=300))
        return o
