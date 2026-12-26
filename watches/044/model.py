# Casio Databank CD-401. Case width 144 units = 34.5 mm, so 1 mm = 4.17 units. Thickness about 9 mm = 37 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'041'))
from more import *
F=Front('044/front.svg');M,ML,MD='#c3c6c8','#e6e8e9','#8d9296'
O=F.outline(20,160);I=F.outline(21,160)
parts=[
 body(O,[(-15,0),(-13,1.2),(-13,3.5)],M,bottom=M),                    # steel back, pressed on
 body(O,[(-7.5,3.5),(-7.5,6)],ML),
 body(O,[(-3,6),(0,9),(0,26)],col(F,20)),                             # case side
 loft(O,26,I,34.5,'#a7abae',ML,layer=1),                             # sloped edge and shiny front
 art(F,(21,104),34.5),
]
for y,w in((-31,38),(25,42)):                                          # the side buttons sit in pairs, each pair in a low raised frame
    for a in(90,270):parts.append(block(a,70,73.4,w,10.5,21.5,col(F,20),'#a7abae',at_xy=(0,y)))
for y in(-43,-19,11,39):
    for a in(90,270):parts.append(rod(a,70,77.5,4.2,16,M,ML,at_xy=(0,y),cap_ring=.65))
curve=smooth([(76,19),(82,18.6),(90,15.6),(100,9),(112,-1.6),(124,-14),(136,-27)])
B=Band(curve,lerp([(80,43.1),(93.5,42),(134,38.8)]),7,'#a19f9c','#a19f9c',None,F,(0,3))
parts=B.parts()+joints(B,[93.5,107,120.5])+parts
if __name__=='__main__':sheet(44,parts)
