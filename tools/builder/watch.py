"""A whole watch from its spec: front.svg, back.svg (own drawing for the back), sheet and turn parts.
In watches/NNN/model.py:   from watch import *; parts=make(__file__)   and under __main__: finish(__file__,parts,back='...svg around 0,0...')"""
import os,sys;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from build import load,build,svg
from body import *
from parts import SpecError,Node,outline
from backparts import drawing
def make(file,spec=None):
    folder=os.path.dirname(os.path.abspath(file));n=os.path.basename(folder);S=load(spec or folder+'/spec.yaml')
    try:O=build(S)
    except SpecError as e:sys.exit(f'{n}/spec.yaml: {e}')
    out=svg([g for k in O for g in O[k]]);open(folder+'/front.svg','w').write(out);return solids(kit.Front(folder+'/front.svg'),dict(build.solid),S)
def solids(F,B,S):
    ids=lambda *k:[i for i,e in enumerate(F.kids) if any((e.get('data-part') or '')==p or (e.get('data-part') or '').startswith(p+'-') for p in k)]
    C,H=B['case'],B['heights'];P=C.finish(F)+B['knobs'];H.raw('from')
    if H.raw('ring')!='none':
        q=H.sub('ring')
        if q.has('low'):P+=angular(q,S)                                  # a ring with corners: its outline comes from the ring layers
        else:t=q.raw('teeth');P.append(body(outline(q),pairs(q,'profile'),q.colour('fill'),knurl=0 if t=='none' else int(t),cap=q.colour('cap'),layer=1))
        on_ring=ids('ring')+[i for i,e in enumerate(F.kids) if e.get('data-z')=='ring'];hollow=isinstance(q.raw('face'),list)
        slope=[i for i,e in enumerate(F.kids) if e.get('data-z')=='slope']
        if slope:                                                       # artwork that lies on the sloping ring
            r=q.num('r');pr=sorted((r+a,b) for a,b in pairs(q,'profile'));P.append(lay(F,slope,lambda x,y:plinr(pr,hypot(x,y)),(0,0,20),layer=1,bias=350))
        on_ring=sorted(i for i in on_ring if i not in slope)
        if hollow and q.has('r'):                                       # a ring that rises towards the glass: its slope also shows from the side
            r=q.num('r');e=pairs(q,'profile')[-1];up=[(float(d)-r,float(b)) for d,b in sorted(q.raw('face'),reverse=True) if float(b)>e[1]+.05]
            if up:P.append(body(outline(q),[e]+up,q.colour('cap'),layer=1,views=SIDES))
        if hollow:fz=sorted((float(a),float(b)) for a,b in q.raw('face'));P.append(lay(F,on_ring,lambda x,y:plinr(fz,hypot(x,y)),(0,0,0),layer=2,bias=300))      # a ring that sinks (or rises) towards the glass: [distance, height]
        else:P.append(fl(F,on_ring,q.num('face'),0))
        q.done()
    z=z_dial=H.num('dial');faces=[i for i,e in enumerate(F.kids) if e.get('data-z') not in('slope','ring','band','case') and e.get('data-part')!='magnifier' and i not in ids('band','case','lug','crown','guard','ring')]
    P.append(fl(F,faces,z,1))
    lens=ids('magnifier')
    if lens:P.append(fl(F,lens,H.num('magnifier'),2))
    if H.raw('glass')!='none':
        q=H.sub('glass');o,p=outline(q),pairs(q,'profile');r=q.num('r') if q.has('r') else 0;q.done();full=p
        top=max([float(b) for _,b in S['heights']['ring']['face']]) if isinstance(S['heights']['ring'],dict) and isinstance(S['heights']['ring'].get('face'),list) else None
        if isinstance(S['heights']['ring'],dict) and 'profile' in S['heights']['ring']:
            rim=max([float(b) for _,b in S['heights']['ring']['profile']]+([top] if top else []))
            if p[0][1]>rim+.05:raise SpecError(f'heights.glass starts at {p[0][1]}, above the ring ({rim}): it would float. Start it at the ring, or lower.')
        if top and p[0][1]<top<p[-1][1]:g=lin([(b,a) for a,b in p]);p=[(g(top),top)]+[x for x in p if x[1]>top]      # in a hollow ring the foot of the glass is hidden behind the rim
        P.append(body(o,p,GL,s=1.2,layer=1,views=SIDES,bias=5))
        if r and full[-1][1]-full[0][1]>4:P.append(clear(r-.2,full[:-1]))             # a high glass also shows in the turned views
    if H.has('floor'):                                                      # closed top of the case under the ring, and the wall from there to the band (turned views)
        q=H.sub('floor');o=outline(q);z=q.num('at');c=q.colour('fill')
        P.append(free(lambda V,o=o,z=z,c=c:path(pd([V.pr(x,y,z) for x,y in o]),c,1.7),(0,0,5),TURN,bias=-60))
        if q.raw('wall')!='none':
            w=q.sub('wall');hw,y0,y1,z1,wc=w.num('half'),w.num('start'),w.num('end'),w.num('low'),w.colour('fill');w.done()
            P.append(free(lambda V:''.join(path(pd([V.pr(x,v*y,h) for x,y,h in((-hw,y0,z),(hw,y0,z),(hw,y1,z1),(-hw,y1,z1))]),wc,0) for v in(-1,1)),(0,0,4),TURN,bias=-61))
        q.done()
    if H.has('sunk'):                                                       # a dial deep below the ring: the opening of the ring cuts it off, the inner wall shows at the far side (turned views)
        import zlib
        q=H.sub('sunk');R,wc=q.num('r'),q.colour('wall');q.done();f=S['heights']['ring']['face'];f=max(b for _,b in f) if isinstance(f,list) else f
        d=next(p for p in P if p.views==TURN and p.at[2]==z_dial and p.layer==2)
        def cut(V,draw=d.extra):
            hole=pd([V.pr(R*sin(2*pi*i/90),-R*cos(2*pi*i/90),f) for i in range(90)]);k='o'+format(zlib.crc32(hole.encode()),'x')
            return f'<clipPath id="{k}"><path d="{hole}"/></clipPath>'+path(hole,wc,0)+f'<g clip-path="url(#{k})">{draw(V)}</g>'+path(hole,s=1)
        d.extra=cut
    H.done();return P+B['band'].parts(F)
