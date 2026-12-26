# Nomos Tangente 38. Case 146 units = 37.5 mm, so 1 mm = 3.89 units. 6.8 mm = 26.5 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"081"))
from h import *
F=Front('088/front.svg')
M,ML,MD='#d9dcdf','#eceef0','#aab0b6'
top=[(56,16.5),(60,17),(79,16.6),(93,5)];low=[(93,-3.6),(89.5,-3.6),(76.5,6.4),(60,6.4),(56,6.4)]
parts=[
 body(circle(71.5),[(-3,0),(-1.2,.8),(0,2.6),(0,4)],ML,bottom=ML,bias=-22),
 body(circle(73),[(0,4),(0,19.4)],M,bias=-20),
 body(circle(72.4),[(0,19.4),(0,23.4),(-1.4,24.8)],ML,cap=ML,layer=1),
 fl(F,(17,38),24.8),
 body(circle(68.6),[(0,24.8),(-.8,26),(-3,26.5)],GL,s=1.1,layer=1,views=SIDES,bias=5),
 turned_part(90,[(71,6),(73.5,6),(73.5,11),(80.5,11),(81.5,10.2)],11.3,M,ML,ridges=22,rr=(73.5,80.5,11),bias=-3)]
parts+=lugs(top+low,40,46.5,ML,M,MD,crease=(0,2,3,4,5,8))
for s in(-1,1):parts.append(pinhole(83.500,6.6,46.5,s,2.4))
parts+=strap(73.600,7,39.5,9,'#2c2e32','#1c1d20','#3b3431',F,[1,2,3,4,5])
if __name__=='__main__':
    back(88,'0-2',lining(39.5,79,22,'#3b3431','#15171c'));s=open(HERE+'/088/back.svg').read()
    a=C(73,M,1.8)+C(71.5,ML,1)+arcbar(59,-70,70,3.2,SD)+arcbar(59,168,192,3,SD)+C(48.5,M,1.1)+C(46.8,'#d5d8da',1.3)
    a+='<clipPath id="mv88"><circle cx="100" cy="140" r="46"/></clipPath><g clip-path="url(#mv88)">'+P(''.join(f'M{50} {y}L{150} {y-40}' for y in range(112,226,9)),'none',1.6,'#bfc3c7')
    a+=P('M122 88V120Q112 138 114 152Q118 172 134 176L150 170V88Z','#8d9298',1)+'</g>'
    a+=gear(88,117,14.5,30,'#a9afb5',9)+screw(88,117,3.6,30,SL,.8)+gear(77,142,10.5,24,'#a9afb5',7)+screw(77,142,3,0,SL,.8)
    a+=C(16,'none',4.6,x=126,y=146)+C(16,'none',2.8,'#d9b04a',x=126,y=146)+P('M110.500 146H141.500M118 132.500L134 159.500','none',1.8,'#b98a2c')+P('M121 100Q114 116 122 130L122 143H130V130Q124 116 127 101Z','#c9ccd0',1)+C(6.500,'#dfe2e5',.9,x=126,y=146)+jewel(126,146,2)
    for x,y in((114,104),(127,115),(64,124),(66,153),(126,170)):a+=screw(x,y,2.800,35,'#2f6f9f',.8)
    for x,y in((98,139),(92,153),(98,166),(110,166)):a+=C(2.7,'#8a2a78',.8,x=x,y=y)
    a+=screw(91,183,3.4,20,SL,.8)+bar(102,160,16,1.8,'#c79a3c')
    back(88,'6 8 10 12 14-15',a);t=open(HERE+'/088/back.svg').read()
    open(HERE+'/088/back.svg','w').write(s.replace('</svg>','')+re.sub(r'^<svg[^>]*>','',t));sheet(88,parts)
