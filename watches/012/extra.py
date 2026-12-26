"""Small helpers next to the kit: curved case shells, offset discs, artwork that follows a curved surface, link joints."""
from kit import *
TURN=('turned30','turned50');SIDE=('left','right');EDGE=('left','right','top','bottom')
def edge(F,ids,sg=1):
    """half width of front elements as a function of the distance from the centre"""
    U=unary_union([Polygon(p).buffer(0) for p,*_ in F.shapes(ids) if len(p)>3]);b=U.bounds;T=[]
    for k in range(4,int(b[3]*4)+1):
        g=U.intersection(LineString([(0,k/4),(200*sg,k/4)]))
        if not g.is_empty:T.append((k/4,max(abs(g.bounds[0]),abs(g.bounds[2]))))
    return line(*T)
def art(F,ids,z,k=0):
    """flat() with a fixed order: k = 0,1,2 from the lowest to the highest layer"""
    p=flat(F,ids,z);p.bias=100+20*k;return p
def plank(top,low,L,inner,w,fills,z=16,n=40):
    """case side and both lugs in one flowing piece, left and right. fills = top, outside, inside"""
    Y=[-L+2*L*i/n for i in range(n+1)];o=[];f_=lambda F,h:F if h>0 else F[::-1]
    for h in(-1,1):
        x=lambda y:h*w(abs(y));T,B,O,N=[],[],[],[]
        for a,b in zip(Y,Y[1:]):
            T.append(f_([(h*inner,a,top(a)),(x(a),a,top(a)),(x(b),b,top(b)),(h*inner,b,top(b))],h))
            B.append(f_([(h*inner,b,low(b)),(x(b),b,low(b)),(x(a),a,low(a)),(h*inner,a,low(a))],h))
            O.append(f_([(x(a),a,low(a)),(x(b),b,low(b)),(x(b),b,top(b)),(x(a),a,top(a))],h))
            N.append(f_([(h*inner,b,low(b)),(h*inner,a,low(a)),(h*inner,a,top(a)),(h*inner,b,top(b))],h))
        e=lambda y,s:f_([(h*inner,y,low(y)),(x(y),y,low(y)),(x(y),y,top(y)),(h*inner,y,top(y))][::s],h)
        o.append(Part([(B,fills[1],1.7),(N,fills[2],1.7),(O,fills[1],1.7),([e(-L,1),e(L,-1)],fills[1],1.7),(T,fills[0],1.7)],(h*60,0,z)))
    return o
def line(*P):
    """height as a function of the distance: straight between the points"""
    def f(y):
        y=abs(y)
        if y<=P[0][0]:return P[0][1]
        for (a,p),(b,q) in zip(P,P[1:]):
            if a<=y<=b:return p+(q-p)*(y-a)/(b-a)
        return P[-1][1]
    return f
