# Ingersoll, later small round model. Case 142 units = 25.25 mm, so 1 mm = 5.62 units. Thickness 8.5 mm with the glass = 48 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD='#c3c8cc','#e2e6e8','#8f969c';S,SE,LI='#a9552a','#7c3a1a','#cda37c'
F=Front('100/front.svg')
out=table([(34,62),(38,58),(56,52.5),(86,49),(89,47)])
ds=[36+53*i/12 for i in range(13)]
t_=lin([(36,20),(56,19),(72,14),(89,7.6)]);l_=lin([(36,9),(56,8),(72,3),(88,-3.4),(89,-3.4)])
prof=[(d,t_(d)) for d in ds]+[(d,l_(d)) for d in ds[::-1]]
parts=[body(circle(69),[(-17,0),(-16,.8),(-3,5),(0,7)],M,bottom=M,bias=-24),
 body(circle(69),[(0,7),(0,20)],M,bias=-20),
 body(circle(71),[(-1.5,20),(0,21.6),(0,24),(-2,26.4),(-3,27),(-3.4,30),(-6,33),(-11.5,34)],ML,cap=ML,layer=1,lines=(26.6,)),
 flat(F,(23,45),33),
 body(circle(59.5),[(0,34),(-.8,40),(-5,44.4),(-16,47.4),(-32,48)],GL,s=1.2,layer=1,views=SIDES,bias=5),dome(59,[(0,34),(-.8,39.6),(-4,43)]),
 turned_part(90,[(67,6),(72.6,6),(72.8,12.4),(74,13.5),(81.4,13.5),(82.5,12.4)],14,M,ML,ridges=26,rr=(74,81.4,13.5),ring=.8,bias=5),
 holes(83,2.4,49.6,1.9)]
parts+=lugs(prof,39.5,out,ML,M,MD,crease=(0,12,13,25))
curve=smooth([(76,2.5),(76.6,5.6),(79,7.8),(82.5,8),(90,5),(100,-1.6),(110,-9.6),(119,-18),(126,-25.6),(142,-45)])
parts+=Band(curve,37.5,8,S,SE,LI,F,(0,9)).parts()
if __name__=='__main__':
    a=strap_back(76,lambda y:37.5,LI,S,9,'#7d5a3c')
    b=C_(71,ML,1.6)+C_(69,M,1.7)+C_(52,'#d3d7da',1.5)+C_(50,'none',.7,c=MD)
    b+=''.join(f'<path d="M{x} {-f_}V{f_}" stroke="#bcc2c6" stroke-width=".8"/>' for x,f_ in((-40,28),(-30,38),(-20,44),(-10,47.5),(0,48.5),(10,47.5),(20,44),(30,38),(40,28)))
    b+=bar(0,0,22,5,MD)+arcbar(39,-38,38,3.8,MD)+arcbar(39,218,142,3.8,MD)
    write_back(100,list(range(10,21)),b,F,before=a);sheet(100,parts)
