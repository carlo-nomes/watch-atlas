# Santos de Cartier, large. 146 units = 39.8 mm, so 1 mm = 3.67 units. Thickness 9.08 mm = 33 units.
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,os.path.dirname(H_)]
from kit import *
from extra import *
M,ML,MD='#d3d6d8','#eceeef','#a9aeb3'
F=Front('011/front.svg');w=edge(F,[38])
low=curve_((0,3),(45,3),(62,1),(76,-3.5),(86,-8.5));top=curve_((0,24),(50,24),(62,21.5),(74,16),(86,9))
plate=F.outline(40,120)
parts=[
 slab([(x,y) for x,y in F.outline(57,60)],0,3.5,M,bottom=M,shrink=.93,at=(0,0,1)),                    # caseback
 hull(w,86,[(-1.5,86,low),(0,86,lambda y:low(y)+1.5),(0,86,lambda y:top(y)-3.5),(-3,85,top)],[M,M,ML],MD), # case, brushed side and polished edge
 drape(F,[39],lambda x,y:top(y)+.2,(0,0,12),bias=6),
 body(plate,[(-1.5,15),(0,17),(0,28),(-1.5,30)],ML,cap=ML,layer=1),                      # screwed plate
 body(F.outline(57,80),[(-1.5,30),(-1.5,31.5),(-4,33)],'#dfe9ef',s=1.2,layer=1,views=EDGE,bias=5),      # glass
 art(F,(41,58),30),art(F,(59,93),28.5,1),
]
for v in(-1,1): # two crown guards with the crown between them
    parts.append(slab([(68,v*31),(73,v*26),(81.5,v*15.5),(81.5,v*13.2),(68,v*13.2)],4,20,M,cap=MD,bottom=M,at=(75,v*20,10)))
parts+=[rod(90,72,78,9,13,MD,M),rod(90,78,89.5,12.6,13,M,ML,ridges=8),rod(90,89.5,92.5,7.5,13,'#2b56b5','#2b56b5',s=1.1)]
B=Band([(86,7.5),(100,2.5),(105.3,0),(124,-13.5),(140,-31)],lambda y:40-(y-86.5)*.058,9.5,M,M,None,F,(0,33),close=False)
parts+=B.parts()+joints(B,[105.3,124.6],2)
if __name__=='__main__':sheet(11,parts)
