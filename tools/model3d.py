"""3D file of a watch. python3 tools/model3d.py 1 [4 ...]
Runs watches/NNN/model.py, takes the same parts as tools/turn.py and writes watches/NNN/model.glb: a standard 3D file (glTF 2.0) that
site/three-d.js shows on the watch page. Nothing is drawn by hand here:
  solids            the faces of every kit part, in their own colours
  flat artwork      pictures of the front drawing at the height the model gives them; every hand with a data-part lies above the dial
  band              the outer face of the Band, with its pattern
  back              back.svg, projected on everything that faces the wrist
  lines and spots   what parts draw by themselves (ridges, joints, slots): see probe()
Made for five watches so far. A new one needs a look at all sides before it goes on the site."""
import io,json,math,os,re,runpy,struct,sys
import numpy as np
R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'watches')
Q=128                                                                   # positions are whole numbers of 1/128 unit
PX=9                                                                    # picture points per unit, before the longest side is limited
SIDES={'left','right','top','bottom'}
def load(n):
    """the parts of model.py, each with a note (.rec) of how it was made"""
    d=f'{n:03d}';spec=os.path.exists(f'{R}/{d}/spec.yaml');sys.path[:0]=[f'{R}/{d}',R,os.path.join(os.path.dirname(R),'tools','builder') if spec else f'{R}/001'];os.chdir(R);import kit
    kit.f1=lambda v:'%.4f'%v
    kit.pd=lambda P,close=True:'M'+'L'.join(f'{x:.4f} {y:.4f}' for x,y in P)+('Z' if close else '')
    flat=kit.flat
    def flat_(front,which,z,*a,**k):p=flat(front,which,z,*a,**k);p.rec=('flat',front,which,lambda x,y:z);return p
    kit.flat=flat_;bp=kit.Band.parts
    def parts_(s,*a,**k):
        P=bp(s,*a,**k)
        for p,v in zip(P,(-1,1)):p.rec=('band',s,v)
        return P
    kit.Band.parts=parts_
    def note(m,k,f_):                                                    # the module keeps its function, which now also says what it made
        if hasattr(m,k):
            g=getattr(m,k)
            def w(*a,**q):p=g(*a,**q);r=f_(a,q);p.__dict__.update(rec=r) if r else None;return p
            setattr(m,k,w)
    art=lambda a,q:None if q.get('keep') else ('flat',a[0],a[1],a[2])
    if spec:
        sys.path.insert(3,f'{R}/091');import common;note(common,'lay',art);import watch;note(watch,'clear',lambda a,q:('skip',))
    else:import parts as own;note(own,'drape',art);note(own,'dome',lambda a,q:('skip',))
    cap={};kit.sheet=lambda n_,parts,label='':None;sys.argv=[f'{R}/{d}/model.py']
    keep={f:open(f'{R}/{d}/{f}').read() for f in('front.svg','back.svg','sheet.svg')}
    try:g=runpy.run_path(f'{R}/{d}/model.py',run_name='model');cap['parts']=g['parts']
    finally:
        for f,t in keep.items():
            if open(f'{R}/{d}/{f}').read()!=t:open(f'{R}/{d}/{f}','w').write(t)
    return kit,cap['parts']
# ---------------- geometry ----------------
def unit(v):l=np.linalg.norm(v);return v/l if l>1e-12 else v
def newell(P):P=np.asarray(P,float);return np.cross(P,np.roll(P,-1,0)).sum(0)
def triangles(P,hole=None):
    """a flat outline as triangles, with the same facing. hole = polygon in x,y that is left out (only for faces that lie level)"""
    from shapely import constrained_delaunay_triangles as cdt
    from shapely.geometry import Polygon
    P=[tuple(map(float,p)) for p in P];P=[p for i,p in enumerate(P) if max(abs(a-b) for a,b in zip(p,P[i-1]))>1e-6]
    if len(P)<3:return []
    if len(P)==3 and hole is None:return [P]
    n=newell(P);a=int(np.argmax(abs(n)));o=[i for i in range(3) if i!=a]
    if abs(n[a])<1e-7:return []
    g=Polygon([(p[o[0]],p[o[1]]) for p in P]);g=g if g.is_valid else g.buffer(0)
    if hole is not None:g=g.difference(hole)
    at={(round(p[o[0]],6),round(p[o[1]],6)):p for p in P};out=[];c=np.mean(P,0)
    def lift(x,y):
        p=at.get((round(x,6),round(y,6)))
        if p:return p
        q=[0,0,0];q[o[0]],q[o[1]]=x,y;q[a]=c[a]-(n[o[0]]*(x-c[o[0]])+n[o[1]]*(y-c[o[1]]))/n[a];return tuple(q)
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='Polygon' or q.area<1e-6:continue
        for t in cdt(q).geoms:
            T=[lift(*p) for p in list(t.exterior.coords)[:3]];out.append(T if np.dot(newell(T),n)>=0 else T[::-1])
    return out