def angular(q,S):
    L=[l for l in S['ring']['layers'] if 'corners' in l]
    if len(L)<2:raise SpecError('heights.ring.low needs two ring layers with corners: the outer edge and the flat top')
    def out(l,m=8):
        C=[tuple(map(float,p)) for p in l['corners']];o=[]
        for a,b in zip(C,C[1:]+C[:1]):
            c=((a[0]+b[0])/2,(a[1]+b[1])/2);r=hypot(*c);k=1 if l['bulge']=='none' else (2*l['bulge']-r)/r;c=(c[0]*k,c[1]*k)
            o+=[tuple((1-t)**2*a[j]+2*t*(1-t)*c[j]+t*t*b[j] for j in(0,1)) for t in(i/m for i in range(m))]
        return C,o
    (Ca,A),(Cb,B)=out(L[0]),out(L[1]);lo,sh,hi=q.num('low'),q.num('shoulder'),q.num('face');side,edge=q.colour('fill'),q.colour('edge')
    def ex(V):                                                          # the corner lines
        o=''
        for (x,y),(u,v) in zip(Ca,Cb):
            r=hypot(x,y);d=(x/r,y/r,0);e=(x/r,y/r,.9 if V.v[2]>.01 else 0)
            o+=lines([((x,y,lo),(x,y,sh),d),((x,y,sh),(u,v,hi),e)],V,1)
        return o
    seam=[(x*.97,y*.97) for x,y in A]
    return [solid([(seam,lo-2.5),(seam,lo)],'#26282c',None,1.2,layer=1,at=(0,0,0)),solid([(A,lo),(A,sh),(B,hi)],edge,side,1.7,layer=1,at=(0,0,10),extra=ex)]
