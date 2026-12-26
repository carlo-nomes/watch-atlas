# Movado Museum Watch, 1960s type. Case 146 units = 33 mm, so 1 mm = 4.42 units. About 7 mm = 31 units thick (estimate).
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"081"))
from h import *
F=Front('090/front.svg')
G,GL_,GD='#d9b765','#ecd289','#b18d40'
top=[(50,18),(60,18)]+smooth([(61,18),(70,16.4),(78,12),(85.5,6)]);low=smooth([(85.5,-1),(79,1.6),(70,5.6),(60,8)])+[(50,8)]
parts=[
 body(circle(70),[(-18,0),(-17,.3),(-7,4),(-1.500,8),(0,12)],G,bottom=G,bias=-22),
 body(circle(73),[(-3,11.6),(-.8,13),(0,16),(0,21),(-1.600,24.2),(-4,25.4)],G,bias=-20),
 body(circle(73),[(0,16),(0,21),(-1.600,24.2),(-4,25.4)],GL_,cap=GL_,layer=1),
 fl(F,(12,17),25.4),
 body(circle(68),[(0,25.4),(-.6,28),(-3.600,30),(-14,30.8),(-30,31)],GL,s=1.2,layer=1,views=SIDES,bias=5),glass_(68,[(0,25.4),(-.6,28),(-3.6,30)]),
 turned_part(90,[(70,5),(73,5),(73,7.2),(79,7.2),(80,6.5)],13.500,G,GL_,ridges=18,rr=(73,79,7.2),bias=-3)]
parts+=lugs(top+low,39,46.5,GL_,G,GD,crease=(0,len(top)-1,len(top)))
parts+=strap(73,4.6,37.5,8,'#2b2c30','#1d1e21','#b5763c',F,[0,1,2,3])
if __name__=='__main__':
    back(90,'0-1',lining(37.5,72,14,'#b5763c','#3a2a1c'));s=open(HERE+'/090/back.svg').read()
    a=C(73,G,1.8)+C(70,GL_,1.1)+C(52,G,1.2)+arcbar(61,-20,20,2.4,GD)
    back(90,'4-9',a);t=open(HERE+'/090/back.svg').read()
    open(HERE+'/090/back.svg','w').write(s.replace('</svg>','')+re.sub(r'^<svg[^>]*>','',t));sheet(90,parts)
