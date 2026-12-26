# Universal Genève Polerouter Date. Case 148 units = 35.5 mm, so 1 mm = 4.17 units. 11 mm = 46 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"081"))
from h import *
F=Front('083/front.svg')
M,ML,MD='#c4c9ce','#dfe2e5','#a3a9af'
top=lin([(0,31),(40,30.6),(58,28.4),(72,22.5),(84,14)]);bot=lin([(0,8),(38,8),(56,5.6),(70,1),(84,-4)])
O=[p for p in pts(F,6)];O=[p for i,p in enumerate(O) if hypot(p[0]-O[i-1][0],p[1]-O[i-1][1])>.3]
parts=[body(circle(65.5),[(0,9),(0,30.5)],M,bias=-20,views=SIDES),body(circle(62),[(-9,0),(-7,.6),(-1,4),(0,6),(0,9)],ML,bottom=ML,bias=-60)]
parts+=slab(O,top,bot,ML,M,MD,39.3)
parts+=[body(circle(65.5),[(0,30),(0,33),(-1.6,35)],MD,cap=MD,layer=1),fl(F,(9,11),35),fl(F,(12,87),33.8,1),
 body(circle(62.5),[(0,35),(-.4,38),(-3,41.4),(-12,44.8),(-26,46)],GL,s=1.2,layer=1,views=SIDES,bias=5),glass_(62.3,[(0,35),(-.4,38),(-3,41.4),(-11,44.5)]),
]+crown2(90,[(70,7),(74,7),(74,8.6),(82,8.6),(83,7.8)],19,M,ML,ridges=22,rr=(74,82,8.6))
for s in(-1,1):parts.append(pinhole(75,8.5,50.5,s,1.9))
parts+=strap(69.5,8,38,9,'#23252a','#1a1c20','#b5763c',F,[0,1,2,3])
if __name__=='__main__':
    back(83,'0-1',lining(38,64,14,'#b5763c','#e6cf9f'));s=open(HERE+'/083/back.svg').read()
    a=C(66,ML,1.1)+C(62.5,M,1.5)+P(poly(12,61.4,.5),ML,1.1)+C(53.5,SW,1.1)+C(16,'none',1,LIN)+C(13,'none',.8,LIN)+bar(100,140,14,2.4,SD)+arcbar(34,-48,48,2.6,SD)+arcbar(34,132,228,2.6,SD)
    back(83,'4-6',a);t=open(HERE+'/083/back.svg').read()
    open(HERE+'/083/back.svg','w').write(s.replace('</svg>','')+re.sub(r'^<svg[^>]*>','',t));sheet(83,parts)
