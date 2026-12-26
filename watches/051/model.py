# Doxa SUB 300 Professional, 1967. Case 148 units = 42.5 mm, so 1 mm = 3.5 units. About 13 mm = 46 units thick with the domed glass (measured on a dealer photo).
import sys,os,json;V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,V+"/051")
from more import *
from math import sqrt
I=json.load(open(V+'/051/idx.json'));F=Front('051/front.svg')
out=lin([(0,73.8),(14,72.2),(37,64.4),(62,53),(76.5,44.5)])
top=lin([(0,26),(40,26),(60,24.5),(76.5,20)]);bot=lin([(0,4),(40,4),(60,3.4),(76.5,1.5)])
ez=lin([(48,25),(62,21),(77,17.5)])
def end(v):
    p=prism([(v*50,24),(v*62,20.5),(v*77,17),(v*77,7),(v*50,6)],-34,34,'#b9bdc2',SL,SL,1.4);return p
def bevel(V):
    o=''
    for h in(-1,1):
        if V.v[0]*h>.05:
            ys=[-74+148*i/40 for i in range(41)];o+=path(pd([V.pr(h*(out(y)+.1),y,top(y)-6+3*abs(y)/74) for y in ys],False),s=.9,c=LIN)
    return o
T=pts(F,I['ring'][0])
parts=[body(circle(57),[(-4,0),(0,1.5),(0,4)],SL,bottom=SL,bias=-24),body(circle(66),[(0,4),(0,26)],SL,bias=-22),
 flank(1,76.5,34,out,top,bot,ST,SL,SD,None,[I['case'][2]],F),flank(-1,76.5,34,out,top,bot,ST,SL,SD),free(bevel,(60,0,15),SIDES[:2]+('turned30','turned50')),
 end(1),end(-1),drape(F,I['endlink'],lambda x,y:ez(y),(0,0,17),bias=6),
 body(circle(62.5),[(0,25.5),(0,30)],SD,layer=1),
 plate3(T,29.9,36.4,SL,ST,1.5,(0,0,33),1,edges=[i for i in range(len(T)) if i%4<2]),
 flat(F,I['ring'][1:]+I['dial'],36.5),
 body(circle(47),[(0,36.4),(-.3,41),(-2.5,44),(-12,45.6),(-24,46)],GL,s=1.2,layer=1,views=SIDES,bias=5),dome(47,[(0,36.4),(-.3,41),(-2.5,44),(-10,45.4)]),
 turned_part(90,[(66,11.6),(76,11.6),(80,9),(81.6,5)],17.5,SL,SW,ridges=26,rr=(68,76,11.6),bias=-3)]
curve=smooth([(77,17),(85,14.2),(95,8.8),(105,1.8),(115,-7),(127,-20)])
parts+=Bracelet(curve,plin([(77,34),(144,30.5)]),10,ST,SL,None,F,I['band'],joints=(103.2,130.7)).parts()
if __name__=='__main__':
    a=C(57.5,ST,1.5)+C(52,SL,1.1)
    for i in range(6):a+=f'<rect x="-4" y="-49.5" width="8" height="11.5" fill="{SD}" stroke="{INK}" stroke-width="1.1" transform="translate(100 140) rotate({15+60*i})"/><path d="M-4 -41H4" stroke="{INK}" stroke-width=".7" transform="translate(100 140) rotate({15+60*i})"/>'
    a+=C(28,SD,1)+C(25.5,SL,1)+C(17,'none',1.6,SD)+P('M90 146H110','none',3,SD,'stroke-linecap="round"')
    e=''
    for v in(1,-1):e+=P(f'M66 {140+v*77}V{140+v*50}H134V{140+v*77}H128V{140+v*72}H124V{140+v*66}H76V{140+v*72}H72V{140+v*77}Z','#a9aeb3',1.2)
    back(51,' '.join(map(str,I['band']+I['crown']+I['case'][:1]+I['endlink'])),e+a);sheet(51,parts)
