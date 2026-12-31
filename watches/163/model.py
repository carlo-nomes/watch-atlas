# Numbers are in spec.yaml. Here only what the builder has no part for: a deep case with windows in its wall, a floor far below the turning arms, and the arms themselves seen from the side.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,radians
parts=[p for p in make(__file__) if p.bias!=400]                           # without the flat dial of the builder
F=kit.Front('163/front.svg');K=list(enumerate(F.kids));part=lambda e:e.get('data-part') or ''
own=[i for i,e in K if part(e)=='custom'];base=[i for i,e in K if part(e)=='dial'];small=[i for i,e in K if part(e).startswith('small')]
FLOOR,PLINTH,ARMS=12,21,45                                                  # heights of the floor, the grey base and the plane of the arms
art=lambda ids,z,V:kit.flat(F,ids,z).extra(V)
def ball(i,x,y,z,V):                                                       # globe and diamond stay round when the watch turns
    k='ball%d'%i;kit.DEFS[k]=F.xml([i]);return f'<use href="#{k}" transform="translate({V.pr(x,y,z)[0]-x:.1f} 0)"/>'
hull=lambda *Q:Polygon(sum(Q,[])).convex_hull if 0 else unary_union([Polygon(q) for q in Q]).convex_hull
ci=lambda V,r,z,x=0,y=0:[V.pr(x+a,y+b,z) for a,b in circle(r,48)]
def window(V,mid,half,lo=13.5,hi=39.5,rad=lambda z:73-(2.2 if z<11 else 2.2*(1-(z-11)/21)**1.4 if z<32 else 0)):
    P=[];n=10;c=.42*half                                                   # flat on top, with wide round corners below
    for i in range(n+1):t=radians(90*i/n);P.append((-half+c*(1-cos(t)),lo+(hi-lo)*.62*(1-sin(t))))
    P+=[(half-c*(1-cos(radians(90*i/n))),lo+(hi-lo)*.62*(1-sin(radians(90*i/n)))) for i in range(n,-1,-1)]
    P+=[(half,hi-3),(half-2.4,hi),(0,hi),(-half+2.4,hi),(-half,hi-3)]
    return [V.pr(rad(z)*sin(radians(mid+a)),-rad(z)*cos(radians(mid+a)),z) for a,z in fine_(P)]
def fine_(P):
    o=[]
    for (a,b),(c,d) in zip(P,P[1:]+P[:1]):k=max(1,int(abs(c-a)/4));o+=[(a+(c-a)*i/k,b+(d-b)*i/k) for i in range(k)]
    return o
def inside(V):                                                             # everything under the glass, in the turned views
    o=path(pd(window(V,270,45)),'#dfe5ea',1.2)+art(base+own[:1],FLOOR,V)
    o+=geom(hull(ci(V,26,FLOOR),ci(V,26,PLINTH)),'#8b8883',1)+art([own[1]],PLINTH,V)+geom(hull(ci(V,8,PLINTH),ci(V,8,ARMS-4)),'#a19e99',.8)
    o+=geom(hull(ci(V,12,30,25,24),ci(V,12,38,25,24)),'#b27c4c',.8)+path(pd(ci(V,25.9,29,25,24)),s=2.2,c='#3a3936')+path(pd(ci(V,25.9,29,25,24)),s=1.2,c='#dcdad6')
    return o+art([own[2]],ARMS,V)+art([own[3]],ARMS,V)+ball(own[4],-31.5,31.5,ARMS,V)+ball(own[5],31,-31,ARMS,V)+art([own[6]]+small,ARMS+2,V)
def open_(V):
    d=pd(ci(V,70,45.8));return f'<clipPath id="o163{V.t}"><path d="{d}"/></clipPath>'+path(d,'#7b4a2f',0)+f'<g clip-path="url(#o163{V.t})">{inside(V)}</g>'+path(d,s=1)+''.join(path(pd([V.pr(r*sin(radians(a)),-r*cos(radians(a)),z) for a in range(u,v,6)],False),s=1.5,c='#fff').replace('/>',' opacity=".55"/>') for r,z,u,v in((56,56.6,286,350),(56,56.6,112,152)))
t_=free(open_,(0,0,46),TURN,bias=400);t_.layer=2;parts.append(t_)
def wall(V):                                                               # the window at 3 in the turned views
    w=window(V,90,45);d=pd(w);i=f'w163{V.t}'
    return f'<clipPath id="{i}"><path d="{d}"/></clipPath>'+path(d,'#4a3226',0)+f'<g clip-path="url(#{i})">'+geom(Polygon(ci(V,64,FLOOR)),'#14182e',.8)+geom(hull(ci(V,26,FLOOR),ci(V,26,PLINTH)),'#8b8883',1)+'</g>'+path(d,s=3.4)+path(d,s=1.9,c='#edc6a4')
