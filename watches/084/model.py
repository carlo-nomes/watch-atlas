# Universal Genève Tri-Compax, 1980s, automatic. Estimate: 146 units = 38 mm, so 1 mm = 3.84 units; 13.5 mm = 52 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"081"))
from h import *
F=Front('084/front.svg')
G,GL_,GD='#e3c777','#f0dc9c','#c2a24f';M,ML,MD='#cbd0d4','#e2e5e8','#a4aab0'
top=[(44,30),(56,30)]+smooth([(57,30),(66,28),(74,21),(80,12.5),(85,5)]);low=smooth([(85,-2.5),(78,.6),(70,6.4),(62,9.6),(54,10.4)])+[(44,10.4)]
parts=[
 body(circle(68),[(-8,0),(-3,1),(0,5),(0,9)],ML,bottom=ML,bias=-22),
 body(circle(71.5),[(-1,8.4),(0,9.6),(0,32)],M,bias=-20),
 body(circle(73),[(-1,32),(0,33),(0,38.4),(-1.8,41)],G,cap=G,layer=1),
 fl(F,(13,25),41),fl(F,(26,69),40.2,1),
 body(circle(58.5),[(0,41),(-.4,46),(-2.6,49.4),(-10,51.4),(-22,52)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 turned_part(90,[(70,6.5),(73.5,6.5),(73.5,8.5),(84,8.5),(85,7.6)],20,G,GL_,ridges=20,rr=(73.5,84,8.5),bias=-3)]
for a in(60,120):parts+=[block(a,69,85,20,12.6,27.4,G,GL_,bias=-3),block(a,70.5,83.5,7,27.4,27.5,'#2a211c','#2a211c',s=.6,bias=6,views=TURN)]
parts+=lugs(top+low,35.5,lin([(44,50.5),(80,49.6),(85,48)]),ML,M,MD,crease=(0,len(top)-1,len(top)))
parts+=strap(76.5,3.2,34.5,9,'#5a2a22','#45201a','#b98a5e',F,[0,1,2,3])
if __name__=='__main__':
    back(84,'0-1',lining(34.5,77,12,'#b98a5e','#e2c9a0'));s=open(HERE+'/084/back.svg').read()
    a=C(73,G,1.8)+C(71.3,M,1.1)+C(68,ML,1.3)+C(58,SW,.9,LIN)+arcbar(50,-50,50,2.8,SD)+arcbar(50,130,230,2.8,SD)+bar(100,133,34,3)+bar(100,142,24,2.4)+bar(100,149.500,16,2.4)+P('M94 206.300H106V208.600H94Z',SD,.8)
    back(84,'4-11',a);t=open(HERE+'/084/back.svg').read()
    open(HERE+'/084/back.svg','w').write(s.replace('</svg>','')+re.sub(r'^<svg[^>]*>','',t));sheet(84,parts)