def curve_(*P):return line(*smooth(list(P)))
def hull(w,H,levels,fills,cap=None,bottom=None,notch=None,yc=0,n=36,s=1.7,at=None,views=None,bias=0,layer=0,caps=None):
    """case that is curved from 12 to 6. w = half width as a function of the distance; levels = [(extra width, half length, height function)...]
    from low to high; fills = one colour per step; notch=(half width, distance) = cut-out for the strap at both ends"""
    S=[-1+2*k/n for k in range(n+1)];R=[]
    for dw,h,z in levels:
        r=lambda y:max(.1,w(abs(y)*H/h)+dw)
        A=[(r(y),y+yc,z(y)) for y in (h*q for q in S)];B=[(-x,y,q) for x,y,q in A[::-1]]
        if notch:
            c,d=notch;m=lambda x,y:(x,y+yc,z(y));R.append([m(c,-d),m(c,-h)]+A+[m(c,h),m(c,d),m(-c,d),m(-c,h)]+B+[m(-c,-h),m(-c,-d)])
        else:R.append(A+B)
    G=[]
    for A,B,f_ in zip(R,R[1:],fills): # neighbouring steps of the same colour become one smooth face
        m=len(A);Q=[[A[i],A[(i+1)%m],B[(i+1)%m],B[i]] for i in range(m)]
        if G and G[-1][1]==f_:G[-1][0].extend(Q)
        else:G.append((Q,f_,s))
    def lid(L,up):
        dw,h,z=L;o=[];r=lambda y:max(.1,w(abs(y)*H/h)+dw);Y=[h*q for q in S]
        if notch:Y=sorted(Y+[notch[1],-notch[1]])
        for a,b in zip(Y,Y[1:]):
            mid=abs(a+b)/2;seg=[(-1,1)] if not notch or mid<notch[1] else [(-1,-notch[0]),(notch[0],1)]
            for p,q in seg:
                x=lambda k,y:r(y)*k if abs(k)==1 else k
                Q=[(x(p,a),a+yc,z(a)),(x(q,a),a+yc,z(a)),(x(q,b),b+yc,z(b)),(x(p,b),b+yc,z(b))];o.append(Q if up else Q[::-1])
        return o
    if cap:G.append((lid(levels[-1],1),cap,s))
    if bottom:G.append((lid(levels[0],0),bottom,s))
    zm=sum(q[2](0) for q in levels)/len(levels)
    return Part(G,at or (0,yc,zm),views,None,bias,layer)
def slab(P,z0,z1,side,cap=None,bottom=None,shrink=1,s=1.5,at=None,views=None,bias=0,layer=0):
    """flat piece with any outline at any place. shrink = size of the lower side compared with the upper side"""
    P=clockwise(P);n=len(P);cx,cy=sum(p[0] for p in P)/n,sum(p[1] for p in P)/n
    A=[(cx+(x-cx)*shrink,cy+(y-cy)*shrink,z0) for x,y in P];B=[(x,y,z1) for x,y in P]
    G=[([[A[i],A[(i+1)%n],B[(i+1)%n],B[i]] for i in range(n)],side,s)]
    if cap:G.append(([B],cap,s))
    if bottom:G.append(([A[::-1]],bottom,s))
    return Part(G,at or (cx,cy,(z0+z1)/2),views,None,bias,layer)
def drape(F,ids,z,at,views=TURN,bias=0,layer=0,k=.9):
    """front artwork laid on a curved surface; z = height as a function of (x,y)"""
    L=F.shapes(ids)
    def g(V):return ''.join(path(pd([V.pr(x,y,z(x,y)) for x,y in p],c),fl if c and fl else 'none',w*k if st else 0,st or INK) for p,c,fl,st,w in L)
    p=free(g,at,views,bias);p.layer=layer;return p
def joints(B,D,w=1.2,c=INK,bias=.5):
    """lines across the thick edge of a bracelet at these distances"""
    o=[]
    for v in(-1,1):
        def g(V,v=v):
            h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0;r=''
            if h:
                for d in D:
                    if d>=B.end:continue
                    a,b=B.z(d-1),B.z(d+1);l=hypot(2,b-a);r+=path(pd([V.pr(h*B.half(d),v*d,B.z(d)),V.pr(h*B.half(d),v*(d+(b-a)/l*B.t),B.z(d)-2/l*B.t)],False),s=w,c=c)
            return r
        o.append(free(g,(0,v*(B.C[0][0]+B.end)/2,B.z((B.C[0][0]+B.end)/2)),TURN+SIDE,bias))
    return o
def rim(P,z0,z1,c='#7f8a92',s=.9,every=24):
    """edge of a raised clear glass in the angled views: only its upper edge and a few upright lines"""
    p=free(lambda V:path(pd([V.pr(x,y,z1) for x,y in P]),s=s,c=c)+''.join(path(pd([V.pr(*q,z0),V.pr(*q,z1)],False),s=s,c=c) for q in every),(0,0,z1),TURN,z1+5);p.layer=400;return p
