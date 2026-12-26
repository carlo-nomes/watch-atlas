# Patek Philippe 2523 World Time. Case 142 units = 35.5 mm, so 1 mm = 4 units. Thickness is an estimate: 10 mm = 40 units. Back, side and lugs follow SJX photos of a ref. 2523 (2021).
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from parts import *
F=Front('075/front.svg');n=len(F.kids);M,ML,MD='#e0b98f','#f3dcc0','#b88958';G_,GL_='#dcae62','#f0cf92';DARK,EDGE,LIN_='#41241c','#2f1912','#c08a5c'
R=71
parts=[body(circle(R),[(-34,0),(-22,1.6),(-12,4.4),(-6,8),(-3,11.5)],M,bottom=M,bias=-4),
 body(circle(R),[(-3,11.5),(-1,13),(0,15),(0,25)],M),
 body(circle(R),[(0,25),(0,27),(-2.6,31.6),(-10,34)],ML,cap=M,layer=1),
 flat(F,(26,n-1),34),
 body(circle(59.4),[(0,33.9),(-.6,36.4),(-4,38.8),(-14,40)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 turned_part(90,[(68,8),(71.5,8),(71.5,11),(81.5,11)],18,G_,GL_,ridges=22,rr=(71.5,80.5,11),ring=.72),
 turned_part(270,[(68,8),(71.5,8),(71.5,11),(81.5,11)],18,G_,GL_,ridges=22,rr=(71.5,80.5,11),ring=.72)]
# lug in two steps: a broad sloping wedge on the case edge, then a narrower part beside the strap
wing=[(40,33),(54,33.6),(69,24),(69,9),(56,10),(44,10)]
leg=[(60,20),(69,20.5),(78,15),(90,5),(88.6,-3.6),(80,-1.6),(70,1.6),(60,5)]
parts+=lugs(leg,39.5,plin([(60,51.6),(69,51.5),(90,50)]),ML,M,MD,crease=(0,3,4))
parts+=lugs(wing,39.5,plin([(38,66),(54,59.7),(67,54.5),(69,51.5)]),M,'#d3a878',MD,crease=(0,1,2,3))
parts+=Band(strap_curve(73.6,3.5),39,8.5,DARK,EDGE,LIN_,F,[0,1,2,3,4,5]).parts()
if __name__=='__main__':
    a=lining(39,73.6,142,DARK,LIN_,9,'#5a3422')+C(71,M,2)+C(68.4,'none',1.1,MD)+C(63,'none',4.2,ML)+C(56,'#e9cba6',.9)
    back(75,'6 7 9 10 12 13 15 16 18-23',a);sheet(75,parts)
