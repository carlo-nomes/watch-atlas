# Historiques 222. Case 148 units = 37 mm, so 1 mm = 4.0 units. Thickness 7.95 mm = 32 units.
from extra import *
G,GL,GD,LN='#d9ae62','#ecc985','#b98a43','#94692e'
F=Front('031/front.svg');c=contour(F.shapes([5])[0][0])
top=[(0,20.5),(73,20.5),(90,6)];low=[(0,0),(66,0),(80,-3),(90,-8)]
prof=[(-d,z) for d,z in top[::-1]]+top[1:]+[(d,z) for d,z in low[::-1]]+[(-d,z) for d,z in low[1:]]
case=prism(prof,lambda y:-c(y),lambda y:c(y),GL,G,G,1.7,at=(0,0,10),crease=(0,1,3,4))
half=lambda d:50-(d-90)*.05
b=Band([(90,6)]+[(90+d,6-.42*d-.008*d*d) for d in range(4,60,4)],half,8,G,G,None,F,[0,1,11],s_=1.6)
def hexes(V): # first six-sided link, half on the sloped end of the case
    if V.v[2]<.01:return ''
    z=lambda y:20.5-(y-73)*14.5/17 if y<90 else b.z(y)
    P=[(-34,90),(-25,82),(25,82),(34,90),(25,98),(-25,98)]
    return ''.join(poly([V.pr(x,v*y,z(y)) for x,y in P],GL,1.2) for v in(-1,1))
def badge(V):return f'<use href="#{K}" transform="{V.m(20.5)}"/>'
bez=F.outline(12,96);R=72.4
mid=[p for p in F.outline(5,240) if abs(p[1])<73]
parts=[body(mid,[(0,0),(0,20.5)],G,s=1.7,views=('top','bottom'),bias=-1),body(circle(66),[(-3,-3.5),(0,0)],G,bottom=G),case,
 body(circle(R),[(0,20.5),(0,22),(-1.5,26.5),(-4,27.6)],GL,cap=GL,layer=1,at=(0,0,24)),
 body(circle(60),[(0,27.6),(-1,28.6)],'#cfe3ee',s=1,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,(12,13),27.6),flat(F,[14],20.5),dial(F,[15],27.6),
 turned_part([(72,6),(74,9),(76,9.6),(83,9.6),(87,6.6)],10,side=G,cap=GL,ridges=8,line=LN)]
fh=free(hexes,(0,0,24),('turned30','turned50'),bias=2);parts.append(fh)
def notches(V): # cut-outs in the edge of the ring, seen from the side
    o=''
    for i in range(22):
        a=2*pi*i/22;n=(sin(a),-cos(a),0)
        if dot(n,V.v)>.12:
            p=lambda q,z:(R*sin(a+q),-R*cos(a+q),z);o+=poly([V.pr(*p(-.055,26.8)),V.pr(*p(.055,26.8)),V.pr(*p(.04,23)),V.pr(*p(-.04,23))],LN,.9)
    return o
parts.append(Part([],(0,0,25),('left','right','top','bottom'),notches,bias=3,layer=1))
parts+=band_parts(b,(115,))
if __name__=='__main__':
    W='#f3dba6';S='#b9bcc0'
    o=C_(71,G,1.6)+C_(67,GL,1)+C_(51.5,G,1.2)+C_(49.5,'#8f9297',1.4)
    o+='<clipPath id="c31"><circle r="49"/></clipPath><g clip-path="url(#c31)">'
    o+=C_(49,'#c6c9cc',0)+C_(43,'none',1,c='#8b9095')+C_(37,'none',.9,c='#8b9095')
    o+=C_(11,S,1,-6,-26)+C_(8,'#a9adb1',1,-20,-19)+C_(2.2,'#7d8186',.7,-6,-26)+C_(1.8,'#7d8186',.7,-20,-19)+C_(5,'#aeb2b6',1,10,-30)
    o+=''.join(C_(2,'#8e4a86',.8,x,y) for x,y in((20,-25),))+''.join(C_(2.6,'#8a8f94',.8,x,y)+path(f'M{x-1.8} {y+1}L{x+1.8} {y-1}',s=.7) for x,y in((-32,-35),(-40,-18),(38,-19),(15,-45),(-44,-6),(42,-7)))
    o+=path('M-49 -1L-22 -7A23 23 0 1 1 22 -7L49 -5V60H-49Z','#e0b577',1.4)
    o+=path('M-46 5A46 46 0 0 0 46 5',s=1,c=LN)+path('M-37 9A38 38 0 0 0 37 9',s=.9,c=LN)
    o+=''.join(C_(1.7,W,.5,41.7*sin(D(a)),-41.7*cos(D(a)),LN) for a in range(110,255,14))
    o+=C_(16,'#e0b577',1.1)+C_(12,S,1.1)+C_(2,'#4a4d52',0)+''.join(C_(2.2,'#8a8f94',.7,6.5*sin(D(a)),-6.5*cos(D(a))) for a in(0,120,240))+bar(0,25,20,3.4,LN)+'</g>'+C_(49.5,'none',1.4)
    for a,e in((-32,-4),(8,36),(246,258),(285,296),(92,106),(128,146),(164,196)):o+=arcbar(59.5,a,e,3.2,GD)
    d=''
    for v in(-1,1):d+=poly([(-34,v*90),(-25,v*81),(25,v*81),(34,v*90),(25,v*99),(-25,v*99)],GL,1.3)
    write_back(31,[0,1,2,3,4,5,8],path('M-46 -72L-50 -90H50L46 -72M-46 72L-50 90H50L46 72',s=0)+d+o,F)
    sheet(31,parts)
