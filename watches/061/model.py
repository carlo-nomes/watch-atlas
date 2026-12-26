# Rolex Milgauss 6541. Case 150 units = 38 mm, so 1 mm = 3.95 units. About 13 mm = 51 units thick with the domed glass (estimate).
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"061"))
from parts61 import *
from math import sqrt
F=Front('061/front.svg')
out=lin([(0,73.5),(12,72.6),(24,69.6),(36,65.5),(60,57),(76,52.5),(93,49.6),(95,48.5)])
top=lin([(0,27),(38,27),(58,25),(76,20.5),(95,13)]);bot=lin([(0,8),(32,8),(54,6),(76,2.4),(95,-1)])
T=[(75*(1 if i%4<2 else .985)*sin(2*pi*(i+.5)/240),-75*(1 if i%4<2 else .985)*cos(2*pi*(i+.5)/240)) for i in range(240)]  # coarse square teeth
def teeth_(V):
    o=''
    for i in range(0,240,2):
        x,y=T[i];d=(x/75,y/75,0)
        o+=lines([((x,y,28.5),(x,y,35),d)],V,.7)
    return o
parts=[body(circle(68),[(-15,0),(-9,1),(-8,5),(-1,7.5),(0,10)],SL,bottom=SL,bias=-22),
 body(circle(73.5),[(0,8),(0,28)],SL,bias=-20),
 flank(1,95,40,out,top,bot,ST,SL,SD,(86,8,2),[12,14],F),flank(-1,95,40,out,top,bot,ST,SL,SD,(86,8,2),[13,15],F),
 body(circle(72),[(0,27),(0,28.5)],SD,layer=1),
 solid([(T,28.5),(T,35),([(x*.975,y*.975) for x,y in T],38)],SL,SL,1.4,layer=1,extra=teeth_),
 flat(F,(17,55),38),
 body(circle(60.5),[(0,38),(-.5,43.5),(-3,47),(-12,49.8),(-26,51)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 turned_part(90,[(70,4),(76,4),(76,11.5),(86,11.5),(87.5,10.4)],17.5,SL,SL,ridges=22,rr=(76,86,11.5),bias=-3,ring=.74)]
curve=smooth([(57,25),(68,23),(80,19.5),(92,14.5),(101,9),(110,2),(118,-6),(127,-17)])
parts+=Bracelet(curve,lin([(60,40),(90,39.5),(97,37.5),(144,37.5)]),11,ST,SL,None,F,[0,1,2,3,4,5,6,7,8],joints=(94,109,125)).parts()
if __name__=='__main__':
    back(61,'0-5 9-15',plate(40,61,95,15)+P('M85 212V233M115 212V233M85 47V68M115 47V68','none',.8,LIN)+oyster_back(57,53,110,74.6,69))
    info(61,basis=dict(back='photo',side='photo'),thickness_mm=13.0,width_mm=38,
     back='Solid steel back that screws down, with a finely milled edge all around. The middle is plain steel without lettering: a flat centre with a sloped zone around it. No screws and no window. Auction photos show the back taken off, with its outside up.',
     side='Probably about 13 mm thick with the domed glass; the thickness is an estimate. The black ring has a milled steel edge, drawn a little coarser than it is. The long lugs slope down and have a small pin hole near the tip. The crown at 3 has no guards.',
     sources=[dict(title='Amsterdam Vintage Watches, Rolex Milgauss 6541',url='https://amsterdamvintagewatches.com/shop/rolex-milgauss-6541/'),dict(title='Phillips, Rolex ref. 6541 Milgauss',url='https://phillips.com/detail/rolex/CH080123/25')],front_corrected='')
    sheet(61,parts)
