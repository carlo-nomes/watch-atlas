# Tudor Black Bay 58 in gold. All numbers of the front and the sides are in spec.yaml; only the back is drawn here.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'));sys.path.append(os.path.join(H,'..','081'))
from watch import *
import h
from h import C,P,teeth,arcbar,plate,jewel,screw,LIN,SD
G,GL_,GD,GX='#d2ac5c','#e6c985','#b08a3f','#8f6d2d'
parts=make(__file__)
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
    finish(__file__,parts,f'<g transform="translate(-100 -140)">{a}</g>')
