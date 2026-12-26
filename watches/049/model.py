# Audemars Piguet Royal Oak Offshore 26170ST. Case width 139 units = 42 mm, so 1 mm = 3.31 units. Thickness 14.3 mm = 47 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'041'))
from more import *
F=Front('049/front.svg');M,ML,MD,RUB='#b9bbb9','#dfe1df','#8b8f91','#202226'
O=F.outline(31,260);E=F.outline(42,200)
ramp=lerp([(60,0),(66,.12),(74,.42),(82,.8),(87,1)])
zf=lambda x,y,z:z-ramp(abs(y))*(10+(z-4)/21*6)
zc=lambda x,y:zf(x,y,25)
parts=[
 body(inset(E,-3.5),[(-1.5,0),(0,1.2),(0,4.2)],M,bottom=M),
 solid([(inset(O,-2.6),4),(O,7),(O,25)],M,cap=M,bottom=MD,zf=zf),
 on(F,(32,37),zc,lambda V:V.v[2]>.02,1,(0,0,16),.3),
 body(E,[(-.6,25),(-.4,29.4)],RUB,layer=1),                           # black rubber seal
 body(E,[(-.8,29.4),(0,30.4),(0,41),(-1.8,45)],ML,cap=M,layer=1),
 art(F,(43,60),45),
 art(F,(61,124),38,circle(50),45,'#c9cac6',order=9),
 body(circle(50),[(0,45),(-.8,46.4),(-4,47)],'#cfe3ee',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 solid([([(50,-62),(68,-36),(80,-15.5),(80,-11.5),(76,-11.5),(76,11.5),(80,11.5),(80,15.5),(68,36),(50,62)],7),([(50,-62),(68,-36),(80,-15.5),(80,-11.5),(76,-11.5),(76,11.5),(80,11.5),(80,15.5),(68,36),(50,62)],23)],M,cap=MD,at=(58,0,15)),
]
hexa=[(11.6*cos(D(a)),15.5+11.6*sin(D(a))) for a in range(0,360,60)]
parts+=[prism(hexa,76,89.5,RUB,'#33363b',s=1.4),rod(90,88,92.5,6.2,15.5,M,ML)]
for v in(-1,1):parts+=[rod(90+v*24.5,-3,8,4,15.5,MD,MD,at_xy=(63,v*39)),rod(90+v*24.5,5,17.6,6,15.5,RUB,'#33363b',at_xy=(63,v*39))]
xe=lerp([(70,44.4),(84,38.2)])
for h in(-1,1):
    for v in(-1,1):parts.append(disc3((h*xe(80),v*80,2.5),2.6,'x' if h>0 else '-x','#e4e5e3',1,(h*39,v*80,5),0,slot=40))
curve=smooth([(83,9),(88,8),(95,4.6),(105,-3),(114,-11.6),(124,-22.4),(138,-38)])
B=Band(curve,lerp([(86,35.2),(134,32.6)]),10.5,'#6f7375',M,None,F,list(range(1,23)),close=False)
parts=B.parts()+joints(B,[88,102,117])+parts
if __name__=='__main__':sheet(49,parts)
