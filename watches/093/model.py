# Cartier Panthere, small. Case 140 units = 23 mm, so 1 mm = 6.1 units. Thickness 6 mm = 36.5 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD='#c3c7ca','#d8dbdd','#9aa0a4';G,GL_,GD='#dfb052','#edcb7f','#b98735';B1='#2c3f97'
F=Front('093/front.svg');O=Polygon(pts(F,56));O=O if O.is_valid else O.buffer(0)
def w(h):
    T=[]
    for i in range(2,195):
        d=i/2;g=O.intersection(LineString([(0,d),(h*200,d)]));
        if not g.is_empty:T.append((d,max(abs(g.bounds[0]),abs(g.bounds[2]))))
    return table(T)
wl,wr=w(-1),w(1)
top=[(0,25.5),(66,25.5)]+smooth([(70,24.8),(78,20.5),(87,13),(94,5),(97,0)])
low=[(0,3),(62,3)]+smooth([(68,2),(77,-1),(87,-5),(95,-7),(96.6,-5)])
def guard(V):  # edges of the two points beside the crown, seen from 3 o'clock
    return ''.join(path(pd([V.pr(80,v*q,3.6),V.pr(80,v*q,25)],False),s=1.1) for v in(-1,1) for q in(13.6,15.6))
crown=[turned_part(90,[(69,8.6),(80,8.6),(81.2,7.4)],14,M,ML,n=6,phase=pi/6,bias=30,ring=.7),turned_part(90,[(81,5.4),(83.5,5.4),(85.4,5)],14,ML,ML,bias=34),
 turned_part(90,[(85.4,5),(88,4.6),(90.4,3),(92,.9)],14,B1,B1,bias=38,s=1.3)]
parts=[rsolid(66,64,18,[(-1.5,0),(0,1.2),(0,3)],ML,None,bias=-30),
 rsolid(40,69,1,[(0,3),(0,25.5)],M,M,bias=-20,s=1.6),
 rsolid(58,58,15,[(0,25),(0,28),(-1.2,31),(-3.5,33),(-6.5,34)],G,G,layer=1,at=(0,0,14)),
 flat(F,(61,76),34),lift(flat(F,(77,87),32.5),5),
 rsolid(45.5,45.5,4,[(0,34),(-.5,36),(-2,36.5)],GL,GL,s=1.1,layer=1,views=SIDES,bias=5)]+plank2(top,low,39,wl,wr,M,M,MD,q=2.5)+crown+[free(guard,(75,0,14),('right',))]
curve=smooth([(69.5,13),(70.2,17),(74,19),(80,18),(89.5,13.4),(100,6),(111,-4),(124,-18),(142,-40)])
b=Bracelet(curve,39.6,12,M,MD,None,F,(0,51),joints=(89.8,));parts+=b.parts()
if __name__=='__main__':
    a='';gr='#7b8287'
    X=[-39.7,-23.7,-7.7,8.3,24.3]
    for v in(-1,1):
        for k,x in enumerate(X):
            gold=k in(1,3);c=G if gold else M;J=[70,109.8,150] if gold else [70,90,130,170]
            for p,q in zip(J,J[1:]):
                y0,y1=sorted((v*p,v*q));a+=f'<rect x="{x}" y="{y0+.5:g}" width="15.4" height="{y1-y0-1:g}" rx="1.8" fill="{c}" stroke="{INK}" stroke-width="1.3"/>'
                m=(p+q)/2
                if not gold and q-p>30 and m<130:a+=f'<rect x="{x+5.2:g}" y="{v*m-8:g}" width="5" height="16" rx="2.5" fill="{MD}" stroke="{INK}" stroke-width=".9"/>'
                if gold and p==70:a+=f'<rect x="{x+5.2:g}" y="{v*92-8:g}" width="5" height="16" rx="2.5" fill="{GD}" stroke="{INK}" stroke-width=".9"/>'
        a+=f'<path d="M-39 {v*79}H39" stroke="{INK}" stroke-width="4.6"/><path d="M-39 {v*79}H39" stroke="{MD}" stroke-width="2.4"/>'
    r=lambda w_,h,q,f_,s:f'<rect x="{-w_}" y="{-h}" width="{2*w_}" height="{2*h}" rx="{q}" fill="{f_}" stroke="{INK}" stroke-width="{s}"/>'
    b_=r(66,64,18,ML,1.8)+f'<rect x="-63" y="-61" width="126" height="122" rx="15.5" fill="none" stroke="{MD}" stroke-width="1"/>'
    for x in(-1,1):
        for y in(-1,1):
            for p,q,t in((42,56,20),(59,39.5,-35)):b_+=C_(4.1,M,1.1,x*p,y*q)+f'<path d="M{x*p-3.6} {y*q}h7.2" transform="rotate({t*x*y+30} {x*p} {y*q})" stroke="{INK}" stroke-width="1.2"/>'
    b_+=bar(0,-36,48,6,MD)+bar(0,2,72,3.4,MD)+bar(0,12,46,3.2,MD)+bar(0,22,54,3.2,MD)+bar(0,32,18,3.2,MD)
    write_back(93,[52,53,54,55,56],b_,F,before=a);sheet(93,parts)
