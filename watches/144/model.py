# Numbers are in spec.yaml. Here only what the builder has no part for: the case as one arched plate that is not the same at 12 and at 6, with its artwork bent along, the oval side panels, and a lower strap end that sits deeper than the upper one.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
from shapely.geometry import Polygon as Po,box as Bx
made=make(__file__);S=load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'spec.yaml'));C=[(float(a),float(b)) for a,b in S['case']['points']];K=S['colours']
F=kit.Front('144/front.svg');ids=[i for i,e in enumerate(F.kids) if e.get('data-z')=='dial']
band=[i for i,e in enumerate(F.kids) if (e.get('data-part') or '').startswith('band')]
strap=lambda p:not p.g and p.extra and p.views is None                                      # the two halves of the strap
parts=[p for p in made if p.at!=(0,0,21.5) and p.bias not in(-22,300,400) and not(strap(p) and p.at[1]>0)]
T=lin([(-67,25),(-55,29.4),(-40,33.6),(-20,37.4),(0,39.2),(15,39),(30,37),(45,33.2),(58,28.4),(69.5,22.4)])       # height of the front along 12-6
Bz=plin([(-67,10),(-58,5),(-48,1),(-40,0),(48,0),(58,4),(69.5,11)])                          # underside
ys=[-67,-63,-59,-54.5]+[-54.5+i*6.1 for i in range(1,17)]+[46,49.4,52.8,55.5,58,60.5,63,65.5,67.5,69.4];ys=sorted(set(round(y,2) for y in ys))
R=plin(sorted((y,x) for x,y in C if x>45.9 and y<55.6));out=lambda y:R(y) if y<=55.5 else (max(0,82.6**2-(y+13.1)**2))**.5
face,side,end,under=[],[],[],[]
for a,b in zip(ys,ys[1:]):
    p,q=out(a),out(b)
    for x0,x1,u0,u1 in([(-p,-27.6,-q,-27.6),(27.6,p,27.6,q)] if b<=-54.5 else [(-p,p,-q,q)]):
        face.append([(x0,a,T(a)),(x1,a,T(a)),(u1,b,T(b)),(u0,b,T(b))]);under.append([(u0,b,Bz(b)),(u1,b,Bz(b)),(x1,a,Bz(a)),(x0,a,Bz(a))])
    side+=[[(p,a,Bz(a)),(q,b,Bz(b)),(q,b,T(b)),(p,a,T(a))],[(-p,a,T(a)),(-q,b,T(b)),(-q,b,Bz(b)),(-p,a,Bz(a))]]
end.append([(-out(69.4),69.4,Bz(69.4)),(out(69.4),69.4,Bz(69.4)),(out(69.4),69.4,T(69.4)),(-out(69.4),69.4,T(69.4))])
end[-1]=end[-1] if normal(end[-1])[1]>0 else end[-1][::-1];tip=end.pop()
for x0,x1,y in((-50.2,-27.6,-67),(27.6,50.2,-67),(-27.6,27.6,-54.5)):end.append([(x0,y,Bz(y)),(x1,y,Bz(y)),(x1,y,T(y)),(x0,y,T(y))])
fix=lambda L,k,s:[f if normal(f)[k]*s>0 else f[::-1] for f in L]
side=[f if normal(f)[0]*f[0][0]>=0 else f[::-1] for f in side]+[tip]
def panel(V):                                                                               # raised oval panel on each side
    h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
    if not h:return ''
    Y=[-50+i*4 for i in range(26)];w=lambda y:max(0,1-abs(y/50)**5)**.5
    m=lambda y:(T(y)+Bz(y))/2;g=lambda y:((T(y)-Bz(y))/2-3)*w(y)
    return path(pd([V.pr(h*(out(y)+.3),y,m(y)+g(y)) for y in Y]+[V.pr(h*(out(y)+.3),y,m(y)-g(y)) for y in Y[::-1]]),K['bright'],1.1)
parts.append(Part([(fix(under,2,-1),K['mid'],1.4),(fix(end,1,-1),K['light'],1.4),(side,K['light'],1.6),(fix(face,2,1),K['case'],1.6)],(0,0,20),None,panel,20))
def lip(V):                                                                                 # the short grooves of the lower lip, seen from 6
    if V.name!='bottom':return ''
    return ''.join(path(pd([V.pr(x,0,T(y:=((82.6**2-x*x)**.5-13.1))-.6),V.pr(x,0,max(T(y)-7,Bz(y)+1))],False),s=.8,c=K['dark']) for x in range(-44,45,2))
parts.append(free(lip,(0,60,20),('bottom',),bias=40))
parts.append(lay(F,ids,lambda x,y:T(y),(0,0,40),layer=2,bias=300))
b=S['band'];low=Bracelet(smooth([(54,13.6),(66,13.4),(76,11.4),(86,6),(96,-1.6),(108,-13),(120,-27.6),(142,-60)]),plin([(float(p),float(q)) for p,q in b['half']]),front=F,pattern=band,joints=[],thick=7,fill=K['leather'],edge=K['edge'],lining=K['lining'])
parts+=[p for p in low.parts() if p.at[1]>0]
def pin(V):                                                                                 # slotted screw of the lower strap bar
    h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0
    return path(pd([V.pr(h*45,61+3*cos(i*pi/8),9+3*sin(i*pi/8)) for i in range(16)]),K['screw'],1)+path(pd([V.pr(h*45,59,8),V.pr(h*45,63,10)],False),s=.9) if h else ''
parts.append(free(pin,(0,61,9),('left','right'),bias=19.5))
if __name__=='__main__':finish(__file__,parts)