parts.append(free(wall,(60,0,0),TURN,bias=40))
def side_(V):                                                              # from the side: the arms through the window and through the dome
    ns=V.name in('top','bottom');u=lambda x,y:x if ns else y
    P_=lambda a,z:V.pr(a,0,z) if ns else V.pr(0,a,z)
    box=lambda a,h,z0,z1,c,w=.8:path(pd([P_(a-h,z0),P_(a+h,z0),P_(a+h,z1),P_(a-h,z1)]),c,w)
    def disc_(a,z,r,c,w=.9,s='#15171c'):x,y=P_(a,z);return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{s}" stroke-width="{w}"/>'
    E=[]
    a=u(25,24);E.append(((25,24,0),box(a,1.6,24,46,'#b9b7b2')+box(a,12,31,34.4,'#c78f5c')+box(a+2,9,35.4,38.4,'#c78f5c')+box(a,26.4,28,29.8,'#cfcdc8')+box(a-24,.8,29,47,'#b9b7b2',.5)+box(a+24,.8,29,47,'#b9b7b2',.5)+box(a,26.4,46.6,49,'#dcdad6')+box(a,2.8,49,51.4,'#1e5fa8',.5)))
    def bl(i,x,y):
        k='ball%d'%i;kit.DEFS[k]=F.xml([i]);p=P_(u(x,y),ARMS);return f'<use href="#{k}" transform="translate({p[0]-x:.1f} {p[1]-y:.1f})"/>'
    E.append(((-31.5,31.5,0),box(u(-20,20),12,44,46,'#cfcdc8',.6)+bl(own[4],-31.5,31.5)));E.append(((31,-31,0),box(u(20,-20),12,44,46,'#cfcdc8',.6)+bl(own[5],31,-31)))
    a=u(-31,-31);q=[P_(a+13.4*cos(radians(15*i))*.92,41+13.4*sin(radians(15*i))*.8+5*cos(radians(15*i))) for i in range(24)]
    E.append(((-31,-31,0),box(u(-16,-16),8,39,44,'#c4c2bd',.6)+disc_(a,41,13,'none',2.6,'#3a3936')+disc_(a,41,13,'none',1.4,'#cfcdc8')+path(pd(q),s=2.6,c='#6d4323')+path(pd(q),s=1.6,c='#dca45c')+box(a,1.4,29,53,'#dcdad6',.5)+disc_(a,41,3.6,'#dcdad6',.7)+disc_(a,41,1.9,'#a8204a',.4)))
    mid=box(0,8,PLINTH,38,'#a19e99')+box(0,15.4,PLINTH+1,PLINTH+3.4,'#c78f5c',.7)+box(0,12,30,32,'#c78f5c',.7)+box(0,15,38,46,'#c4c2bd')+box(0,5.6,46,48,'#dcdad6',.6)+box(0,26,FLOOR,PLINTH,'#a19e99',1)+box(0,29,FLOOR,16,'#8b8883',.7);E.append(((0,0,0),mid))
    o=''.join(s for _,s in sorted(E,key=lambda e:dot(e[0],V.v)))
    m={'right':90,'left':270,'top':0,'bottom':180}[V.name];w=window(V,m,27 if ns else 46);dome=[P_(-70,45.8)]+[P_(r,73-(104-(104*104-r*r)**.5)) for r in range(-70,71,5)]+[P_(70,45.8)]
    n=V.name;W=pd(w);D=pd(dome)
    return f'<clipPath id="s163{n}"><path d="{W}{D}"/></clipPath>'+path(W,'#dfe5ea',0)+f'<g clip-path="url(#s163{n})">'+box(0,66,4,FLOOR+1.6,'#14182e',0)+box(0,66,FLOOR+1.6,FLOOR+3,'#c08a5a',.6)+o+'</g>'+path(W,s=3.6)+path(W,s=2.2,c='#edc6a4')+path(D,s=1.2)
s_=free(side_,(0,0,0),('left','right'),bias=60);parts.append(s_);parts.append(free(side_,(0,0,0),('top','bottom'),bias=71))
def panel_(V):                                                             # the brushed face of each lug, inside a polished edge
    h=1 if V.v[0]>0 else -1;T=[(62,36),(68,32),(73,26.4),(77,19.6),(80,12),(81.4,3),(76.6,3),(73.4,4),(70,7),(66,9.4),(62,10.6)]
    return ''.join(path(pd([V.pr(0,v*y,z) for y,z in T]),'#a98a78',.8) for v in(-1,1))
parts.append(free(panel_,(0,0,0),('left','right'),bias=72))
if __name__=='__main__':finish(__file__,parts)
