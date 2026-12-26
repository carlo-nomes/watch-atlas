# IWC Ingenieur SL ref. 1832. Case 40 mm = 144 units, so 1 mm = 3.6 units. 12.5 mm thick = 45 units.
# The front comes from draw.py. Side and back after straight dealer photos: thick flat-sided case, tall screwed ring, screwed back with six notches.
import sys,os,json;V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,V+"/051")
from more import *
F=Front('052/front.svg');N=len(F.kids)-1
out=plin([(0,72),(8,72),(18,71.2),(30,68.8),(42,65.6),(66.5,54),(67.8,52)])
top=plin([(0,31.5),(56,31.5),(67.8,27)]);bot=plin([(0,10),(44,10),(67.8,8.5)])
parts=[body(circle(66.5),[(-23.5,0),(-22.5,1.6),(-9,5.6),(-2,9),(0,10.5)],SW,bottom=ST,bias=-24),     # screwed back: polished slope, raised flat middle
 bridge(67.8,out,top,bot,ST,SL),                                                                    # one thick case piece from end to end
 body(circle(67.4),[(0,31.3),(0,38.2),(-3.2,42.2),(-14,42.5)],SW,cap=SL,layer=1),                   # tall round ring with a polished slope
 flat(F,(10,N),42.6),
 body(circle(52.8),[(0,42.4),(-.6,44.4),(-2,45)],GL,s=1.1,layer=1,views=SIDES,bias=5),              # flat glass, slightly raised
 turned_part(90,[(70,4.6),(73.8,4.6),(74,9.4),(74.8,10.3),(83.5,10.3),(84.5,9)],20.8,SL,SL,ridges=16,rr=(74.8,83.5,10.3),bias=-3,ring=.76)]
curve=smooth([(67.8,27),(76,22.6),(86,15),(97,6.5),(109,-4.5),(126,-22)])
parts+=Bracelet(curve,lambda d:50.5-(abs(d)-68)*.05,9,ST,SL,None,F,(0,5),joints=(102.3,133.3),square=True).parts()
if __name__=='__main__':
    # back: wide polished screwed ring with six oblong notches, and a raised round middle brushed in circles. No lettering on the photo.
    a=C(66.5,SW,1.5)
    for i in range(6):a+=f'<rect x="-3" y="-60.5" width="6" height="8.5" rx=".8" fill="{SD}" stroke="{INK}" stroke-width="1" transform="translate(100 140) rotate({-4+60*i})"/>'
    a+=C(43.2,ST,1.3)+C(33,'none',.5,LIN)+C(22.5,'none',.5,LIN)+C(12,'none',.5,LIN)+C(2,'none',.5,LIN)
    back(52,'0-9',a);sheet(52,parts)