def plinr(p,r):
    if r<=p[0][0]:return p[0][1]
    for (a,u),(b,v) in zip(p,p[1:]):
        if a<=r<=b and b>a:return u+(v-u)*(r-a)/(b-a)
    return p[-1][1]
def fl(F,ids,z,o=0):p=flat(F,ids,z);p.bias=300+100*o;return p
def clear(R,prof,fill='#d9e6ec'):
    def fn(V):
        Q=[Polygon([V.pr(x,y,z) for x,y in circle(R+d,72)]) for d,z in prof];U=Q[0]
        for a,b in zip(Q,Q[1:]):U=unary_union([U,a.union(b).convex_hull])
        return geom(U,fill,1.1)
    p=free(fn,(0,0,prof[-1][1]),TURN,120);p.layer=1;return p
def finish(file,parts,back=None):
    """back.svg and sheet. The back comes from `back` in the spec, or from an own drawing around 0,0"""
    n=int(os.path.basename(os.path.dirname(os.path.abspath(file))));F=kit.Front(f'{n:03d}/front.svg');S=load(os.path.dirname(os.path.abspath(file))+'/spec.yaml');strap=''
    if back is None:strap,back=back_art(S)
    if isinstance(S['band'].get('inside'),dict):                         # links that look different on the inside
        build(S);strap=F.xml([i for i,e in enumerate(F.kids) if e.get('data-part') in('band','band-joints')])+'<g transform="translate(-100 -140)">'+build.solid['band'].inside+'</g>'
    write_back(n,mirrored(F,bool(strap),S['band'].get('inside')=='plain'),back,F,before=strap);kit.sheet(n,parts)
def mirrored(F,strap,plain=False):
    """front elements that also show from behind. plain: a bracelet whose links are flat inside"""
    wires=strap and (F.kids[0].get('data-part')=='lug')                      # wire loops stand first and are drawn with the strap
    return [i for i,e in enumerate(F.kids) if (e.get('data-part') or '').split('-')[0] in(('case','lug','crown','guard') if strap else ('band','case','lug','crown','guard')) and e.get('data-part') not in('case-facet','case-ends','case-studs') and not(plain and (e.get('data-part') or '').startswith('band-') and e.get('data-part')!='band-joints') and not (wires and e.get('data-part')=='lug')]
def back_art(S):
    from build import Ctx
    c=Ctx(float(S['mm']),S['colours']);c.watch=S['watch'];n=Node(S['back'],'back',c);n.raw('from');b=drawing(n.subs('items'));strap=''
    if S['band']['kind'] not in('links','chain') and n.raw('strap')!='none':                                       # underside of the strap, folded round the pin
        q=n.sub('strap');B=S['band'];h=(lin if B.get('curved') else plin)([(float(a),float(b_)) for a,b_ in B['half']]);col=lambda k:c.colour(B['fill'][k] if B['fill'][k]!='none' else B['fill']['face'],'band.fill');strap=strap_back(float(B['start']),h,col('lining'),col('face'),fold=q.num('fold'),stitch=None if q.raw('stitching')=='none' else q.colour('stitching'));q.done()
        if S['case']['kind']=='wires':                                    # the leather is folded round the wire
            build(S);C=build.solid['case'];strap='<g transform="translate(-100 -140)">'+''.join(x for _,x in C.under)+'</g>'+strap
    if S['band']['kind']=='chain':build(S);strap=build.solid['band'].back()      # a chain is no mirror image of its front
    n.done();return strap,f'<g transform="translate(-100 -140)">{b}</g>'
