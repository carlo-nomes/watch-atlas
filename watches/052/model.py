# IWC Ingenieur Automatic 3239, 40 mm. Ring 144.6 units = 40 mm, so 1 mm = 3.6 units. 10 mm = 36 units thick.
import sys,os,json;V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,V+"/051")
from more import *
F=Front('052/front.svg')
out=plin([(0,72.3),(22,70),(54,60),(75,49)]);top=plin([(0,20.5),(45,20.5),(75,14)]);bot=plin([(0,4.5),(45,4.5),(62,2.5),(75,0)])
def side(V):
    o=''
    for v in(-1,1):o+=lines([((-out(23),v*23,4.5),(-out(23),v*23,20.5),(-1,0,0))],V,1)
    for h in(-1,1):
        for v in(-1,1):o+=spot((h*out(69.5),v*69.5,6.5),2.5,h,V,None,SD)
    return o
def guard(v):
    p=slab([(60,v*52),(66,v*52),(79.5,v*24),(79.5,v*15),(66,v*15)],5.5,18.5,SL,ST,SL,at=(76,v*30,12));return p
parts=[body(circle(63),[(-5,0),(-1,1.2),(0,4.8)],SL,bottom=SL,bias=-24),bridge(75,out,top,bot,ST,SL,side),
 drape(F,(13,16),lambda x,y:top(y),(0,0,20),bias=25),guard(-1),guard(1),
 body(circle(72.3),[(-1.5,20.3),(0,21.5),(0,28),(-2.5,31.5),(-7,33.5)],SW,cap=ST,layer=1),
 flat(F,(18,90),33.6),
 body(circle(58.6),[(0,33.4),(-.6,35.6),(-2,36)],GL,s=1.1,layer=1,views=SIDES,bias=5),
 turned_part(90,[(68,12.5),(84.5,12.5),(86.5,10.5)],12.2,SL,SL,ridges=14,rr=(72,84.5,12.5),bias=-3,ring=.76)]
curve=smooth([(75,14),(83,10.2),(91,4.8),(101,-3),(111,-12),(126,-27)])
parts+=Bracelet(curve,plin([(74,48),(140,39)]),11,ST,SL,None,F,(0,9),joints=(81.5,106.5,111,131.5),square=True).parts()
if __name__=='__main__':
    a=C(63,ST,1.5)+C(60,SW,1)
    for i in range(8):a+=f'<path d="M-4.2 -60.5V-54Q0 -48.5 4.2 -54V-60.5Z" fill="{SD}" stroke="{INK}" stroke-width="1.1" transform="translate(100 140) rotate({45*i})"/>'
    a+=C(46,SL,1)+C(36,ST,.9)+arcbar(41,-80,55,3.4,SD)+arcbar(41,150,215,3.4,SD)
    e=''.join(P(f'M76 {140+v*80}V{140+v*62}H124V{140+v*80}','none',1.2) for v in(1,-1))
    e+=P('M37 116V127M37 164V153','none',.01)
    back(52,'0-12',e+a);sheet(52,parts)
