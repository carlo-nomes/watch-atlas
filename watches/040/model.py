# Serpenti Tubogas 35 mm, one coil. 1 mm = 3.66 units. Thickness about 8 mm = 29 units (estimate).
from shape import *
M,ML,MD,LN='#c2c5c9','#e2e4e7','#8b9097','#565a61'
F=Front('040/front.svg')
def strip(P,t,front_lines=True):
    """flexible band. P=[(x,y,z,half width, tilt)...]: middle of the outer face at every gap between the ribs"""
    n=len(P);N=[]
    for i in range(n):
        a,b=P[max(0,i-1)],P[min(n-1,i+1)];dy,dz=b[1]-a[1],b[2]-a[2];l=hypot(dy,dz);N.append((dz/l,-dy/l))
    out=[((x-h,y-k,z),(x+h,y+k,z)) for x,y,z,h,k in P];inn=[((a[0],a[1]+q[0]*t,a[2]+q[1]*t),(b[0],b[1]+q[0]*t,b[2]+q[1]*t)) for (a,b),q in zip(out,N)]
    def orient(Fa,c):
        m=tuple(sum(p[j] for p in Fa)/len(Fa) for j in range(3));return Fa if dot(normal(Fa),sub(m,c))>=0 else Fa[::-1]
    def fn(V):
        S=[]
        for i in range(n-1):
            A,B=out[i];C,D_=out[i+1];a,b=inn[i];c,d=inn[i+1];m=tuple(sum(p[j] for p in(A,B,C,D_,a,b,c,d))/8 for j in range(3))
            for k,Q in(('o',[A,B,D_,C]),('i',[a,b,d,c]),('l',[A,C,c,a]),('r',[B,D_,d,b])):
                Q=orient(Q,m)
                if (k in'lr' and abs(V.v[0])<.2) or (k=='i' and abs(V.v[1])>.5):continue
                if dot(normal(Q),V.v)>1e-6*max(1,sum(abs(v) for p in Q for v in p)):S.append((dot(m,V.v)+(.1 if k=='o' else 0),k,Q,i))
        r=''
        for _,k,Q,i in sorted(S,key=lambda q:q[0]):
            r+=poly([V.pr(*p) for p in Q],{'o':M,'i':MD,'l':M,'r':M}[k],1.15)
            if k=='o':
                (A,B),(C,D_)=out[i],out[i+1];mix=lambda p,q,u:tuple(p[j]+(q[j]-p[j])*u for j in range(3))
                w=lambda u,h:mix(mix(A,C,u),mix(B,D_,u),h);r+=poly([V.pr(*p) for p in(w(.16,.03),w(.16,.97),w(.5,.97),w(.5,.03))],ML,0)
            if k in'lr':
                (A,C),(a,c)=((out[i][0],out[i+1][0]),(inn[i][0],inn[i+1][0])) if k=='l' else ((out[i][1],out[i+1][1]),(inn[i][1],inn[i+1][1]));mix=lambda p,q,u:tuple(p[j]+(q[j]-p[j])*u for j in range(3))
                q=lambda u,w:mix(mix(A,C,u),mix(a,c,u),w);r+=poly([V.pr(*p) for p in(q(.2,.1),q(.5,.1),q(.5,.9),q(.2,.9))],ML,0)
        return r
    return fn
T=12.5
def sample(f_,y0,y1): # every rib is one pitch long
    y=y0;o=[]
    while y<y1:o.append(f_(y));y+=PITCH
    return o+[f_(y1)]
y0=-150+PITCH*3
coilP=[(coil(-124),-124,0,CH,0)]+[(coil(y0+i*PITCH),y0+i*PITCH,0,CH,2.2) for i in range(60) if -118<y0+i*PITCH<118]+[(coil(124),124,0,CH,0)]
zc=lambda y:21-.0027*y*y
coilP=[(x,y,zc(y),h,k) for x,y,_,h,k in coilP]
zb=lambda y:17.5-.3*(y-NECK)-.0085*(y-NECK)**2
bandP=[(AX,y,zb(y),bandhalf(y),0) for y in [NECK-.5+i*PITCH for i in range(8)] if y<118]+[(AX,124,zb(124),bandhalf(124),0)]
H=resample(HEAD,170)
parts=[body(resample(grow(BEZ,-7),120),[(-2,-4),(0,-2.5),(0,0)],M,bottom=M,at=(AX,0,-1)),
 body(H,[(-3.5,0),(-.8,3),(0,8),(0,14),(-1.5,18),(-4,20)],M,cap=M,s=1.8,at=(AX,0,10)),
 body(resample(BEZ,150),[(-.6,17),(-1.6,21.5),(-4.5,24.5),(-8,25)],ML,cap=ML,s=1.4,at=(AX,0,20),layer=1),
 body(resample(DIAL,120),[(0,25),(-1.5,26.5),(-6,27.6)],'#cfe3ee',s=1.1,at=(AX,0,26),layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,[9],25),dial(F,(10,18),23.4),
 turned_part([(X0-6,5),(X0+3,7),(X0+9,6.2)],10.5,CY,M,ML,6,line=LN),
 turned_part([(X0+9,5),(X0+12.5,4.2),(X0+14.5,2.4),(X0+15.4,.8)],10.5,CY,'#d8397a','#d8397a',bias=1,s=.7)]
def line(V): # step between the ring and the neck
    return ''
parts+=[Part([],(-62,0,0),None,strip(coilP,T)),Part([],(AX,98,0),None,strip(bandP,T))]
if __name__=='__main__':
    m=lambda P:[(-x,y) for x,y in P];cx=-AX
    pl=lambda *a:poly(*a)
    B=resample(grow(BEZ,-6),110);I=resample(grow(BEZ,-15),110)
    o=poly(m(HEAD),M,2.2)+poly(m(B),ML,1.4)+poly(m(I),M,1)+path(pd(m(grow(BEZ,-3))),s=1,c=ML)
    scr=lambda x,y,a:C_(4,ML,1.1,x,y)+C_(2.9,MD,.9,x,y)+f'<path d="M{f(x-2*cos(a))} {f(y-2*sin(a))}L{f(x+2*cos(a))} {f(y+2*sin(a))}" stroke="{INK}" stroke-width="1"/>'
    o+=scr(cx,Y(193)+11.5,1.3)+scr(cx-25,Y(566),.5)+scr(cx+25,Y(566),-.6)
    o+=path(pd([(cx-31,NECK-9),(cx-14,NECK-6),(cx+14,NECK-6),(cx+31,NECK-9)],False),s=0)+scr(cx-21,NECK-6,.7)+scr(cx+21,NECK-6,.5)
    o+=bar(cx,-8,54,5,'#8b9097')+bar(cx,11,48,2.8,'#8b9097')+bar(cx,24,17,2.6,'#8b9097')+bar(cx,31,14,2.6,'#8b9097')
    # the coil from behind: the ribs are the same, the gaps are wider and darker
    x=F.xml([0,1])
    write_back(40,[0,1,2,3,4],o,F)
    sheet(40,parts)
