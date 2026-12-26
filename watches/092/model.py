# Jaeger-LeCoultre Calibre 101, white gold, about 1940. 5.5 mm wide = 44 units, so 1 mm = 8 units. About 6 mm = 48 units thick with the crown on the back.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD='#c6c9cb','#dadbdc','#a3a8ab'
F=Front('092/front.svg');K=[int(v) for v in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ids.txt')).read().split()]
nb,case,l0,l1,d0,d1=K
box=lambda w,h:[(-w,-h),(w,-h),(w,h),(-w,h)]
CY=-45
def crown():
    P=[]
    n=48;c=lambda r,z:[(r*sin(2*pi*i/n),CY-r*cos(2*pi*i/n),z) for i in range(n)]
    A,B=c(16,0),c(16,7.5);S=[]
    for i in range(n):
        q=[A[i],A[(i+1)%n],B[(i+1)%n],B[i]];m=(sum(p[0] for p in q),sum(p[1]-CY for p in q),0);S.append(q if dot(normal(q),m)>=0 else q[::-1])
    def ex(V):
        o=''
        for i in range(30):
            a=2*pi*(i+.5)/30
            if sin(a)*V.v[0]-cos(a)*V.v[1]>.1:o+=path(pd([V.pr(16*sin(a),CY-16*cos(a),.5),V.pr(16*sin(a),CY-16*cos(a),7)],False),s=.8)
        return o
    return Part([(S,M,1.5),([A[::-1] if normal(A)[2]>0 else A],ML,1.5)],(0,CY,3),None,ex,-20)
def seams(V):
    o=''
    if abs(V.v[0])>.05: # link joints on the edge
        h=1 if V.v[0]>0 else -1
        for y in (-71,5,43,81):o+=path(pd([V.pr(h*22,y,30),V.pr(h*22,y,48)],False),s=1.1)
    return o
parts=[crown(),solid([(box(20,96),7.5),(box(21.2,97.2),9.5),(box(21.2,97.2),29)],M,None,1.6,bias=-10,at=(0,0,0)),
 solid([(box(22,98),29),(box(22,98),46),(box(20.8,97),48)],ML,ML,1.7,extra=seams,at=(0,0,1)),
 flat(F,(l0,l1),48),lift(flat(F,(d0,d1),47),3),
 solid([([(-17,-50),(17,-50),(17,-16),(-17,-16)],48),([(-16,-49),(16,-49),(16,-17),(-16,-17)],49.6)],GL,GL,1,views=SIDES,layer=1,bias=5)]
curve=smooth([(98,48),(104,47.4),(111,45.4),(118,42),(124,38),(136,28)])
b=Bracelet(curve,22,16,ML,M,None,F,(0,nb),joints=(),close=False);parts+=b.parts()
def ends(V):
    h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0;o=''
    if h:
        for y in(-109,119):o+=path(pd([V.pr(h*22,y,b.z(y)),V.pr(h*22,y+(-9 if y>0 else 9)*.9,b.z(y)-13)],False),s=1.1)
    return o
parts.append(free(ends,(0,0,0),('left','right')+TURN,60))
if __name__=='__main__':
    a=''
    for v in(-1,1):
        for x0,x1,J in((-22,-7.6,(98,114,146)),(-7.6,7.6,(98,130,146)),(7.6,22,(98,114,146))):
            for p,q in zip(J,J[1:]):y0,y1=sorted((v*p,v*q));a+=f'<rect x="{x0}" y="{y0}" width="{x1-x0:g}" height="{y1-y0}" rx="1" fill="{MD if x0==-7.6 else M}" stroke="{INK}" stroke-width="1.3"/>'
    r=lambda w_,h,f_,s:f'<rect x="{-w_}" y="{-h}" width="{2*w_}" height="{2*h}" rx="1.5" fill="{f_}" stroke="{INK}" stroke-width="{s}"/>'
    c=r(22,98,M,1.8)+r(20,95.5,ML,1.5)
    for y,t in((-86,30),(86,-40)):c+=C_(4.6,M,1.2,0,y)+f'<path d="M-4 {y}h8" transform="rotate({t} 0 {y})" stroke="{INK}" stroke-width="1.4"/>'
    c+=C_(16,M,1.7,0,CY)+f'<g transform="translate(0 {CY})">'+ticks(13,16,30,.9,INK)+'</g>'+C_(12.4,ML,1,0,CY)
    c+=bar(0,14,24,2.8,MD)+bar(0,22,16,2.4,MD)+bar(0,52,20,2.4,MD)
    write_back(92,[],c,F,before=a);sheet(92,parts)
