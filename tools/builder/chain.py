"""Chain bands. Example: watches/142/spec.yaml"""
from body import *
from shapely.geometry import box,Polygon,LineString
class Chain:
    """band kind chain: a repeat of free shapes, drawn for the chain at the lower left and mirrored, with its own side view (links, leather) and its own view from behind"""
    kind='chain'
    def __init__(s,n,case):
        n.raw('from');n.pick('kind','chain');num=n.ctx.num;pt=lambda k,q:[(num(a,q.where),num(b,q.where)) for a,b in q.raw(k)]
        s.per,s.t=n.num('period'),n.num('thickness');s.curve=smooth(pt('curve',n));s.sil=smooth(pt('silhouette',n)+pt('silhouette',n)[:1],3);s.under=n.ctx.colours['shade'];s.S=[]
        one=lambda q,k:[(smooth(pt('points',q)+pt('points',q)[:1],3),q.colour('fill'),*q.line(),k)]+([(smooth(pt('light',q),3),None,n.ctx.colours['light'],1.7,k)] if q.has('light') else [])
        for k in(1,0):                                                     # the repeat lies under the links before it
            for q in n.subs('shapes'):s.S+=[(([(x,d+k*s.per) for x,d in P]),*r) for P,*r in one(q,k)]
        s.S+=one(n.sub('first'),0);s.leather=n.ctx.colours['leather']
        D_=[60+.5*i for i in range(181)];z=plin(s.curve);acc=[0]
        for a,b in zip(D_,D_[1:]):acc.append(acc[-1]+hypot(b-a,z(b)-z(a)))
        base=plin(list(zip(D_,acc)))(70.6);s.arc=plin([(d,a-base) for d,a in zip(D_,acc)]);s.dist=plin([(a-base,d) for d,a in zip(D_,acc)])   # distance from the centre <-> length along the chain
        q=n.sub('side');s.side=q;q.pairs=lambda k:pt(k,q);w=q.num('width')/2;q.links=[tuple(num(a,q.where) for a in r) for r in q.raw('links')]
        q.oval=lambda L:[((L-w if cos(t)>0 else w-L)+w*cos(t),w*sin(t)) for t in(2*pi*i/40 for i in range(40))]
        s.rear=[r[:4] for q in n.subs('behind') for r in one(q,0)];n.seen|={'side'};n.done()
        s.all=[(s.sil,s.under,INK,1.4,0)]+s.S
        s.front=[('band','<g stroke-linejoin="round" stroke-linecap="round">'+''.join(s.put(lambda x,d,h=h,v=v:(100+h*x,140+v*d)) for v in(-1,1) for h in(1,-1))+'</g>')]
    def put(s,pr,end=149,a=0):
        o=''
        for P,fill,c,w,_ in s.all:
            if fill is None:
                L=LineString(P).intersection(box(-60,a,0,end));o+=path(pd([pr(x,d) for x,d in L.coords],False),c=c,s=w) if L.length>1 and L.geom_type=='LineString' else '';continue
            g=Polygon(P).buffer(0).intersection(box(-60,a,0,end))
            for q in getattr(g,'geoms',[g]):
                if q.geom_type=='Polygon' and q.area>.4:o+=path(pd([pr(x,d) for x,d in list(q.exterior.coords)[:-1]]),fill,w,c)
        return o
    def at(s,d,e):
        """point at distance d along 12-6 and depth e below the outer face: (distance, height)"""
        B=plin(s.curve);k=B(d+.5)-B(d-.5);l=hypot(1,k);return d+k/l*e,B(d)-e/l
    def parts(s,F):return [Part([],(0,v*97,14),None,lambda V,v=v:s.svg(V,v)) for v in(-1,1)]
    def svg(s,V,v):
        h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0;E=124;q=s.side;o=''
        def side(x):
            """the chain from the side: the leather winds from the outer to the inner face, the links lean to and fro over it"""
            P=lambda a,e:(lambda r:V.pr(x,v*r[0],r[1]))(s.at(s.dist(a),e));top=s.along(E);w=q.num('leather_width')
            def put(g,fill,b):return ''.join(path(pd([P(a,e) for a,e in list(k.exterior.coords)[:-1]]),fill,b) for k in getattr(g,'geoms',[g]) if k.geom_type=='Polygon' and k.area>3)
            cut=box(-1,-30,top,60);r=put(LineString([(-1,9),(top,9)]).buffer(9,cap_style='flat').intersection(cut),s.under,1.2)+put(LineString(smooth(q.pairs('leather'))).buffer(w/2,cap_style='flat').intersection(cut),s.leather,1.4)
            for far in(True,False):                                        # the half of every link that lies behind leans the other way
                for c,L,e,t in q.links[::-1]:
                    t=D(-t if far else t);k=Polygon([(c+cos(t)*u-sin(t)*w_,e+sin(t)*u+cos(t)*w_) for u,w_ in q.oval(L)]);r+=put(k.intersection(cut),q.colour('far' if far else 'fill'),1.3)
                    l=LineString([(c+cos(t)*u,e-1.6+sin(t)*u) for u in(-.6*L,-.3*L,0,.3*L,.6*L)]).intersection(box(1,-30,top-1.5,60))
                    if not far and l.length>3 and l.geom_type=='LineString':r+=path(pd([P(a,e_) for a,e_ in l.coords],False),c='#f3d9a6',s=1.5)
            return r
        top=lambda k,x,d:(lambda r:V.pr(k*x,v*r[0],r[1]))(s.at(d,0))
        if abs(V.v[0])>.99:return side(h*35)
        if V.v[2]>.01:
            for k in(-h,h):                                                # far chain first. Each: its side, then its face
                if k==h:o+=side(h*33)
                o+=s.put(lambda x,d,k=k:top(-k,x,d),E)
            return o
        if V.v[1]*v>.5:return ''.join(s.put(lambda x,d,k=k:top(k,x,d),E,70.6) for k in(1,-1))
        return ''
    def along(s,d):return s.arc(d)
    def back(s):
        """the chain as it looks from behind, from its own points. Drawn around 0,0"""
        o=''
        for v in(-1,1):
            for h in(1,-1):
                pr=lambda x,d:(h*x,v*d);o+=path(pd([pr(x,d) for x,d in s.sil]),s.under,1.4)
                for P,fill,c,w in s.rear:
                    if fill is None:o+=path(pd([pr(x,s.dist(a)) for x,a in P],False),c=c,s=w)
                    else:o+=path(pd([pr(x,s.dist(a)) for x,a in P]),fill,w,c)
        return f'<g stroke-linejoin="round" stroke-linecap="round">{o}</g>'
