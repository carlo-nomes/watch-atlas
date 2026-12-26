# Patek Philippe Golden Ellipse, small oval type (ref. 3548 and similar), about 27 mm wide. Case 140 units, so 1 mm = 5.2 units. About 5.8 mm = 30 units thick (dealers list 5.8 and 6 mm).
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from parts import *
F=Front('072/front.svg');M,ML,MD='#d9b13f','#ecd079','#a67d1c';DARK,EDGE,LIN_='#24242a','#17171b','#cfc7bb'
O=F.outline(9,120)
def tongue(v):  # one wide lug in the middle, under the case; the strap has a cut-out for it
    return prism([(v*58,1),(v*58,9),(v*73,9),(v*80,7.5),(v*81.5,4.5),(v*79,1.5),(v*72,.6)],-11.4,11.4,ML,M,M,1.4,bias=40,views=('top','bottom'))
parts=[body(O,[(-15,0),(-9,1.3),(-3.6,5.6),(-.8,10.1),(0,14.1)],M,bottom=M),
 body(O,[(0,14.1),(-.2,17.9),(-1.6,22.8),(-4.4,26.2),(-7.7,27.3)],ML,cap=ML,layer=1),
 flat(F,(11,len(F.kids)-1),27.3),
 body(F.outline(11,96),[(0,27.2),(-1,29.1),(-7,30.2)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 rod(90,68,77.5,10.6,14.5,M,ML,ridges=22,cap_ring=.7),tongue(1),tongue(-1)]
parts+=Band(strap_curve(73.5,2,.85),47,8.5,DARK,EDGE,LIN_,F,[0,1,2,3,4,5]).parts()
if __name__=='__main__':
    t='matrix(-1 0 0 1 100 140)';d=lambda k,cut=0:pd([(100-x,140+max(-cut,min(cut,y)) if cut else 140+y) for x,y in grow(O,k)])
    a=lining(47,68,142,DARK,LIN_,15,'#4a4a52')
    for v in(1,-1):a+=P(f'M88 {f(140+v*62)}V{f(140+v*81.5)}H112V{f(140+v*62)}Z',ML,1.5)+P(f'M100 {f(140+v*69)}V{f(140+v*79.5)}','none',2.6)
    a+=P(d(0,68.5),M,2)+P(d(-3.4,67),'none',2,ML)+P(d(-9.5,65.4),ML,1.2)
    a+=P(''.join(f'M{x} {f(140-60+abs(x-100)**2/95)}V{f(140+60-abs(x-100)**2/95)}' for x in range(48,154,5)),'none',.5,'#cfae55')
    a+=P(d(-9.5,65.4),'none',1.2)+C(55.4,'none',.7,'#b08d34')
    back(72,'6-8',a);sheet(72,parts)
