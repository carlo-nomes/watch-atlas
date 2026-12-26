# Rado DiaStar. Case 144 units = 36 mm, so 1 mm = 4 units. About 11.5 mm = 46 units thick (estimate from photos).
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"081"))
from h import *
F=Front('086/front.svg')
D1,D2,D3='#6b7178','#565c63','#7d848b';M,ML,MD='#c5cacf','#dfe2e5','#a4aab0'
A=[i*3 for i in range(120)];O=rays(pts(F,6));c=lambda r:[(r*sin(D(a)),-r*cos(D(a))) for a in A]
sc=lambda k,d=0:[(x*k,y*k) for x,y in O];mix=lambda t:[(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t) for p,q in zip(O,c(63.5))]
parts=[body(circle(58),[(-22,0),(-20,.6),(-17,.8),(-6,4.6),(0,8.4),(0,10)],ML,bottom=ML,bias=-60),
 solid([(sc(.9),9),(sc(.965),13),(sc(.985),18.5)],M,M,1.7,bias=-50),
 solid([(sc(.992),18.5),(sc(1),19.4),(sc(1),24.6),(mix(.04),25.6),(c(63),37)],D1,D3,1.8,layer=1,at=(0,0,26)),
 fl(F,(8,8),37.4),fl(F,(9,len(F.kids)-1),39.4,1),
 body(circle(61),[(0,37),(-.4,39.4),(-6.5,45.6),(-8,46)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 turned_part(90,[(66,6),(71,6),(71,8.8),(83,8.8),(84,8)],15.5,M,ML,ridges=22,rr=(71,83,8.8),bias=-3)]
def low(V):
    # shaded lower half of the front, as in the front drawing
    P1=F.shapes([7])[0][0];h=lambda x,y:25+12*max(0,min(1,(1-hypot(x/72,y/87))/(1-.8)))
    return path(pd([V.pr(x,y,h(x,y)) for x,y in P1]),D2,0)
p=free(low,(0,0,30),TURN);p.layer=1;p.bias=2;parts.append(p)
curve=smooth([(74,17.5),(80,17),(88,14),(98,8.5),(108,1.5),(118,-8),(129,-20.5)])
parts+=Bracelet(curve,33,10,'#d0d4d7','#555b62',None,F,[1,2],joints=(77.500,93.500,109.500)).parts()
for q in parts[-2:]:q.bias=-70
if __name__=='__main__':
    Q=lambda k:'M'+'L'.join(f'{100+x*k:.1f} {140+y*k:.1f}' for x,y in O)+'Z'
    a=P(Q(.985),M,1.3)+P(Q(.9),ML,.9)
    a+=''.join(P(f'M65 {140+v*92}V{140+v*70}Q65 {140+v*67} 68 {140+v*67}H132Q135 {140+v*67} 135 {140+v*70}V{140+v*92}Z','#7f868d',1.3) for v in(1,-1))
    back(86,'0-3',a.split('\n')[0] and '');s=open(HERE+'/086/back.svg').read()
    back(86,'4-6',a);t=open(HERE+'/086/back.svg').read()
    b=''
    F2=Front('086/front.svg');lk=F2.shapes([1])
    for p_,cl,fl,st,w in lk:
        ys=[abs(y) for _,y in p_]
        if min(ys)>66 and max(ys)<96 or (min(ys)<=93 and max(ys)>70):
            q=Polygon(p_).intersection(unary_union([box(-33,68.500,33,124),box(-33,-124,33,-68.500)]))
            if q.area>2:b+=P(pd([(100-x,140+y) for x,y in list(q.exterior.coords)[:-1]]),'#d0d4d7',.9)
    b+=C(58,'#3f454c',1.6)+P('M52 118A53 53 0 0 1 82 90L88 104A38 38 0 0 0 65 126Z','#8d949b',0)+P('M148 162A53 53 0 0 1 118 190L112 176A38 38 0 0 0 135 154Z','#8d949b',0)+C(42,ML,1.2)+C(33,'#b9bec3',1)
    b+=bar(100,122.500,32,5,LIN)+bar(100,131.500,28,3.6,LIN)+bar(100,138.500,18,2.6,LIN)+bar(100,146,26,2.6,LIN)+bar(100,152.500,42,2.8,LIN)+bar(100,159,38,2.8,LIN)
    open(HERE+'/086/back.svg','w').write(s.replace('</svg>','')+re.sub(r'^<svg[^>]*>','',t).replace('</svg>',b+'</svg>'));sheet(86,parts)
