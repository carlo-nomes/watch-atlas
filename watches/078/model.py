# Seiko 6139-6002. Case 142 units = 41 mm, so 1 mm = 3.46 units. Heights measured on a side photo: 50 units, about 14.4 mm.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from parts import *
F=Front('078/front.svg');n=len(F.kids);M,ML,MD='#b9bbbe','#dcdee0','#7f8287'
PO=[q for q in F.shapes([18])[0][0]]
o_=edge_x(PO);out=lambda y:o_(max(-81.6,min(80.6,y)))
top=plin([(0,35),(50,34.4),(64,29),(82,17)]);bot=lin([(0,8),(45,8),(82,6)])
def ends(V):
    if V.v[2]>.01:return on(F,[3,9],lambda x,y:top(y),V)+on(F,[20],lambda x,y:top(y),V)
    if abs(V.v[1])>.5:
        v=-1 if V.v[1]<0 else 1;Q=[(-32,20.4),(32,20.4),(32,34),(-32,34)]
        return path(pd([V.pr(x,v*70,z) for x,z in((-32,8),(32,8),(32,33),(-32,33))]),M,1.4)
    return ''
br=bridge(81.6,out,top,bot,M,ML,ends,n=60)
P7=lambda a:turned_part(a,[(66,4.4),(76.5,4.4),(76.5,6.8),(85,6.8)],18.5,ML,ML,bias=14)
parts=[body(circle(63),[(-22,0),(-14,.8),(-5,3.6),(-1,6),(0,8.5)],ML,bottom=ML,bias=-22),br,
 body(circle(65.8),[(-1.4,33.6),(0,35),(0,38.4),(-1.4,40.4)],ML,cap=ML,layer=1),
 body(circle(64.4),[(0,40.3),(-.6,42.6),(-1.6,43)],'#1b2444',s=1.2,layer=1,views=SIDES,bias=3),
 flat(F,(22,n-1),40.6),
 body(circle(56),[(0,42.8),(-.6,46),(-4,48.6),(-20,50)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 P7(57),P7(123),turned_part(90,[(66,9),(74.2,9)],20,MD,M,ridges=26,rr=(70,74.2,9),bias=14)]
curve=smooth([(80,17.6),(84,16.2),(92,12.4),(100,7.6),(108,1.4),(116,-6),(126,-17),(140,-35)])
parts+=Bracelet(curve,30.4,9.5,M,ML,None,F,[0,1,2,4,5,6,7,8,10,11],joints=(88.5,119.6),close=False).parts()
if __name__=='__main__':
    q=placed(515,498,(0,-1),.538);a=''
    for v in(1,-1):
        g=''
        g+=f'<rect x="-26" y="78" width="52" height="60" fill="{MD}" stroke="{INK}" stroke-width="1.4"/>'
        for y,h in((88.5,31),(120.7,26)):g+=f'<rect x="-30.4" y="{y}" width="60.8" height="{h}" rx="1" fill="{ML}" stroke="{INK}" stroke-width="1.8"/>'+P(f'M-30 {y+h*.5}H30','none',.8,MD)
        for y in(79,111.5):g+=f'<rect x="-17.4" y="{y}" width="34.8" height="18.4" rx="1" fill="{M}" stroke="{INK}" stroke-width="1.4"/>'+P(f'M-17 {y+9.2}H17','none',1)
        a+=f'<g transform="translate(100 140) scale(1 {v})">{g}</g>'
    a+=P(pd([(100-x,140+y) for x,y in PO]),M,2)
    for v in(1,-1):a+=f'<rect x="67" y="{140+(58 if v>0 else -84)}" width="66" height="26" fill="{MD}" stroke="{INK}" stroke-width="1.2"/><g transform="translate(100 140) scale(1 {v})">'+P('M-37 81.4V74H-33V68.5Q0 78 33 68.5V74H37V81.4H28V84.5H-28V81.4Z',ML,1.4)+P('M-31 76.5H-25M25 76.5H31','none',2.4)+'</g>'
    a+=C(66.5,'none',1,MD)+C(63,ML,1.6)+C(60.6,'none',1.6,SW)+C(37.5,M,1.1)+C(24,'none',1,MD)
    for x,y in((489,399),(587,426),(612,525),(539,596),(442,569),(417,470)):
        b=math.degrees(math.atan2(x-515,498-y));a+=f'<rect x="-4.6" y="-58" width="9.2" height="7" fill="{MD}" stroke="{INK}" stroke-width="1.2" transform="translate(100 140) rotate({b:.0f})"/>'
    a+=arcbar(30.8,-150,-20,3.4,MD)+arcbar(30.8,-8,64,3.4,MD)+arcbar(30.8,150,100,3,MD)+P('M91 151L109 128','none',5,MD,'stroke-linecap="round"')
    back(78,'12-17',a);sheet(78,parts)