def untwist(faces):
    """the sloping side between two outlines with corners in different places: the kit pairs their points one by one, which twists the faces
    near the corners. When both outlines are convex, the flat faces of the body around them are the true shape"""
    from shapely.geometry import Polygon,MultiPoint
    from itertools import combinations
    Z=sorted({round(p[2],4) for f_ in faces for p in f_})
    if len(faces)<12 or len(Z)!=2 or any(abs(newell(f_)[2])>.999*np.linalg.norm(newell(f_)) for f_ in faces):return faces
    V=[];C=[]
    for z in Z:
        P=[tuple(p[:2]) for f_ in faces for p in f_ if abs(p[2]-z)<1e-3];h=MultiPoint(P).convex_hull
        if h.geom_type!='Polygon' or max(h.exterior.distance(q) for q in MultiPoint(P).geoms)>.5:return faces
        h=h.simplify(.08);K=list(h.exterior.coords)[:-1];C.append(K);V+=[(*p,z) for p in K]
    if max(map(len,C))>20 or len(C[0])==len(C[1]):return faces
    V=np.array(V);seen={}
    for i,j,k in combinations(range(len(V)),3):
        n=np.cross(V[j]-V[i],V[k]-V[i]);l=np.linalg.norm(n)
        if l<1e-9 or len({V[a][2] for a in(i,j,k)})<2:continue
        d=(V-V[i])@(n/l)
        if d.max()>1e-2:n,d=-n,-d
        if d.max()<1e-2:seen.setdefault(frozenset(np.flatnonzero(abs(d)<1e-2)),n/l)
    out=[]
    for S_,n in seen.items():
        if any(S_<o for o in seen):continue
        P=V[sorted(S_)];c=P.mean(0);u=unit(P[0]-c);w=np.cross(n,u);out.append([tuple(p) for p in sorted(P,key=lambda p:math.atan2((p-c)@w,(p-c)@u))])
    return out
def heights(T):
    """H(x,y,z): height of the surface facing the viewer that lies nearest to z at x,y; None beside the watch or when it is far off"""
    T=np.array(T,float);n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);T,n=T[n[:,2]>1e-6],n[n[:,2]>1e-6]
    def H(x,y,z):
        e=np.stack([(T[:,(i+1)%3,0]-T[:,i,0])*(y-T[:,i,1])-(T[:,(i+1)%3,1]-T[:,i,1])*(x-T[:,i,0]) for i in range(3)]);k=(e>=-1e-6).all(0)
        if not k.any():return None
        h=T[k,0,2]-(n[k,0]*(x-T[k,0,0])+n[k,1]*(y-T[k,0,1]))/n[k,2];h=h[np.argmin(abs(h-z))];return float(h) if abs(h-z)<9 else None
    return H
def distance(T):
    """how far a point lies from the nearest of all triangles, and which way that one faces. look = only triangles that face this way"""
    T=np.array(T,float);A,B,C=T[:,0],T[:,1],T[:,2];n=np.cross(B-A,C-A);l=np.linalg.norm(n,axis=1,keepdims=True);k=l[:,0]>1e-9;A,B,C,n=A[k],B[k],C[k],(n/np.maximum(l,1e-12))[k]
    def d(p,look=None):
        p=np.asarray(p,float);h=((p-A)*n).sum(1);q=p-h[:,None]*n;inside=np.ones(len(A),bool);e=np.full(len(A),1e9)
        for a,b in((A,B),(B,C),(C,A)):
            s=b-a;inside&=(np.cross(s,q-a)*n).sum(1)>=-1e-9;t=(((p-a)*s).sum(1)/np.maximum((s*s).sum(1),1e-12)).clip(0,1);e=np.minimum(e,np.linalg.norm(a+t[:,None]*s-p,axis=1))
        e=np.where(inside,abs(h),e)
        if look is not None:e=e+np.where(n@look>.02,0,1e6)
        i=int(np.argmin(e+1e-3*(0 if look is None else -(n@look))));return float(e[i]),n[i]
    return d
def normals(T,deg=32):
    """one direction per corner: rounded over faces that differ less than deg, sharp over the rest"""
    n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);u=n/np.linalg.norm(n,axis=1,keepdims=True);at={};K=np.round(T*100).astype(int);lim=math.cos(math.radians(deg))
    for i in range(len(T)):
        for c in range(3):at.setdefault(tuple(K[i,c]),[]).append(i)
    N=np.zeros_like(T)
    for i in range(len(T)):
        for c in range(3):A=np.array(at[tuple(K[i,c])]);N[i,c]=unit(n[A[u[A]@u[i]>lim]].sum(0))
    return N
