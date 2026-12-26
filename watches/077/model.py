# Seiko SKX007. Case 144 units = 42.5 mm, so 1 mm = 3.4 units. 13.4 mm = 45.5 units thick.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from parts import *
F=Front('077/front.svg');n=len(F.kids);M,ML,MD='#c9cbce','#dfe1e3','#8e9196';RUB,RUBE='#26262a','#19191c'
L=plin([(0,69),(10,70),(28,70),(61,55),(74,48),(78,39.6)])
def Rr(y):
    if y<2:return L(y)
    return plin([(2,68.5),(8,73.5),(17,79.5),(25,73),(41,69),(51,64),(58,56),(66,53.5),(75,47),(78,39.6)])(y)
top=lin([(0,27),(36,26.5),(55,24),(68,19.5),(78,14)]);bot=lin([(0,9),(35,9),(55,7),(70,3),(78,1)])
fl=flank(1,78,39.5,Rr,top,bot,M,ML,MD,(72,7.5,1.6),None,F,n=78);fl.at=(52,0,12)
fr=flank(-1,78,39.5,L,top,bot,M,ML,MD,(72,7.5,1.6),None,F,n=78)
def facets(p,h,out):  # outer side in small pieces, so that the crown guard has depth from every direction
    ys=[-78+156*i/78 for i in range(79)];q=[]
    for a,b in zip(ys,ys[1:]):
        f_=[(h*out(a),a,bot(a)),(h*out(b),b,bot(b)),(h*out(b),b,top(b)),(h*out(a),a,top(a))];q.append(f_ if normal(f_)[0]*h>0 else f_[::-1])
    p.g=[g for g in p.g[:-2]]+[(q,ML,1.6),p.g[-1]]
facets(fl,1,Rr);facets(fr,-1,L)
parts=[body(circle(60),[(-15,0),(-9,1.2),(-2.6,5),(0,7),(0,10)],ML,bottom=ML,bias=-22),
 body(circle(69),[(0,9),(0,27)],M,bias=-20),
 fl,fr,
 body(circle(71),[(-2,26.8),(0,28.4),(0,37.2),(-1.4,39.2),(-3,40.4)],ML,cap=ML,knurl=60,layer=1),
 flat(F,(19,n-1),40.5),
 body(circle(55),[(0,40.3),(-.4,42.6),(-2.4,43.6)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 turned_part(114,[(62,8),(69,8),(69,12),(79,12)],18,M,ML,ridges=24,rr=(69,79,12),ring=.74,bias=12)]
curve=smooth([(64,18.5),(70,17.8),(77,15.4),(83,12),(92,6),(102,-1.8),(112,-11),(124,-23.5),(140,-42)])
half=plin([(60,39.3),(77,39.3),(77.4,48),(83,48),(87,46.6),(92,46),(97,46.2),(101,47.4),(104,48),(142,48)])
b=Band(curve,half,12,RUB,RUBE,None,F,[1,4],close=False)
b.C=sorted(set(b.C+[(y,b.z(y)) for y in(77,77.4)]));N_=[]
for i,(y,z) in enumerate(b.C):
    p,q_=b.C[max(0,i-1)],b.C[min(len(b.C)-1,i+1)];dy,dz=q_[0]-p[0],q_[1]-p[1];l=hypot(dy,dz) or 1;N_.append((dz/l,-dy/l))
b.IN=lambda cut=0:[(y+k[0]*(b.t-cut),z+k[1]*(b.t-cut)) for (y,z),k in zip(b.C,N_)]
def ridge(V,v):  # raised waves on the strap, seen on its edge
    return ''
parts+=b.parts()
if __name__=='__main__':
    W='M39.5 50V77H48V83Q46 87 46 92V97Q48 100 48 104V142H-48V104Q-48 100 -46 97V92Q-46 87 -48 83V77H-39.5V50Z'
    a=''.join(f'<path d="{W}" transform="translate(100 140) scale(1 {v})" fill="#2f2f34" stroke="{INK}" stroke-width="2"/><path d="M-39.5 77H39.5" transform="translate(100 140) scale(1 {v})" stroke="{INK}" stroke-width="1.2"/>' for v in(1,-1))
    r=[(x,y) for x,y in [(Rr(i/2),i/2) for i in range(-156,157)]];l=[(-L(i/2),i/2) for i in range(156,-157,-1)]
    w=[(39.5,78),(39.5,66)];O=r+[(39.5,66),(-39.5,66)]+l+[(-39.5,-66),(39.5,-66)]
    a+=P(pd([(100-x,140+y) for x,y in O]),M,2)
    a+='<g transform="translate(100 140) rotate(156)"><rect x="70.5" y="-12" width="8.5" height="24" rx="1.5" fill="#c9cbce" stroke="#15171c" stroke-width="1.6"/>'+P('M72 -8.6h6M72 -5.1h6M72 -1.7h6M72 1.7h6M72 5.1h6M72 8.6h6','none',1,MD)+'</g>'
    a+=C(61,'none',1,MD)+C(59.5,ML,1.5)+C(57.6,'none',1.4,SW)+C(45.5,M,1.2)
    for b_ in(335,37,97,159,222,279):a+=f'<rect x="-4.2" y="-58.6" width="8.4" height="7.2" rx=".6" fill="{MD}" stroke="{INK}" stroke-width="1.2" transform="translate(100 140) rotate({b_})"/>'
    a+=arcbar(38,-68,-12,3,MD)+arcbar(38,-4,22,3.6,MD)+arcbar(38,34,60,2.6,MD)+arcbar(38,74,128,3,MD)+arcbar(38,-90,-120,2.6,MD)+arcbar(38,196,158,3.4,MD)
    a+=C(30,ML,1.2)+C(27.4,'#b7babd',1)
    back(77,'19',a);sheet(77,parts)
