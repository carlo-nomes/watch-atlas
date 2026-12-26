# Seiko TV Watch. Case 142 units = 39.8 mm, so 1 mm = 3.57 units. Thickness 11.1 mm = 40 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD,DK='#cdd0d1','#e6e8e8','#a5a9ab','#1d1f22'
F=Front('099/front.svg');n=len(F.kids)
C=[(-59,-66),(59,-66),(71,-53),(71,0),(66,7),(66,56),(54,68),(-54,68),(-66,56),(-66,7),(-71,0),(-71,-53)]
def ins(P,d):
    g=Polygon(P).buffer(-d,join_style=2);q=list(g.exterior.coords)[:-1]
    return [min(q,key=lambda t:hypot(t[0]-x*(1-d/70),t[1]-y*(1-d/68))) for x,y in P]
sq=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def corners(V):
    o=''
    for x,y in C:
        d=(x/90,y/90,0)
        if dot(d,V.v)>.12 or (abs(V.v[1])>.5 and y*V.v[1]>0):o+=path(pd([V.pr(x,y,5.6),V.pr(x,y,25)],False),s=1)
    return o
case=solid([(ins(C,2),3),(C,5),(C,27)],M,M,1.5,extra=corners,at=(0,0,5))
def contacts(V):
    o=''
    if V.v[2]>.01 or V.v[1]<-.5:
        q=lambda x,y,z:V.pr(x,y,z)
        if V.v[2]>.01:o+=path(pd([q(-41.5,-79.4,19.6),q(41.5,-79.4,19.6),q(41.5,-66.6,19.6),q(-41.5,-66.6,19.6)]),DK,1.2)+''.join(path(pd([q((i-2.5)*8.3+1.7*cos(k*pi/6),-72+1.7*sin(k*pi/6),19.2) for k in range(12)]),'#e9e4d2',.5) for i in range(6))
        else:o+=path(pd([q(-41.5,-80,11),q(41.5,-80,11),q(41.5,-80,18),q(-41.5,-80,18)]),DK,1.2)
    return o
def blk(v):
    a,b=sorted((v*64,v*80));e=v*80
    P=[[(x,y) for x,y in sq(-49,49,a,b)]]
    return solid([(P[0],5),(P[0],17.8),([(x*.995,y if y!=e else y-v*1.2) for x,y in P[0]],19.6)],MD,MD,1.7,at=(0,v*40,0))
parts=[rsolid(56,58,9,[(-2,0),(0,1.2),(0,4)],ML,None,bias=-20),case,blk(-1),blk(1),free(contacts,(0,-41,4),None,8),
 solid([(rrect(63,60,6,cy=-3),27),(rrect(63,60,6,cy=-3),32.5),(rrect(61.6,58.6,5,cy=-3),34)],ML,ML,1,layer=1,at=(0,0,14)),
 flat(F,(25,n-1),34),
 solid([(rrect(57,54.5,5,cy=-3.5),34),(rrect(56.4,53.9,5,cy=-3.5),38.4),(rrect(54,51.5,4,cy=-3.5),40)],GL,GL,1.2,layer=1,views=SIDES,bias=5,at=(0,0,20))]
for h,y in((1,-42),(1,-8),(-1,-30)):parts.append(turned_part(h*90,[(68,2.6),(72,2.6),(72.2,4),(75.6,4),(76.4,3.3)],15,M,ML,at_xy=(0,y),bias=6))
curve=smooth([(79.6,14.5),(86,13.6),(94,10.4),(103,4.6),(112,-3),(119,-10),(126,-18),(142,-40)])
half=table([(76,44),(144,38.6)])
b=Bracelet(curve,half,7,M,M,None,F,(0,15),joints=(93,109.7),close=False);parts+=b.parts()
if __name__=='__main__':
    # Back after a photo of a T001-5010 (digital-watch.com): plain brushed plate that snaps on, cut corners, sloped rim, small lettering low in the middle.
    a=''
    for v in(-1,1):
        for p,q in((76,92.6),(93,109.5),(110,126.5),(127,146)):
            a+=poly([(-half(p),v*p),(half(p),v*p),(half(q),v*q),(-half(q),v*q)],MD if p==76 else M,2)
            if p==76:a+=f'<path d="M{-half(p)+4} {v*84.3}H{half(p)-4}" stroke="{INK}" stroke-width="1"/>'
            elif p==93:a+=C_(1.6,MD,.9,-24,v*101.2)+C_(1.6,MD,.9,24,v*101.2)
            else:a+=f'<path d="M-15 {v*p}V{v*q}M15 {v*p}V{v*q}" stroke="{INK}" stroke-width="1.2"/>'
    oct_=lambda w_,h,c:[(-w_+c,-h),(w_-c,-h),(w_,-h+c),(w_,h-c),(w_-c,h),(-w_+c,h),(-w_,h-c),(-w_,-h+c)]
    O1,O2=oct_(59.5,62.5,8.5),oct_(54,57,6)
    b_=poly(O1,M,1.8)+poly(O2,ML,1.1)+''.join(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{INK}" stroke-width=".9"/>' for (x1,y1),(x2,y2) in zip(O1,O2))
    b_+=''.join(f'<path d="M{x} {-f_}V{f_}" stroke="#d2d5d6" stroke-width=".8"/>' for x,f_ in((-42,50),(-28,54),(-14,54),(0,54),(14,54),(28,54),(42,50)))
    b_+=bar(0,14,26,3.6,MD)+bar(0,21,44,2.6,MD)+bar(0,27,36,2.6,MD)+bar(0,33,30,2.6,MD)+bar(0,39.5,32,2.8,MD)
    write_back(99,[16,17,18,19,21,22],b_,F,before=a);sheet(99,parts)