def probe(kit,p,behind=False):
    """lines and spots that a part draws by itself. The same drawing is asked for twice from one side, with two different ways of putting
    a point on the page; from the two answers follows where every point lies in space. Returns (lines, spots, what was not understood)"""
    if p.extra is None or getattr(p,'rec',None):return [],[],0
    L={};S={};odd=0;c,k=math.cos(math.radians(30)),math.sin(math.radians(30))
    for name,v,t in(('turned30',(k,0,c),30),('turned30',(-k,0,c),-30),('right',(1,0,0),None),('left',(-1,0,0),None),('top',(0,-1,0),None),('bottom',(0,1,0),None))+((('turned30',(k,0,-c),None),('turned30',(-k,0,-c),None)) if behind else ()):
        if p.views and name not in p.views:continue
        A=[]
        for m in(.6,1.6):
            s=p.extra(kit.View(name,lambda x,y,z,m=m:(x+m*z,y+.7*z),v,t));A.append(re.findall(r'<(\w+)([^>]*)>',s))
        if [e for e,_ in A[0]]!=[e for e,_ in A[1]]:odd+=1;continue
        for (e,a),(_,b) in zip(*A):
            if e!='path':odd+=e not in('g','defs');continue
            at=dict(re.findall(r'([\w-]+)="([^"]*)"',a));d2=dict(re.findall(r'([\w-]+)="([^"]*)"',b))['d']
            if re.search('[A-KN-Ya-y]',at['d']):odd+=1;continue
            for x,y in zip(re.findall('M([^MZ]*)(Z?)',at['d']),re.findall('M([^MZ]*)(Z?)',d2)):
                P=np.array([q.split() for q in x[0].split('L')],float);P2=np.array([q.split() for q in y[0].split('L')],float)
                if P.shape!=P2.shape:odd+=1;continue
                z=P2[:,0]-P[:,0];P=np.stack([P[:,0]-.6*z,P[:,1]-.7*z,z],1);fill=at.get('fill','none');w=float(at.get('stroke-width',0))
                if fill!='none':S.setdefault((fill,tuple(np.round(P.mean(0),1)),round(float(np.abs(newell(P)).sum()),0)),(P,np.array(v),fill))
                if 'stroke' in at and w:
                    for q,r in zip(P,np.roll(P,-1,0) if x[1] else P[1:]):
                        key=tuple(sorted([tuple(np.round(q,1)),tuple(np.round(r,1))]))
                        if np.linalg.norm(q-r)>.05:L.setdefault((key,at['stroke']),(q,r,np.array(v),w,at['stroke'],len(S)))
    return [(*l[:5],.12+.05*l[5] if S else .18) for l in L.values()],list(S.values()),odd       # the last number: how far above the surface, so that what is drawn later lies on top
# ---------------- pictures ----------------
def picture(svg,box,px,under=None):
    """svg around 0,0 as RGBA, box=(x0,y0,x1,y1)"""
    import cairosvg
    from PIL import Image
    x0,y0,x1,y1=box;w,h=round((x1-x0)*px),round((y1-y0)*px);S=2
    s=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="{x0} {y0} {x1-x0} {y1-y0}" width="{w*S}" height="{h*S}">{svg}</svg>'
    im=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=w*S,output_height=h*S))).convert('RGBA')
    if under:b=Image.new('RGBA',im.size,under);b.alpha_composite(im);im=b
    return im.resize((w,h),Image.LANCZOS)
def spread(im):
    """colours run on past the edge of the drawing, so that no background shows along an outline"""
    import cv2
    a=np.array(im);rgb=a[...,:3].astype(np.float32);m=(a[...,3]>200).astype(np.float32);o=rgb*m[...,None];W=m.copy();k=3
    for _ in range(9):
        bl,bw=cv2.blur(o,(k,k)),cv2.blur(W,(k,k));t=(W<.5)&(bw>1e-4);o[t]=bl[t]/bw[t][:,None];W[t]=1;k=k*2+1
    from PIL import Image
    return Image.fromarray(o.clip(0,255).astype(np.uint8))
