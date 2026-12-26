# Grand Seiko SBGA011. Case 144 units = 41 mm, so 1 mm = 3.5 units. 12.5 mm = 44 units thick.
import sys,os,json;V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,V+"/051")
from more import *
F=Front('054/front.svg');lg=lin([(22,68.4),(45,61),(73,53),(82,49),(86,44.5)])
out=lambda y:max((72**2-y*y)**.5 if abs(y)<22 else 0,lg(y) if abs(y)>=22 else 0)
top=lin([(0,24),(28,24),(48,22),(70,15),(86,5.5)]);bot=lin([(0,4.5),(30,4.5),(55,1.6),(74,-2.5),(86,-4.5)])
def facet(V):  # polished upper bevel of the flat case side
    o=''
    for h in(-1,1):
        if V.v[0]*h>.05:o+=path(pd([V.pr(h*out(y),y,top(y)-5.5+4*abs(y)/86) for y in [-85+170*i/40 for i in range(41)]],False),s=.9,c=LIN)
    return o
parts=[body(circle(61),[(-6,0),(-1,.8),(0,4.6)],SL,bottom=SL,bias=-24),body(circle(71.5),[(0,4.4),(0,24)],SL,bias=-22),
 flank(1,86,38.5,out,top,bot,ST,SL,SD,(79.5,.6,1.9),[11,13],F),flank(-1,86,38.5,out,top,bot,ST,SL,SD,(79.5,.6,1.9),[15,17],F),free(facet,(63,0,13),SIDES[:2]+('turned30','turned50')),
 body(circle(72),[(-1,24),(0,25),(0,32.5),(-2.6,36.2),(-9,38.4),(-12.4,38.6)],SW,cap=ST,layer=1),
 flat(F,(19,68),38.7),
 body(circle(59.6),[(0,38.5),(-.5,40.8),(-6,42.8),(-22,44)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 turned_part(90,[(68,12.5),(85,12.5),(87,10.8)],13.5,SL,SL,ridges=24,rr=(72,85,12.5),bias=-3,ring=.78)]
curve=smooth([(50,20),(63,17.5),(74,13.6),(84,8),(94,1.5),(104,-6),(114,-15),(127,-28)])
parts+=Bracelet(curve,plin([(60,37.5),(140,34)]),10,ST,SL,None,F,(0,7),joints=(86,118)).parts()
if __name__=='__main__':
    a=plate(38,60,84,14)+C(61,ST,1.5)+C(57.5,SL,.9)
    for i in range(6):a+=f'<rect x="-3.6" y="-60" width="7.2" height="7" fill="{SD}" stroke="{INK}" stroke-width="1" transform="translate(100 140) rotate({30+60*i})"/>'
    a+=arcbar(54.2,-22,22,2,SD)+arcbar(54.2,68,82,2,SD)+arcbar(54.2,160,200,2,SD)
    a+=C(49.5,'#b7bcc0',1.1)+teeth(46.5,49,72,s=.6)+C(46,'#e9ebec',1.2)
    a+='<clipPath id="g54"><circle cx="100" cy="140" r="45"/></clipPath><g clip-path="url(#g54)">'
    a+=P(''.join(f'M{40+9*i} 200L{75+9*i} 80' for i in range(11)),'none',.8,'#c5cacd')
    a+=C(16,'#c9b27a',1,x=132,y=113)+C(10,'#aab0b4',.9,x=132,y=113)+C(2,'#a8386b',.6,x=132,y=113)+C(10,'#6d6a63',1,x=62,y=146)+C(4.6,'#d9a531',.8,x=66,y=146)+C(2,'#a8386b',.6,x=66,y=146)
    a+=arcbar(36,-52,-8,2.4,'#c79a45')+arcbar(29,-48,-10,2.2,'#c79a45')
    a+=P('M55.5 150Q100 118 144.5 150A45.5 45.5 0 0 1 55.5 150Z M72 158Q80 150 88 152L84 162Q76 164 72 158Z M128 158Q120 150 112 152L116 162Q124 164 128 158Z','#dfe3e5',1.3,INK,'fill-rule="evenodd"')+'</g>'
    a+=C(7.5,SL,1.1)+C(1.4,'#4a4e53',0,y=136)+C(1.4,'#4a4e53',0,x=96.6,y=142)+C(1.4,'#4a4e53',0,x=103.4,y=142)+P('M91 166H109','none',4,'#6b76a0','stroke-linecap="round"')+P('M84 174H116','none',2.6,'#6b76a0','stroke-linecap="round"')
    back(54,'0-8 9 10 12 14 16 18',a);sheet(54,parts)
