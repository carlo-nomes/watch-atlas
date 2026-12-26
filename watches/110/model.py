# Casio G-Shock DW-5000C-1A (1983). Case drawn 151 units wide = about 42 mm, so 1 mm = 3.6 units. About 13 mm thick = 47 units (estimate from the side photo).
# The front comes from draw.py. Side and back after the photos of one watch (WatchCharts listing) and Casio's own photo of the back.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
F=Front('110/front.svg');K,KL,KD='#33343a','#48494f','#26272b';M,ML,MD='#b7bbbe','#d3d6d8','#8e9396'
NS_,NB,NW=32,36,47                                   # strap 0-31, buttons 32-35, bumper 36, wings 37-46, frame 47, glass 48...
N=len(F.kids)-1
U=clockwise([p for i,p in enumerate(pts(F,36))])
BZ=pts(F,47)
TOP=table([(0,39),(58,39),(66,35.5),(75,29.5),(84.6,20)])          # the ends of the resin cover slope down to the strap
LOW=table([(0,13.5),(58,12.5),(68,8.5),(78,7.6),(84.6,13)])
def feet(V):  # upright edges of the stepped blocks
    o='';m=len(U)
    for i,(x,y) in enumerate(U):
        a,b=U[i-1],U[(i+1)%m];d1=(x-a[0],y-a[1]);d2=(b[0]-x,b[1]-y);l1,l2=hypot(*d1),hypot(*d2)
        if abs(x)<40 or l1<.1 or l2<.1 or abs(d1[0]*d2[1]-d1[1]*d2[0])<.25*l1*l2:continue
        nn=(d1[1]/l1+d2[1]/l2,-d1[0]/l1-d2[0]/l2);l=hypot(*nn) or 1;h=1 if nn[0]*x+nn[1]*y>0 else -1
        if dot((h*nn[0]/l,h*nn[1]/l,0),V.v)>.35:o+=path(pd([V.pr(x,y,14),V.pr(x,y,37)],False),s=.9)
    return o
hw=table([(55,53),(61.9,54.6),(84.6,45.7)])
def screws(V):
    h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0;o=''
    if h:
        for v in(-1,1):o+=spot((h*50.4,v*72.5,19.5),3.9,h,V,None,KD,.9)+spot((h*50.4,v*72.5,19.5),3.1,h,V,90 if v<0 else 60,ML)
    return o
parts=[body(circle(63),[(-9,0),(0,4),(0,7)],ML,bottom=ML,bias=-30),                                     # screwed steel back
 body(circle(65.5),[(0,7),(0,14)],M,bias=-28),                                                          # edge of the steel case
 solid([(U,13),(U,36.5),([(x*.975,y*.985) for x,y in U],39)],KD,KD,1.7,extra=feet,at=(0,0,14),bias=2)]
for v in(-1,1):
    ys=[52,58,62,68,75,84.6];prof=[(v*y,TOP(y)) for y in ys]+[(v*y,LOW(y)) for y in ys[::-1]]
    w=prism(prof,lambda y:-hw(abs(y)),lambda y:hw(abs(y)),K,K,K,1.7,at=(0,v*68,18),bias=4,crease=(0,5,6,11));w.extra=screws if v>0 else None;parts.append(w)
    p=drape(F,[37+(0 if v<0 else 5)+i for i in range(1,5)],lambda x,y:TOP(abs(y)),(0,v*68,18),bias=4.6);parts.append(p)
parts+=[solid([(BZ,38.5),(BZ,45),([(x*.985,y*.985) for x,y in BZ],47)],K,K,1.8,layer=1,at=(0,0,40)),flat(F,(48,N),46.8)]
for h,a in((1,90),(-1,270)):
    for y in(-26.2,26.2):parts.append(turned_part(a,[(66,6.1),(72.9,6.1),(74.2,4.9)],25,M,ML,at_xy=(0,y),bias=6))
curve=smooth([(76,17),(84,16),(90,11),(97,2),(105,-9),(114,-23),(127,-45)])
half=table([(76,42.5),(85,43.5),(99,40.6),(99.1,39),(111.4,36.8),(111.5,35.5),(124.3,33.5),(124.4,32.4),(139,31)])
b=Bracelet(curve,half,11,K,KD,None,F,(0,NS_-1),joints=(99,111.5));S=[]
for p,c,fl,st,sw in b.sh:
    X=[q[0] for q in p];Y=[q[1] for q in p];r=(max(X)-min(X))/2;S.append((circle(r,18,(max(X)+min(X))/2,(max(Y)+min(Y))/2) if c and r<5 else p,c,fl,st,sw))
b.sh=S;parts+=b.parts()
if __name__=='__main__':
    a=''
    for v in(-1,1):  # strap from behind: full width first, then the narrow tongue between the steel lugs, each with a sunk slot
        a+=poly([(-43,v*84),(43,v*84),(31,v*144),(-31,v*144)],K,1.8)
        for y0,y1,w in((91,100,31),(107,116,28),(123,132,25)):a+=f'<rect x="{-w}" y="{min(v*y0,v*y1)}" width="{2*w}" height="{y1-y0}" rx="4.2" fill="{KD}" stroke="{INK}" stroke-width="1.2"/>'
    b_=C_(65.5,M,1.7)
    lug=[(29,50),(45,50),(42.5,63),(41,80),(29,80)]
    for v in(-1,1):
        for h in(-1,1):b_+=poly([(h*x,v*y) for x,y in lug],M,1.5)
        b_+=f'<path d="M-29 {v*73}H29" stroke="{MD}" stroke-width="2.4" fill="none"/>'
        b_+=poly([(-26.5,v*56),(26.5,v*56),(26.5,v*85),(-26.5,v*85)],K,1.6)+f'<rect x="-17" y="{min(v*70,v*79)}" width="34" height="9" rx="4.3" fill="{KD}" stroke="{INK}" stroke-width="1.2"/>'
    b_+=C_(63,ML,1.7)
    for i in range(6):b_+=f'<g transform="rotate({60*i})"><rect x="-3.7" y="-60.6" width="7.4" height="7.6" fill="{MD}" stroke="{INK}" stroke-width="1.1"/></g>'
    b_+=C_(53.5,'#c6c9cb',1.3)
    T='#6f7478'
    # ring of words read clockwise from the top: maker, module number in a frame, reference (bar), JAPAN, ST. STEEL, 200M WATER RESISTANT
    def arc(t,a0,r=37,fs=7.4,step=8.6):
        o=''
        for i,ch in enumerate(t):
            A=a0+i*step
            if ch!=' ':o+=f'<text transform="rotate({f(A)}) translate(0 {-r})" y="2.6" font-size="{fs}">{ch}</text>'
        return o
    b_+=f'<g font-family="Arial, Helvetica, sans-serif" font-weight="700" text-anchor="middle" fill="{T}">'+arc('240',34)+arc('JAPAN B',97)+arc('ST. STEEL',160,step=7.6)+arc('200M WATER RESISTANT',232,step=5.95,fs=6.8)
    b_+='<text x="0" y="9.5" font-family="Georgia, Times New Roman, serif" font-style="italic" font-size="12.5">Resistant</text></g>'
    b_+=f'<g transform="rotate(42.6)"><rect x="-9.8" y="-41.6" width="19.6" height="9.2" rx="2" fill="none" stroke="{T}" stroke-width="1"/></g>'
    b_+=arcbar(37,-10,20,3,MD)+arcbar(37,62,88,3,MD)+bar(0,-5,27,5.4,MD)+bar(0,17,24,2.4,MD)
    write_back(110,[32,33,34,35,36,37,42],b_,F,before=a);sheet(110,parts)