def webp(im,q=82):b=io.BytesIO();im.save(b,'WEBP',quality=q,alpha_quality=90,method=6);return b.getvalue()
# ---------------- the watch ----------------
def build(n):
    kit,parts=load(n);d=f'{n:03d}';from shapely.geometry import Polygon,MultiPolygon,box as Box
    from shapely.ops import unary_union
    G={};T3={};odd=0                                                    # (part, material) -> triangles; material -> (box, picture, see-through)
    add=lambda part,mat,T:G.setdefault((part,mat),[]).extend(T)
    hexa=lambda c:c if re.fullmatch('#[0-9a-fA-F]{6}',c) else '#'+''.join(x*2 for x in c[1:4])
    front=next(p.rec[1] for p in parts if getattr(p,'rec',(0,))[0]=='flat');defs=''.join(kit.ET.tostring(k,encoding='unicode') for k in front.root.iter(kit.NS+'defs'))
    END=kit.END;V=kit.View('front',None,(0,0,1))
    # flat artwork, in the order in which the drawing puts it down
    flats=[]
    for p in sorted([p for p in parts if getattr(p,'rec',(0,))[0]=='flat'],key=lambda p:p.key(V)):
        _,F,which,zf=p.rec;ids=list(range(which[0],which[1]+1)) if isinstance(which,tuple) else list(which);ids=[i for i in ids if F.kids[i].tag!=kit.NS+'defs'];run=[]
        for i in ids:                                                   # the dial first, then every hand by itself
            h=(F.kids[i].get('data-part') or '').startswith('hand')
            if run and h==run[-1][0] and (not h or F.kids[i].get('data-part')==run[-1][2]):run[-1][1].append(i)
            else:run.append((h,[i],F.kids[i].get('data-part')))
        k=0
        for h,ii,name in run:
            k+=h and ii!=run[0][1];flats.append([F,ii,zf,k,name if h else None])
    art=[]
    for F,ids,zf,up,name in flats:
        g=[]
        for pts,cl,fl,st,w in F.shapes(ids):
            if fl and len(pts)>2:q=Polygon(pts).buffer(0);g.append(q.buffer(w/2) if st else q)
            elif st:g.append(kit.LineString(pts+pts[:1] if cl else pts).buffer(w/2))
        txt=any(True for i in ids for _ in F.kids[i].iter(kit.NS+'text'));g=unary_union(g) if g else Box(-60,-60,60,60)
        if txt and not g.area>900:g=unary_union([g,g.envelope.buffer(6)])
        art.append([F,ids,zf,up,name,g.buffer(.25).simplify(.05)])
    z_=lambda a:(lambda c:a[2](c.x,c.y))(a[5].representative_point())
    sunk=[]                                                             # (outline, height) of artwork that lies below something drawn before it
    for i,a in enumerate(art):
        solid=Polygon(max(getattr(a[5],'geoms',[a[5]]),key=lambda q:q.area).exterior)
        if solid.area>900 and not a[4]:sunk.append((solid.buffer(-.35),z_(a),i))
    def hole_for(z,before):
        H=[h for h,zh,i in sunk if zh<z-.15 and i>before];return unary_union(H) if H else None
    for i,(F,ids,zf,up,name,g) in enumerate(art):
        z=z_(art[i]);curved=abs(zf(0,0)-zf(40,0))>.02 or abs(zf(30,0)-zf(60,0))>.02 or abs(zf(64,0)-zf(70,0))>.02;h=hole_for(z if not curved else 1e3,i)
        if h is not None:g=g.difference(h)
        g=g.intersection(Box(-100,-END,100,END));x0,y0,x1,y1=g.bounds;x0,y0,x1,y1=x0-.5,y0-.5,x1+.5,y1+.5;px=min(PX,1300/max(x1-x0,y1-y0));mat=f'art{i}'
        T3[mat]=((x0,y0,x1,y1),picture(defs+F.xml(ids),(x0,y0,x1,y1),px),True)
        # without holes smaller than a hand's width: fewer triangles, and the picture itself is see-through there
        q=unary_union([Polygon(s.exterior,[r for r in s.interiors if Polygon(r).area>900]) for s in getattr(g,'geoms',[g]) if s.geom_type=='Polygon']).simplify(.1)
        if len(getattr(q,'geoms',[q]))>12:q=q.envelope if h is None else q.envelope.difference(h)
        off=.08+.04*i+1.1*up
        if curved:
            cells=[c for a_ in np.arange(x0,x1,3.) for b_ in np.arange(y0,y1,3.) for c in [Box(a_,b_,a_+3,b_+3).intersection(q)] if not c.is_empty]
        else:cells=[q]
        for c in cells:
            for s in getattr(c,'geoms',[c]):
                if s.geom_type!='Polygon' or s.area<1e-4:continue
                from shapely import constrained_delaunay_triangles as cdt
                for t in cdt(s).geoms:
                    P=list(t.exterior.coords)[:3];P=P if Polygon(P).exterior.is_ccw else P[::-1];add(name or 'Artwork',mat,[[(x,y,zf(x,y)+off) for x,y in P]])
    # the wall between a raised ring and a dial that lies lower
    walls=[]
    # solids
    back=picture(defs+kit.inner_svg(f'{d}/back.svg'),(-100,-END,100,END),6.5);T3['back']=((-100,-END,100,END),spread(back),False)
    def split(part,colour,T,wrist=True):
        """faces that look at the wrist carry the back drawing (seen from behind, so left and right change places)"""
        for t in T:
            m=newell(t);l=np.linalg.norm(m)
            if l>1e-9:add(part,'back' if wrist and m[2]/l<-.3 else colour,[t])
    floor=[]                                                            # lowest level face of every part: (height, size)
    for p in parts:
        L_=[(f_[0][2],np.linalg.norm(newell(f_))) for G_,_,_ in p.g for f_ in G_ if newell(f_)[2]<-.999*np.linalg.norm(newell(f_))] if not getattr(p,'rec',None) else [];floor.append(min(L_) if L_ else None)
    later=[];marks=[]
    big=lambda p:sum(np.linalg.norm(newell(f_))/2 for G_,_,_ in p.g for f_ in G_ if newell(f_)[2]<-.95*np.linalg.norm(newell(f_)))>100
    big_wall=lambda p:(lambda Q:len(Q)>0 and np.ptp(Q,0)[:2].min()>60 and abs(Q.mean(0)[:2]).max()<15)(np.array([q for G_,_,_ in p.g for f_ in G_ for q in f_],float))      # a ring or case middle around the dial
    hull=[t for p in parts if getattr(p,'rec',('solid',))[0]=='solid' and not p.views and big(p) for G_,_,_ in p.g for f_ in untwist(G_) for t in triangles(f_)]
    def shorten(p):
        """a crown or button that is thicker than the case begins at the side of the case, or its inner end would show on the back. Returns a function that moves a point out to there"""
        c=np.array(p.at[:2],float);r=np.linalg.norm(c);Q=np.array([q for G_,_,_ in p.g for f_ in G_ for q in f_],float)
        if r<50 or not hull or not len(Q):return lambda q:q
        u=c/r;w=np.array([-u[1],u[0]]);X=heights([[(q[0]*w[0]+q[1]*w[1],q[2],q[0]*u[0]+q[1]*u[1]) for q in t] for t in hull]);mid=float(Q[:,2].min()+Q[:,2].max())/2;far_=float((Q[:,:2]@u).max())
        def move(q):
            a=np.array(q[:2],float);k=X(float(a@w),mid,float(a@u));d=min(k,far_)-.8-float(a@u) if k is not None else 0
            return (*(a+u*d),q[2]) if d>0 else tuple(q)
        return move
    for i,p in enumerate(parts):
        rec=getattr(p,'rec',('solid',))[0];name=f'Part {i+1}'
        if rec=='solid':
            glass=p.views and set(p.views)<=SIDES and any(f_.lower()=='#cfe3ee' for _,f_,_ in p.g)
            if p.views and set(p.views)<=SIDES and not glass and not p.extra:continue          # a stand-in for the flat side views only
            if glass and not any(len(f_)==1 and newell(f_[0])[2]>0 for f_,_,_ in p.g):       # the top of the glass, which a flat drawing leaves open
                zt=max(q[2] for f_ in p.g[0][0] for q in f_);C=[q for f_ in p.g[0][0] for q in f_ if q[2]>zt-1e-6];C=sorted({(round(a,4),round(b,4)) for a,b,_ in C},key=lambda q:math.atan2(q[1],q[0]))
                add('Glass','glass',triangles([(a,b,zt) for a,b in C]))
            wrist=big(p);out_=shorten(p) if not wrist and not p.views else None      # a crown or button keeps its own colour behind
            low=min((q[2] for G_,_,_ in p.g for f_ in G_ for q in f_),default=0);open_=not any(abs(newell(f_)[2])>.99*np.linalg.norm(newell(f_)) and max(q[2] for q in f_)<low+.01 for G_,_,_ in p.g for f_ in G_)      # a wall without a floor: its foot must not show through the part it stands on
            if floor[i] and any(q and j!=i and abs(q[0]-floor[i][0])<.03 and q[1]<floor[i][1] for j,q in enumerate(floor)) and low>floor[i][0]-.01:open_=True      # two floors at one height: the larger one gives way
            Q=np.array([q for G_,_,_ in p.g for f_ in G_ for q in f_],float)
            if p.views and not glass and len(Q) and np.ptp(Q,0).max()<6 and abs(Q[:,0]).min()>20:marks.append((name,p,1 if Q[0,0]>0 else -1));continue      # a hole in the side of the case
            if open_ and not glass and not p.views and big_wall(p):                 # its edge may stick out over what lies under it: closed from below, or you look into the hollow watch there
                C=sorted({(round(q[0],3),round(q[1],3)) for G_,_,_ in p.g for f_ in G_ for q in f_ if q[2]<low+.01},key=lambda q:math.atan2(q[1],q[0]));fill=next((hexa(c_) for _,c_,_ in p.g if c_!='none'),None)
                A_=[math.atan2(y,x) for x,y in C]
                if max((b-a)%(2*math.pi) for a,b in zip(A_,A_[1:]+A_[:1]))>1:C=[]                 # its lowest level is not a full turn: a case with curved ends, which has its own underside
                for a,b in zip(C,C[1:]+C[:1]):
                    for t in([(*a,low+.5),(*b,low+.5),(b[0]*.9,b[1]*.9,low+.5)],[(*a,low+.5),(b[0]*.9,b[1]*.9,low+.5),(a[0]*.9,a[1]*.9,low+.5)]):add(name,fill,[t if newell(t)[2]<0 else t[::-1]])
            for faces,fill,_ in p.g:
                if open_:faces=[[(x,y,z+.5 if z<low+.01 else z) for x,y,z in f_] for f_ in faces]
                if fill=='none':continue
                fill=hexa(fill);faces=untwist(faces)
                if out_:faces=[[out_(q) for q in f_] for f_ in faces]
                for f_ in faces:
                    m=newell(f_);level=abs(m[2])>.999*np.linalg.norm(m);z=f_[0][2];h=None
                    if level and m[2]>0 and not glass:
                        h=hole_for(z,-1)
                        if h is not None and Polygon([q[:2] for q in f_]).buffer(0).intersects(h):
                            zh=max(zz for hh,zz,_ in sunk if zz<z-.15);walls.append((h,zh,z,fill))
                        else:h=None
                    T=triangles(f_,h)
                    if glass:add('Glass','glass',T)
                    else:split(name,fill,T,wrist)
        elif rec=='band':
            _,B,v=p.rec;P=lambda h,q:(h*B.half(q[0]),v*q[0],q[1]);C=[]
            for a,b in zip(B.C,B.C[1:]):
                m=max(1,int((b[0]-a[0])/2.5));C+=[(a[0]+(b[0]-a[0])*j/m,a[1]+(b[1]-a[1])*j/m) for j in range(m)]
            C.append(B.C[-1]);IN=B.IN();q,r=B.C[0],B.C[1];l=math.hypot(r[0]-q[0],r[1]-q[1]);far=1.2 if B.lin or B.k else 8 if IN[0][1]>5 else 5;e=((q[0]-r[0])/l*far,(q[1]-r[1])/l*far)         # a little further into the case than it is drawn; a bracelet closes the space behind the case
            C=[(q[0]+e[0],q[1]+e[1])]+C;IN=[(IN[0][0]+e[0],IN[0][1]+e[1]) if B.k==0 else (C[0][0],IN[0][1])]+IN;rows=lambda R_,flip:[t for a,b in zip(R_,R_[1:]) for t in([P(-1,a),P(1,a),P(1,b)],[P(-1,a),P(1,b),P(-1,b)])];name='Band top' if v<0 else 'Band bottom'
            def turn(T,want):return [t if np.dot(newell(t),want(np.mean(t,0)))>=0 else t[::-1] for t in T]
            skin='band' if B.sh else hexa(B.fill)
            add(name,skin,turn(rows(C,0),lambda m:(0,.3*v,1)))
            split(name,hexa(B.lin or B.edge),turn(rows(IN,0),lambda m:(0,-.3*v,-1)))
            for h in(-1,1):
                side=triangles([P(h,q) for q in C[:1]+B.C]+[P(h,q) for q in IN[::-1]]);add(name,hexa(B.edge),turn(side,lambda m,h=h:(h,0,0)))
                if B.lin:add(name,hexa(B.lin),turn(triangles([(q[0]+h*.03,q[1],q[2]) for q in [P(h,a) for a in B.IN(1.7)]+[P(h,a) for a in IN[::-1]]]),lambda m,h=h:(h,0,0)))
            a,b=B.C[-1],IN[-1];add(name,hexa(B.edge),turn([[P(-1,a),P(1,a),P(1,b)],[P(-1,a),P(1,b),P(-1,b)]],lambda m:(0,v,-.2)))
            a,b=C[0],IN[0];add(name,hexa(B.edge),turn([[P(-1,a),P(1,a),P(1,b)],[P(-1,a),P(1,b),P(-1,b)]],lambda m:(0,-v,0)))
            for y in getattr(B,'j',()):                                 # joints on the edge of a bracelet
                for (a,z0),(b,z1) in zip(B.C,B.C[1:]):
                    if a<=y<b:
                        z=z0+(z1-z0)*(y-a)/(b-a);l=math.hypot(b-a,z1-z0);nn=((z1-z0)/l,-(b-a)/l)
                        for h in(-1,1):ribbon(add,(h*B.half(y),v*y,z),(h*B.half(y+nn[0]*B.t),v*(y+nn[0]*B.t),z+nn[1]*B.t),(h,0,0),1.1,hexa(B.jc))
                        break
            if 'band' not in T3 and B.sh:
                S=''.join(kit.path(kit.pd(q,cl),fl if cl and fl else 'none',w*.9 if st else 0,st or kit.INK) for q,cl,fl,st,w in B.sh);a=max(B.half(q[0]) for q in B.C)+1
                T3['band']=((-a,-END,a,END),picture(f'<g stroke-linejoin="round" stroke-linecap="round">{S}</g>',(-a,-END,a,END),8,under=hexa(B.fill)).convert('RGB'),False)
        if rec=='band' or rec=='skip' or rec=='flat':continue
        L,S,o=probe(kit,p,rec=='solid' and not wrist);odd+=o
        for j,(P,v,fill) in enumerate(S):
            later.append((name,P,fill,(j,v)))
        for a,b,v,w,c,up in L:
            if rec=='solid' and out_:a,b=out_(a),out_(b)
            if np.linalg.norm(np.subtract(a,b))<.05:continue
            later.append((name,np.array([a,b]),None,(v,w,hexa(c),up)))
    for h in(-1,1):                                                      # each hole is laid on the side that it sits in
        M=[m for m in marks if m[2]==h]
        if not M:continue
        to=(lambda q:(q[1],q[2],q[0])) if h>0 else (lambda q:(q[2],q[1],-q[0]));X=heights([[to(q) for q in t] for (q,m),T in G.items() if m!='glass' and q not in('Artwork','Lines') for t in T])
        for name,p,_ in M:
            f_,fill=max(((f_,fill) for G_,fill,_ in p.g for f_ in G_),key=lambda t:abs(newell(t[0])[0]));E=[to(q) for q in f_];Z=[X(*q) for q in E];ok=[z for z in Z if z is not None]
            if not ok:raise SystemExit(f'{name}: a mark on the side lies beside the watch')
            back=(lambda a,b,c:(c,a,b)) if h>0 else (lambda a,b,c:(-c,b,a));mid=float(np.median(ok))
            for t in triangles([back(a,b,(mid if z is None else z)+.15) for (a,b,_),z in zip(E,Z)]):add(name,hexa(fill),[t if newell(t)[0]*h>0 else t[::-1]])
    if later:
        H=heights([t for (q,m),T in G.items() if m not in('glass','back') and q!='Artwork' for t in T])
        away=distance([t for (q,m),T in G.items() if m!='glass' and q not in('Artwork','Lines') for t in T]);floats=lambda P:max(away(p)[0] for p in P)>1
        for name,P,fill,j in later:
            n_,c=newell(P),P.mean(0)
            if fill is None:
                v,w,colour,up=j
                D_=[away(P[0]*(1-t)+P[1]*t,v) for t in(.15,.5,.85)]
                if max(d for d,_ in D_)<1.3 or v[2]<.5:u=D_[1][1] if D_[1][0]<1.3 else v;ribbon(add,P[0],P[1],u,w,colour,up+min(1.,max(d for d,_ in D_) if D_[1][0]<1.3 else 0));continue      # on a surface: it faces the way the surface does
                k=max(1,int(np.linalg.norm(P[1]-P[0])/2));Q_=[P[0]+(P[1]-P[0])*i/k for i in range(k+1)];Z=[H(*q) for q in Q_]
                for a,b,y,z in zip(Q_,Q_[1:],Z,Z[1:]):
                    if y is not None and z is not None and abs(y-z)<4:ribbon(add,(a[0],a[1],y),(b[0],b[1],z),(0,0,1),w,colour,up)
                continue
            j,v=j
            flat_z=lambda x,y:c[2]-(n_[0]*(x-c[0])+n_[1]*(y-c[1]))/(n_[2] or 1e-9)
            steep=abs(n_[2])<.5*np.linalg.norm(n_);h_=[H(*q) if not steep else None for q in P];far=not steep and (None in h_ or max(abs(h-q[2]) for h,q in zip(h_,P))>.1)
            if not far:
                u=unit(n_);u=u*(1 if np.dot(u,v)>0 else -1)
                deep=max(away(q,u)[0] for q in P) if steep else 0;deep=deep if deep<2 else 0
                for t in triangles(P+u*(.14+.05*j+min(deep,1.2))):add(name+' detail',hexa(fill),[t if np.dot(newell(t),u)>0 else t[::-1]])
                continue
            g=Polygon(P[:,:2]).buffer(0);x0,y0,x1,y1=g.bounds
            for s in (k for a in np.arange(x0,x1,2.) for b in np.arange(y0,y1,2.) for c_ in [Box(a,b,a+2,b+2).intersection(g)] for k in getattr(c_,'geoms',[c_]) if k.geom_type=='Polygon' and k.area>1e-3):
                C=list(s.exterior.coords)[:-1];Z=[H(x,y,flat_z(x,y)) for x,y in C];ok=[z for z in Z if z is not None]
                if not ok:continue
                mid=float(np.median(ok));Z=[z if z is not None and abs(z-mid)<3.5 else H(x*.985,y,mid) or mid for z,(x,y) in zip(Z,C)]      # on the very edge: the height just inside it
                for t in triangles([(*q,z+.14+.05*j) for q,z in zip(C,Z)]):add(name+' detail',hexa(fill),[t if newell(t)[2]>0 else t[::-1]])
    for h,z0,z1,fill in walls[:1]:
        dark='#'+''.join(f'{int(int(fill[i:i+2],16)*.8):02x}' for i in(1,3,5))
        for q in getattr(h,'geoms',[h]):
            E=list(q.simplify(.05).exterior.coords)
            for a,b in zip(E,E[1:]):
                for t in([(*a,z0),(*b,z0),(*b,z1)],[(*a,z0),(*b,z1),(*a,z1)]):
                    m=np.mean(t,0);add('Wall',dark,[t if np.dot(newell(t),(-m[0],-m[1],0))>=0 else t[::-1]])
    return kit,G,T3,odd
