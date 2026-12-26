# Rolex Explorer II 1655. Case 150 units = 39 mm, so 1 mm = 3.85 units. 13.5 mm = 52 units thick with the glass.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"061"))
from parts61 import *
from math import sqrt
F=Front('062/front.svg')
out=lin([(0,73.5),(12,72.6),(24,69.6),(36,65.5),(60,57),(76,52.5),(93,49.6),(95,48.5)])
top=lin([(0,28),(38,28),(58,26),(76,21.5),(95,14)]);bot=lin([(0,8),(32,8),(54,6),(76,2.4),(95,-1)])
gd=lambda v:[(x,v*y) for x,y in((64,42),(66.5,37),(72,28),(78,23),(85.5,19),(88,15.5),(88,11.8),(64,11.8))]
parts=[body(circle(70),[(-15,0),(-9,1),(-8,5),(-1,7),(0,10)],SL,bottom=SL,bias=-22),
 body(circle(73.5),[(0,8),(0,29)],SL,bias=-20),
 flank(1,95,40,out,top,bot,ST,SL,SD,(86,8,2),[9,10],F),flank(-1,95,40,out,top,bot,ST,SL,SD,(86,8,2),[11,12],F),
 body(circle(75),[(-2,28.5),(-.6,29.5),(0,31),(0,34),(-1.5,36)],SL,cap=SL,layer=1,lines=(31,)),
 flat(F,(16,50),36),
 body(circle(56.5),[(0,36),(-.5,43),(-3,46.6),(-12,49),(-24,49.6)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 solid([([(24,-10.5),(46,-10.5),(46,10.5),(24,10.5)],48),([(26,-9),(44,-9),(44,9),(26,9)],52)],GL,GL,1.1,layer=1,views=SIDES,bias=9),
 turned_part(90,[(66,6),(77,6),(77,10.5),(90,10.5),(91.5,9.4)],17,SL,SL,ridges=20,rr=(77,90,10.5),bias=6,ring=.74)]
for v in(-1,1):parts.append(solid([(gd(v),8.5),(gd(v),27)],SL,ST,1.5,bias=-1.5))
curve=smooth([(57,26),(68,24),(80,20.5),(92,15.5),(101,10),(110,3),(118,-5),(127,-16)])
parts+=Bracelet(curve,lin([(60,40),(90,39.5),(97,37.5),(144,37.5)]),11,ST,SL,None,F,[0,1,2,3,4,5,6,7,8],joints=(94,109,125)).parts()
if __name__=='__main__':
    back(62,'0-5 9-15',plate(40,61,95,15)+P('M82 212V233M118 212V233M82 47V68M118 47V68','none',.8,LIN)+oyster_back(54.5,51,120,74.6,71))
    info(62,basis=dict(back='photo',side='photo'),thickness_mm=13.5,width_mm=39,
     back='Solid steel back that screws down, with a finely milled edge all around. The middle is smooth steel without lettering. A wide, flat brushed rim surrounds it.',
     side='Fairly thick, about a third of the width with the raised plastic glass and the lens over the date. The steel ring is flat and smooth. The long lugs slope down and have a pin hole near the tip. The crown at 3 sits between two pointed guards.',
     sources=[dict(title='European Watch Company, Explorer II 1655',url='https://www.europeanwatch.com/watch/rolex-1655-explorer-ii-1655-50246')],front_corrected='')
    sheet(62,parts)
