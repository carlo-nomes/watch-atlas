# MoonSwatch Mission to Jupiter. Ring 146 units = 42 mm, so 1 mm = 3.48 units. Thickness 13.25 mm = 46 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD='#bda88c','#d3c1a6','#9a876d';RG='#e6ddcf';S,SE,LI='#24262a','#17181b','#3a3d42'
F=Front('096/front.svg');O=Polygon(pts(F,9)).buffer(0)
def w(h):
    T=[]
    for i in range(1,174):
        d=i/2;g=O.intersection(LineString([(0,d),(h*200,d)]))
        T.append((d,abs(g.bounds[2] if h>0 else g.bounds[0]) if not g.is_empty else T[-1][1]))
    return table(T)
wl,wr=w(-1),w(1);T_=[d for d in range(0,88)]
wr=table([(0,76.3),(8,75.8),(18,73.8),(30,70),(41,65)]+[(d,wl(d)) for d in range(46,88)])
top=[(0,27),(50,27)]+smooth([(56,25.8),(66,20),(76,11.6),(83,3.6),(86.5,-1.6)])
low=[(0,11),(52,11)]+smooth([(58,9.6),(67,4),(76,-3),(82,-8.6),(86.3,-10.4)])
tz=table(top)
def ledge(V):  # the bevel that runs along the right side, with the flat blocks between the buttons
    if V.v[0]<.3:return ''
    return ''.join(path(pd([V.pr(wr(y)+.1,v*y,20.5) for y in (y0,(y0+y1)/2,y1)],False),s=1) for v in(-1,1) for y0,y1 in((12.5,27),(46,84)) if y1<60)
parts=[body(circle(60),[(-10,0),(-4,.6),(-1,3),(0,11)],M,bottom=M,bias=-26),
 body(circle(68),[(0,11),(0,27.5)],M,bias=-20),
 body(circle(73),[(-1.6,27),(0,28.4),(0,30.6),(-1.8,32.4)],RG,cap=RG,layer=1),
 flat(F,[18]+list(range(21,71)),32.4),lift(flat(F,[19,20]+list(range(71,121)),32),5),
 body(circle(61.5),[(0,32.4),(-.4,38.5),(-3,42.4),(-12,45),(-30,46)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 dome(61,[(0,32.4),(-.4,38.5),(-3,42)]),
 turned_part(90,[(70,9),(74.6,9),(75,11.5),(83,11.5),(84,10.6)],18.5,M,ML,ridges=22,rr=(75,83,11.5),bias=8),free(ledge,(75,0,18),('right',)+TURN,2)]
for a in(60,120):parts.append(turned_part(a,[(66,4),(74.6,4),(75,7.5),(84.2,7.5),(85,6.8)],18.5,M,ML,bias=6))
parts+=plank2(top,low,37,wl,wr,M,M,MD,q=3)
parts.append(lay(F,list(range(10,18)),lambda x,y:tz(abs(y))+.1,(0,0,20),bias=30))
curve=smooth([(70.5,3),(71,6.2),(73.5,8.6),(77,8.8),(84,5.6),(94,-1.4),(106,-11.6),(117,-22.6),(126,-32.6),(142,-52)])
parts+=Band(curve,36.5,8,S,SE,LI,F,(0,4)).parts()
if __name__=='__main__':
    a=''
    for v in(-1,1):
        y=lambda q:v*q
        a+=poly([(-36.5,y(58)),(36.5,y(58)),(36.5,y(146)),(-36.5,y(146))],LI,2)+f'<path d="M-36 {y(80)}H36M-32 {y(80)}V{y(146)}M32 {y(80)}V{y(146)}" fill="none" stroke="#5a5e65" stroke-width="1.1" stroke-dasharray="4 2.4"/>'
    b=C_(73,RG,1.4)+C_(68,M,1.6)+C_(60,ML,1.7)+C_(57.5,'none',.8,c=MD)+C_(47,'none',.9,c=MD)
    for p,q in((-58,-32),(-24,12),(20,64),(82,128),(136,196),(204,250),(258,294)):b+=arcbar(52.2,p,q,3.2,MD)
    b+=C_(20.5,'#8f7a5e',1,0,-26)+C_(19,'#b9a184',1.3,0,-26)+arcbar(25.5,238,122,2.8,'#e2532f',0,-26)
    b+=bar(0,10,34,5.4,MD)+bar(0,19,26,2.8,MD)+bar(0,25,36,2.8,MD)+bar(0,31,34,2.8,MD)+bar(0,37,28,2.8,MD)
    write_back(96,[5,6,7,8,9],b,F,before=a);sheet(96,parts)
