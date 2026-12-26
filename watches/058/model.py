# Girard-Perregaux Laureato, 1975. Case 143 units, about 34 mm, so 1 mm = 4.2 units. Thickness is an estimate: about 9 mm = 38 units.
import sys,os,json;V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,V+"/051")
from more import *
I=json.load(open(V+'/058/idx.json'));F=Front('058/front.svg');G,GD,GH='#dcb24c','#b98d2b','#f0d58a'
S=sorted((a,b) for a,b in smooth([(77.5,47.6),(52,57.5),(30,65.5),(12,70.8),(0,71.6),(-12,70.8)],6) if a>=0)
out=plin(S);top=lin([(0,21),(40,21),(62,18),(77.5,12)]);bot=lin([(0,3.6),(45,3.6),(64,1),(77.5,-3.5)])
def bev(V):
    o=''
    for h in(-1,1):
        if V.v[0]*h>.05:o+=path(pd([V.pr(h*out(y),y,bot(y)+4) for y in [-77+154*i/40 for i in range(41)]],False),s=.9,c=LIN)
    return o
O=F.outline(I['ring'][0],160)
parts=[body(circle(60),[(-3,0),(0,1.4),(0,3.8)],SL,bottom=SL,bias=-24),bridge(77.5,out,top,bot,ST,SL,bev),drape(F,I['caseart'],lambda x,y:top(y),(0,0,20),bias=20),
 body(circle(67.6),[(0,20.8),(0,26.2)],GD,cap=GD,s=1.2,layer=1),
 body(O,[(0,26),(0,30.5),(-3,33.4),(-5,33.8)],G,cap=G,s=1.3,layer=1),
 flat(F,I['ring']+I['dial'],33.9),
 body(circle(57.5),[(0,33.6),(-.8,36),(-8,37.6),(-20,38)],GL,s=1.1,layer=1,views=SIDES,bias=5),
 turned_part(90,[(68,9),(79.5,9),(81.5,7.4)],12.4,GD,G,ridges=12,rr=(71,79.5,9),bias=-3,ring=.72)]
curve=smooth([(77.5,12),(86,8),(96,1.6),(106,-6.4),(116,-16),(128,-29)])
parts+=Bracelet(curve,plin([(76,47.6),(140,38.6)]),10,ST,SL,None,F,I['band'],joints=(109.8,),square=True).parts()
if __name__=='__main__':
    a=''
    for h in(-1,1):
        for v in(-1,1):a+=screw(100+h*42,140+v*63,4,35*h*v+20,SL,1.1)
    # back as on a 1970s steel and gold watch (seller photos): flat six-sided panel, lettering at its top and bottom, no round part
    a+=P('M64 88H136L153 140L137 188H63L47 140Z',SL,1.1)
    for y,t in((101,'QUARTZ'),(108,'CHRONOMETER')):a+=f'<text x="100" y="{y}" font-size="5.4" font-weight="normal" letter-spacing=".7" fill="#7d838a" stroke="none">{t}</text>\n'
    a+=P('M88 113.5H112M82 171H118M67 177.5H133M86 184H114','none',1.6,SD,'stroke-linecap="round"')
    back(58,' '.join(map(str,I['band']+I['crown']+I['case'])),a);sheet(58,parts)
