# Pasha de Cartier 35 mm. Ring 146 units = 35 mm, so 1 mm = 4.17 units. Thickness 9.37 mm = 39 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD,DK='#c9cdd0','#e4e7e9','#a2a8ad','#8f959a';BL='#2f3f8f'
F=Front('094/front.svg')
sq=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def chain(V):   # the small link that holds the cap, just below the crown
    if V.v[0]<.2:return ''
    P=[(74.8,13.5,16),(77,17.5,17.5),(76.4,23,16.5),(73,30,15),(69,36,14)];q=[V.pr(*p) for p in smooth(P)]
    return path(pd(q,False),s=4.6)+path(pd(q,False),s=2.4,c=ML)+path(pd([V.pr(*p) for p in [(71.6,33,10),(72.4,28,10),(72.4,28,19),(71.6,33,19)]]),M,1.3)
parts=[body(circle(67.5),[(-1.5,0),(0,1.5),(0,3)],ML,bottom=ML,bias=-26),
 body(circle(71),[(0,3),(0,18.5)],'#b6bbbf',bias=-22),
 body(circle(73),[(-.8,18.5),(0,20),(0,23),(-2,26),(-15.8,33.6)],M,cap=M,layer=1),
 body(circle(56.8),[(0,33.4),(0,36.5),(-2,37.6)],ML,cap=ML,s=1.3,layer=1,bias=2),
 flat(F,(66,104),37.6),
 body(circle(54),[(0,37.5),(-.6,39),(-10,39.2)],GL,s=1.1,layer=1,views=SIDES,bias=5),
 turned_part(90,[(69,6),(75,6),(75.2,14),(76.2,15),(85.6,15),(86.6,13.6),(86.7,9),(89,7)],13,M,ML,ridges=30,rr=(76.2,85.6,15),bias=4),
 turned_part(90,[(89,5.8),(92,5),(94.5,3),(95.6,.8)],13,BL,BL,bias=9,s=1.3),
 free(chain,(74,24,14),('right','top','bottom')+TURN,12)]
for v in(-1,1):
    a,b=sorted((v*58,v*82));parts.append(solid([(sq(-23,23,a,b),4),(sq(-23,23,a,b),14),(sq(-20,20,a+1.5,b-1.5),15.5)],DK,M,1.5,at=(0,v*70,2)))
    for h in(-1,1):parts.append(turned_part(h*90,[(39,9.5),(42.7,9.5),(46.5,8.3),(49.5,5.5),(50.8,2)],8,ML,ML,at_xy=(0,v*75.5),bias=6))
curve=[(62,12.5),(66,15.5),(72,16.6)]+smooth([(78,16.6),(88,14.6),(98,9),(108,1),(116,-7),(124,-16.5),(142,-40)])
b=Bracelet(curve,39.5,11,M,M,None,F,list(range(0,22))+list(range(28,50)),joints=(92,96,122,124));lift_=b.parts()
for p in lift_:p.bias=-14
parts+=lift_
if __name__=='__main__':
    a=''
    for v in(-1,1):
        R=lambda x,y0,y1,w,f_,s=1.6,r=1:(lambda p,q:f'<rect x="{x}" y="{p:g}" width="{w}" height="{q-p:g}" rx="{r}" fill="{f_}" stroke="{INK}" stroke-width="{s}"/>')(*sorted((v*y0,v*y1)))
        a+=R(-24,60,146,48,MD,2)
        for y in(83,91,99,113,121,129):a+=f'<path d="M-24 {v*y}H24" stroke="#6e747a" stroke-width="1.1"/>'
        for x in(-39.5,24):
            for p,q in((62,92),(96,122),(126,146)):a+=R(x,p,q,15.5,M,2)
            for p in(92,122):a+=R(x+.8,p,p+4,14,ML,1.2)
        a+=R(-23,60,82,46,DK)+R(-16,66,80,32,M,1.2,3)
        for k in range(-12,13,4):a+=f'<path d="M{k} {v*68}V{v*78}" stroke="#6e747a" stroke-width=".9"/>'
    b_=C_(73,M,2)+C_(71,M,1)+C_(67.5,ML,1.6)
    for i in range(8):t=22.5+45*i;x,y=61*sin(D(t)),-61*cos(D(t));b_+=C_(3,M,1.1,x,y)+f'<path d="M{f(x-2.6)} {f(y)}h5.2" transform="rotate({40*i+20} {f(x)} {f(y)})" stroke="{INK}" stroke-width="1.1"/>'
    b_+=arcbar(56.5,-62,-32,2.6,MD)+arcbar(56.5,32,60,2.6,MD)+arcbar(56.5,-14,14,3.4,MD)+arcbar(56.5,75,105,2.6,MD)+arcbar(56.5,212,148,2.6,MD)+arcbar(56.5,285,255,2.6,MD)
    b_+=C_(48,ML,1.4)+f'<clipPath id="win94"><circle r="45.5"/></clipPath>'+C_(45.5,'#d0d4d7',1.2)+'<g clip-path="url(#win94)">'
    # movement: bridges on the right, balance wheel at the lower right, silver weight on the left
    b_+=poly([(-6,-50),(-6,-16),(8,-8),(14,10),(4,22),(6,50),(50,50),(50,-50)],'#8a9095',1)
    b_+=poly(smooth([(-4,-44),(12,-44),(30,-34),(41,-14),(38,4),(24,8),(12,2),(6,-14),(-6,-20)]),'#dfe2e4',1.1)
    b_+=C_(12.5,'#5a5f64',1,24,25)+C_(10.6,'none',2.6,24,25,'#d6a93f')+f'<path d="M24 15V35M14 25H34" stroke="#d6a93f" stroke-width="1.4"/>'+poly(smooth([(8,24),(14,17),(24,21),(29,26),(24,29),(14,31),(8,24)]),'#dfe2e4',1)+C_(1.8,'#a8386b',.6,24,25)
    for x,y in((15,-24),(26,-12)):b_+=C_(2,'#a8386b',.6,x,y)
    for x,y in((8,-36),(30,-26),(33,-5),(18,-8)):b_+=C_(2.4,'#8f959a',.8,x,y)+f'<path d="M{x-2} {y-1}l4 2" stroke="{INK}" stroke-width=".8"/>'
    b_+=f'<path d="M-3 -46A46 46 0 0 0 -3 46L-1 24Q-3 17 6 12A13 13 0 0 0 6 -12Q-3 -17 -1 -24Z" fill="#eceeef" stroke="{INK}" stroke-width="1.4"/>'
    b_+=''.join(f'<path d="M{x} -40V40" stroke="#cfd3d6" stroke-width="1"/>' for x in(-34,-26,-18,-10))+f'<path d="M-20 -18V18" stroke="#6e747a" stroke-width="3.6" stroke-linecap="round"/>'+arcbar(39,318,222,2.2,'#6e747a')
    b_+=C_(10.5,'#7d8388',1.2)+''.join(C_(2.2,'#b9bec2',.7,5.4*sin(D(t)),-5.4*cos(D(t))) for t in(0,120,240))+'</g>'
    write_back(94,[24,25,26,27,52,53,54,55,56,57,58,59,60,61,62,63],b_,F,before=a);sheet(94,parts)
