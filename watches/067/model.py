# Franck Muller Crazy Hours 8880 CH. Case 140 units = 39.6 mm, so 1 mm = 3.54 units. 11.8 mm = 42 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"061"))
from parts61 import *
from math import sqrt
S1,S2='#d3d6d9','#b7babf'
F=Front('067/front.svg');O=F.outline(5,240);I=F.outline(8,240)
def wid(Q):
    q=sorted((abs(y),abs(x)) for x,y in Q if abs(x)>20);return lambda y:max([x for d,x in q if abs(d-abs(y))<2.2] or [q[-1][1]])
out=wid(O);inn=wid(I)
top=lambda y:36.5-19*(min(abs(y),101)/99)**2;bot=lambda y:3-8*(min(abs(y),101)/99)**2
def side(V):
    o=''
    for h in(-1,1):
        o+=lines([((h*out(a),a,bot(a)+6),(h*out(b),b,bot(b)+6),(h,0,0)) for a,b in zip([-94+4*i for i in range(47)],[-90+4*i for i in range(47)])],V,.8,LIN)
    return o
def glass(V):
    ys=[-78+4*i for i in range(40)];q=[(y,top(y)+5*min(1,((79-abs(y))/9))**.5) for y in ys]
    if abs(V.v[0])>.9:return path(pd([V.pr(0,y,z) for y,z in q]+[V.pr(0,y,top(y)-1) for y in ys[::-1]]),GL,1.2)
    return path(pd([V.pr(x,0,z) for x,z in((-58,35),(-56,39.5),(-45,41.4),(45,41.4),(56,39.5),(58,35))]),GL,1.2)
g=free(glass,(0,0,10),SIDES,-40)
parts=[bridge(99,out,top,bot,S1,S2,side),g,laid(F,list(range(6,37)),lambda x,y:top(y)+.2,(0,0,40)),
 turned_part(90,[(66,4),(71.5,4),(71.5,11.5),(84,11.5),(85,10.5)],16,S2,S1,ridges=28,rr=(71.5,84,11.5),bias=8,ring=.7)]
curve=smooth([(99.6,13),(104,11.6),(110,7.6),(117,-.5),(123,-7.5),(130,-17)])
parts+=Bracelet(curve,34,11,S2,S1,None,F,[0,1],joints=(108.8,121.4)).parts()
if __name__=='__main__':
    a=P('M59 47Q100 42 141 47Q166 88 166 140Q166 192 141 233Q100 238 59 233Q34 192 34 140Q34 88 59 47Z','#c3c6ca',1.3)
    a+=P('M61 60Q100 56 139 60','none',1,LIN)+P('M61 220Q100 224 139 220','none',1,LIN)
    for x in(63,137):
        for y,t in((53,30),(227,-40)):a+=screw(x,y,3.4,t,SD,1)
    a+=P('M70 84Q100 66 130 84','none',4.4,SD,'stroke-linecap="round"')+bars_([(84,116,92)],SD,3.2)+bars_([(80,120,108),(92,108,117)],SD,2)+bars_([(78,122,196),(86,114,205)],SD,3)
    back(67,'0-5',a)
    info(67,basis=dict(back='photo',side='photo'),thickness_mm=11.8,width_mm=39.6,
     back='Plain solid steel plate in the same barrel shape, held by four small slotted screws, one in each corner. Engraved lines of lettering are shown as bars. The curved top line follows the end of the case.',
     side='The whole case is curved like a bow, so it follows the wrist. The side is tall in the middle and gets thinner towards both ends. The glass is curved the same way. The ridged crown sits at 3.',
     sources=[dict(title='European Watch Company, Crazy Hours Color Dreams 8880 CH (black version on a strap)',url='https://www.europeanwatch.com/watch/franck-muller-8880-ch-nr-col-drm-nracb-crazy-hours-color-dreams-54313')],front_corrected='Later pass: bracelet links shifted by half a link per row, as on a straight dealer photo.')
    sheet(67,parts)