def ribbon(add,a,b,v,w,colour,off=.15):
    """a line of some width that lies on a surface and faces v"""
    a,b,v=np.array(a,float),np.array(b,float),np.array(v,float);s=unit(np.cross(b-a,v))*w*.42
    if np.linalg.norm(s)<1e-6:return
    a=a+v*off;b=b+v*off;T=[[a-s,a+s,b+s],[a-s,b+s,b-s]]
    add('Lines','line '+colour,[t if np.dot(newell(t),v)>=0 else t[::-1] for t in T])
def glb(n,G,T3,mm,name,stamp):
    """the file itself: whole numbers for the corners, small pictures, nothing stored twice"""
    buf=bytearray();BV=[];AC=[];IM=[];TX=[];M=[];mi={};nodes={};count=0
    def view(b,t=None):
        buf.extend(b'\0'*(-len(buf)%4));BV.append({'buffer':0,'byteOffset':len(buf),'byteLength':len(b),**({'byteStride':t} if t else {})});buf.extend(b);return len(BV)-1
    lin=lambda h:[round(((c/255+.055)/1.055)**2.4 if c/255>.04045 else c/255/12.92,5) for c in bytes.fromhex(h[1:])]
    def material(m):
        if m in mi:return mi[m]
        o={'name':m,'pbrMetallicRoughness':{'metallicFactor':0,'roughnessFactor':.9}}
        if m in T3:
            _,im,see=T3[m];IM.append({'mimeType':'image/webp','bufferView':view(webp(im,84 if see else 78))});TX.append({'sampler':0,'extensions':{'EXT_texture_webp':{'source':len(IM)-1}}});o['pbrMetallicRoughness']['baseColorTexture']={'index':len(TX)-1}
            if see:o['alphaMode']='BLEND'
        elif m=='glass':o['alphaMode']='BLEND';o['pbrMetallicRoughness']['baseColorFactor']=lin('#cfe3ee')+[.15]
        else:o['pbrMetallicRoughness']['baseColorFactor']=lin(m[-7:])+[1]
        mi[m]=len(M);M.append(o);return mi[m]
    for (part,mat),T in sorted(G.items(),key=lambda k:(k[0][1].startswith('art'),)):
        T=np.array(T,float);T=T[np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)>1e-5]
        if not len(T):continue
        count+=len(T);N=normals(T).reshape(-1,3);V=T.reshape(-1,3);flip=np.array([1,-1,1])
        P=np.round(V*flip*Q).astype('<i2');A=[P,np.round(N*flip*127).astype('<i2')]
        if mat in T3:
            x0,y0,x1,y1=T3[mat][0];x=-V[:,0] if mat=='back' else V[:,0];A.append(np.round(np.stack([(x-x0)/(x1-x0),(V[:,1]-y0)/(y1-y0)],1).clip(0,1)*65535).astype('<i4'))
        A=np.concatenate([a.astype('<i4') for a in A],1).reshape(-1,3,8 if mat in T3 else 6)[:,[0,2,1]].reshape(-1,8 if mat in T3 else 6)   # y up: the triangles turn round
        U,ix=np.unique(A,axis=0,return_inverse=True);ix=ix.reshape(-1);k=len(U);at={}
        pos=np.zeros((k,4),'<i2');pos[:,:3]=U[:,:3];nor=np.zeros((k,4),'i1');nor[:,:3]=U[:,3:6]
        def acc(a,stride,ct,typ,cnt=k,**more):AC.append({'bufferView':view(a.tobytes(),stride),'componentType':ct,'count':cnt,'type':typ,**more});return len(AC)-1
        at['POSITION']=acc(pos,8,5122,'VEC3',min=pos[:,:3].min(0).tolist(),max=pos[:,:3].max(0).tolist())
        if not mat.startswith('line'):at['NORMAL']=acc(nor,4,5120,'VEC3',normalized=True)
        if mat in T3:at['TEXCOORD_0']=acc(U[:,6:].astype('<u2'),4,5123,'VEC2',normalized=True)
        small=k<65536;i=acc(ix.astype('<u2' if small else '<u4'),None,5123 if small else 5125,'SCALAR',len(ix))
        nodes.setdefault(part,[]).append({'attributes':at,'indices':i,'material':material(mat)})
    J={'asset':{'version':'2.0','generator':'Watch Atlas','extras':{'src':stamp}},'extensionsUsed':['KHR_mesh_quantization','EXT_texture_webp'],'extensionsRequired':['KHR_mesh_quantization','EXT_texture_webp'],'scene':0,'scenes':[{'nodes':[0]}],
     'nodes':[{'name':name,'scale':[round(.001/mm/Q,12)]*3,'children':list(range(1,len(nodes)+1))}]+[{'name':k,'mesh':i} for i,k in enumerate(nodes)],
     'meshes':[{'primitives':p} for p in nodes.values()],'materials':M,'textures':TX,'images':IM,'samplers':[{'magFilter':9729,'minFilter':9987,'wrapS':33071,'wrapT':33071}],'accessors':AC,'bufferViews':BV,'buffers':[{'byteLength':0}]}
    buf.extend(b'\0'*(-len(buf)%4));J['buffers'][0]['byteLength']=len(buf);j=json.dumps(J,separators=(',',':')).encode();j+=b' '*(-len(j)%4)
    pics=sum(BV[i['bufferView']]['byteLength'] for i in IM)
    return struct.pack('<4sII',b'glTF',2,28+len(j)+len(buf))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(buf),b'BIN\0')+bytes(buf),count,pics
def source(d):
    """says from which files a model.glb was made, as tools/turn.py does for turn.svg"""
    from turn import stamp
    return stamp(d)
def one(n):
    d=f'{R}/{n:03d}';kit,G,T3,odd=build(n);t=open(f'{d}/model.py').read();w=json.load(open(f'{d}/watch.json'));m=re.search(r'1 mm = ([\d.]+)',t);mm=float(m[1]) if m else None
    if os.path.exists(f'{d}/spec.yaml'):import yaml;mm=float(yaml.safe_load(open(f'{d}/spec.yaml'))['mm'])
    b,c,pics=glb(n,G,T3,mm,f'{w["brand"]} {w["model"]}',source(d));open(f'{d}/model.glb','wb').write(b)
    print(f'{n:03d} {len(b)//1024} KB ({pics//1024} KB pictures), {c} triangles'+(f', {odd} drawn details not understood' if odd else ''))
if __name__=='__main__':
    import subprocess
    a=sys.argv[1:]
    if len(a)>1:sys.exit(max(subprocess.run([sys.executable,os.path.abspath(__file__),x]).returncode for x in a))
    one(int(a[0]))
