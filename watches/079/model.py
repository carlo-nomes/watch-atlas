# Citizen Eco-Drive AW1620-81L, pilot style, 42 mm. Case 142 units, so 1 mm = 3.4 units. Thickness 11 mm = 37 units (Worn & Wound).
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from parts import *
F=Front('079/front.svg');n=len(F.kids);M,ML,MD='#b4b5b4','#dfe0de','#83858a'
R=71;W_=plin([(40,55),(44,54),(68,47),(82,44.5)])
parts=[body(circle(64),[(-14,0),(-6,1),(-1,4),(0,6.4)],ML,bottom=ML,bias=-22),
 body(circle(R),[(-1.4,6),(0,7.6),(0,20.5)],M,bias=-20),
 body(circle(R),[(0,20.5),(-3.2,21.4),(-3.2,31.4),(-4.4,32.8),(-10.6,34)],ML,cap=M,layer=1),
 flat(F,(21,n-1),34),
 body(circle(59.5),[(0,33.9),(-1.6,35.4),(-9,36.5),(-24,37)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 turned_part(90,[(68,8),(71.5,8),(71.5,10),(79.5,10)],15.5,M,ML,ridges=22,rr=(71.5,79.5,10),ring=.74)]
top=[(40,22)]+smooth([(56,22),(64,20),(72,15.4),(82,8)]);low=smooth([(81.6,1),(74,2),(64,4.6),(54,6)])+[(40,6)]
parts+=lugs(top+low,35,W_,ML,M,MD,crease=(0,len(top)-1,len(top)))
curve=smooth([(60,21.4),(68,18.8),(76,14.6),(84,9.6),(94,2.6),(104,-5.4),(114,-14.6),(126,-27.4),(140,-44)])
parts+=Bracelet(curve,plin([(55,35),(100,33.5),(142,32)]),10,M,M,None,F,[0,1,2,3,4,5,6,7],joints=(84,102,121),close=False).parts()
if __name__=='__main__':
    a=plate(35,56,84,14,ML)+P('M82 206V224M118 206V224M82 56V74M118 56V74','none',.8,LIN)
    for h in(-1,1):
        for v in(-1,1):a+=P(f'M{100+h*35} {140+v*74}H{100+h*29}','none',2.4)
    a+=C(R,M,2)+C(66.6,ML,1.3)+C(63.6,'none',1,MD)
    for b_ in(20,80,140,200,260,320):a+=f'<rect x="-3.4" y="-64.6" width="6.8" height="4.6" rx=".5" fill="{MD}" stroke="{INK}" stroke-width="1" transform="translate(100 140) rotate({b_})"/>'
    a+=arcbar(49,-58,-10,2.6,MD)+arcbar(49,6,54,2.6,MD)+arcbar(49,100,150,2.4,MD)+arcbar(49,-104,-146,2.4,MD)+arcbar(49,196,166,2.4,MD)
    a+=C(31,'none',.9,MD)+arcbar(24.5,-52,52,3.2,MD)+arcbar(24.5,222,138,3.2,MD)+C(17,M,1)+C(14.6,'none',.7,MD)
    back(79,'0-8 10 12 14 16-18',a);sheet(79,parts)
