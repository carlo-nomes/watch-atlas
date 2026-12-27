# Tudor Black Bay 58 in gold. Case 146 units = 39 mm, so 1 mm = 3.74 units. 12.7 mm = 47.5 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"081"))
from h import *
F=Front('085/front.svg')
G,GL_,GD,GX='#d2ac5c','#e6c985','#b08a3f','#8f6d2d'
def out(y):y=abs(y);return 71.6 if y<16 else 71.6-(y-16)*22.1/71 if y<87 else 49.5-(y-87)*.85
top=lin([(0,26.5),(35,26.5),(56,24.6),(74,18.6),(90.5,9)]);bot=lin([(0,8),(30,8),(50,6.4),(70,2.6),(90.5,-2)])
parts=[body(circle(65),[(-13,0),(-9,.6),(-8,4.5),(-1,7),(0,9.5)],G,bottom=G,bias=-22),
 body(circle(71),[(0,8),(0,27.5)],GD,bias=-20),
 flank(1,90.5,37.5,out,top,bot,GL_,G,GD,None),flank(-1,90.5,37.5,out,top,bot,GL_,G,GD,None),
 body(circle(73),[(-1.4,27),(0,28.4),(0,35),(-1.6,37)],G,cap=G,knurl=120,layer=1),
 fl(F,(32,38),37),fl(F,(39,69),36.6,1),
 body(circle(59.6),[(0,37),(-.3,41),(-2,44.4),(-8,46.6),(-20,47.5)],GL,s=1.2,layer=1,views=SIDES,bias=5),glass_(59.4,[(0,37),(-.3,41),(-2,44.4),(-7,46.4)]),
 turned_part(90,[(70,6.5),(74,6.5),(74,11),(85.5,11),(86.5,10)],17.5,G,GL_,ridges=26,rr=(74,85.5,11),bias=-3,ring=.74)]
curve=smooth([(57,23.5),(66,21),(76,17),(86,12),(96,6),(106,-1.5),(116,-11),(128,-25)])
parts+=Bracelet(curve,36,11,G,GD,None,F,(1,18),joints=(94,117)).parts()
if __name__=='__main__':
    a='';j=lambda y,x0,x1,h,c:f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>\n'
    a+=plate(36.5,60,84,14,GD)+P('M81 200V224M119 200V224M81 56V80M119 56V80','none',.8,GX)
    a+=C(72.6,G,1.4)+teeth(70.8,72.6,120,s=.7)+C(70.8,G,1.4)+C(65.5,GL_,1.2)+C(56,GD,1.1)+teeth(51.6,56,90,s=1)+C(51.4,G,1.1)
    for i in range(4):a+=arcbar(45.6,90*i+8,90*i+82,3.4,GX)
    a+=C(40,GL_,1.2)+C(38.5,'#3d4148',1)
    a+=P('M100 101.500A38.500 38.500 0 0 1 138 146L118 141L108 122L100 118Z','#8f959b',.9)+C(9.5,'#d9b04a',1.1,x=119,y=117)+C(6.6,'#3d4148',.8,x=119,y=117)+P('M112.500 117H125.500M119 110.500V123.500','none',1.6,'#d9b04a')+jewel(119,117,1.6)
    a+=P('M61.600 138A38.500 38.500 0 1 0 138.400 142L112 142A12 12 0 0 0 88 138Z','#b4bac0',1.1)
    a+=P('M62 146Q80 158 72 166M120 168Q128 160 137 150','none',.8,LIN)+arcbar(32,140,220,3,SD)+arcbar(25,150,210,2,SD)
    a+=C(11.5,'#dfe2e5',1.1)+C(7.5,'#9da3a9',.9)+C(4.5,'#dfe2e5',.9)+P('M97 142L103 138','none',1.2)+screw(72,130,3,30,'#dfe2e5',.8)+jewel(80,120,1.7)+jewel(88,111,1.7)
    back(85,'0-20 22 24 26 28-30',a);sheet(85,parts)
