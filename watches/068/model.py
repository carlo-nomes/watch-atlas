# Ulysse Nardin Freak Vision 2505-250. Case 155 units = 45 mm, so 1 mm = 3.43 units. 11.7 mm = 40 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"061"))
from parts61 import *
from math import sqrt
S1,S2,S3,BL,BLD='#b3b7bc','#d3d6d9','#8b9097','#213a66','#192846'
F=Front('068/front.svg');n=len(F.kids);i0=next(i for i,k in enumerate(F.kids) if k.get('r')=='73')
out=lin([(0,77.3),(14,76.9),(30,74.6),(44,68.6),(52,64),(66,57),(88,46)])
def insert(V,h):
    o=''
    for _ in(1,):
        if V.v[0]*h<.05:continue
        g=lambda L,c,w:path(pd([V.pr(h*(out(y)+.2),y,z) for y,z in L]),c,w)
        ys=[-40+4*i for i in range(21)]
        o+=g([(y,17.5-(y/40)**2*4) for y in ys]+[(y,7+(y/40)**2*4) for y in ys[::-1]],BL,1.3)
        ys=[-18+3*i for i in range(13)];o+=g([(y,14.6) for y in ys]+[(y,9.4) for y in ys[::-1]],S2,1)
        for v in(-1,1):o+=spot((h*(out(14)+.4),v*14.5,12),1.6,h,V,30,S3,.7)
    return o
def flankv(h):
    top=lin([(0,23.5),(36,23.5),(56,20.5),(74,13.5),(88,5.5)]);bot=lin([(0,3),(40,3),(58,1.5),(74,-1),(88,-3)])
    return flank2(h,88,lambda y:38,out,top,bot,S1,S1,S3,s=1.6)
parts=[body(circle(69),[(-3,0),(0,1),(0,4)],S2,bottom=S2,knurl=150,bias=-22),body(circle(76),[(0,3),(0,22),(-1,23.5)],S1,cap=S1,bias=-8),
 flankv(1),flankv(-1),free(lambda V:insert(V,1),(100,0,13),('right','turned30','turned50'),0),free(lambda V:insert(V,-1),(-100,0,13),('left',),0),
 body(circle(73),[(-1,23),(0,24.5),(0,26.5),(-1.8,28)],S2,layer=1,cap=S2),body(circle(70),[(0,27.8),(-.6,30)],BL,layer=1,s=1.2,cap=BL),
 flat(F,(i0,n-1),30),
 body(circle(57),[(0,30),(-.6,35.5),(-3,38.6),(-9,40)],GL,s=1.2,layer=1,views=SIDES,bias=5)]
for a in(25,145,265):parts.append(block(a,58.5,75.5,22,27,33.5,S1,S3,1.2,views=SIDES,bias=60))
parts.append(solid([([(-21,70),(21,70),(21,83),(-21,83)],15),([(-21,70),(21,70),(21,83),(-21,83)],24.5)],S1,S2,1.4,layer=0,bias=4,views=('left','right','top','bottom')))
curve=smooth([(72,16.5),(80,14.6),(87,11),(96,4.6),(105,-3.4),(114,-13),(121,-22),(127,-31)])
parts+=Band(curve,37.8,9,'#22365c',BLD,'#4a5a78',F,[0,1]).parts()
if __name__=='__main__':
    a=''
    for v in(1,-1):
        y=lambda d:f(140+v*d);a+=P(f'M62 {y(66)}H138V{y(144)}H62Z','#3d4b66',1.8)+P(f'M62 {y(66)}H138V{y(95)}H62Z','#22365c',1.8)+P(f'M62 {y(97)}Q66 {y(93)} 71 {y(95.5)}M138 {y(97)}Q134 {y(93)} 129 {y(95.5)}','none',2.4,'#e8ebee')
    a+=C(77.3,S1,2)
    for h in(1,-1):
        X=lambda x:f(100+h*x);a+=P(f'M{X(38)} 84V52H{X(46)}Q{X(56.5)} 72 {X(64)} 88Q{X(77)} 114 {X(77.3)} 140Q{X(77)} 166 {X(64)} 192Q{X(56.5)} 208 {X(46)} 228H{X(38)}V196L{X(66)} 140Z',S1,2)
    a+=C(74.4,S1,0)+C(71,S1,1.2)
    for t in(170.5,175.5,184.5,189.5) :  # two pairs of small screws between the lugs, as on the dealer photos
        x,y=pol(74,t);a+=C(2.2,S2,.7,x=x,y=y)
    a+=C(69.5,'#33363d',1)
    for i in range(12):a+=P(f'M{f(pol(69.5,30*i+3)[0])} {f(pol(69.5,30*i+3)[1])}A69.5 69.5 0 0 1 {f(pol(69.5,30*i+27)[0])} {f(pol(69.5,30*i+27)[1])}','none',4,S2,'stroke-dasharray="1.2 1"')
    a+=C(66.4,S2,1.2)
    for i in range(6):
        x,y=pol(57.4,60*i+18);a+=screw(x,y,3.1,40+37*i,S3,.9)
    for s,e in((-27,5),(38,72),(100,130),(158,190),(222,250)):a+=arcbar(57.4,s,e,2.4,S3)
    (x1,y1),(x2,y2),(x3,y3)=pol(54.2,-28.5),pol(60.6,-28.5),pol(57.4,-34);a+=P(f'M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}L{f(x3)} {f(y3)}Z',S3,0)  # the ring is turned anticlockwise to wind
    a+=C(49,S3,1.3)+C(47,'#5b6069',1)+arcbar(41,20,160,5,'#3a3e46')+arcbar(41,200,340,5,'#8b9097')+arcbar(34,-60,60,3,'#8b9097')+arcbar(34,110,240,3,'#3a3e46')
    for t in(70,160,250):
        x,y=pol(38,t);a+=P(f'M100 140L{f(x)} {f(y)}','none',4,'#23262c')+C(3,S1,.8,x=x,y=y)
    a+=C(29.5,S2,1.3)
    for i in range(12):
        x,y=pol(26.4,30*i);a+=C(1.2,'#33363d',.3,x=x,y=y)
    a+=C(23,S1,1)+C(20,'#2350a8',1)
    for t in(20,140,260):
        x,y=pol(11,t);a+=f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="5" ry="6.6" transform="rotate({t} {f(x)} {f(y)})" fill="{S2}" stroke="{INK}" stroke-width=".9"/>'
        x,y=pol(12.5,t);a+=screw(x,y,1.9,t,S3,.6)
    for s,e in((50,110),(170,230),(290,350)):a+=arcbar(16.6,s,e,1.6,'#c5d2ec')
    a+=C(6.4,'#1b3a80',.9)+C(1.3,S2,.5)
    back(68,'',a)
    info(68,basis=dict(back='photo',side='estimate'),thickness_mm=11.7,width_mm=45,
     back='A titanium ring with a toothed outer edge and six screws. Turning this ring anticlockwise winds the watch; an engraved arrow shows the way. Behind the window sits the winding system, with a bright ring and a blue disc with three openings in the middle. Four small screws sit in two pairs between the lugs at one end, drawn at the 6 end. Lettering is shown as bars.',
     side='The slim ring sits high on the case, with three raised grips and a tall glass. Each side has a blue rubber insert with a small steel plate, and there is no crown. The long lugs run down in one curved line. The heights are worked out from angled photos.',
     sources=[dict(title='Oracle Time, Freak Vision hands-on',url='https://oracleoftime.com/hands-on-ulysse-nardin-freak-vision/'),dict(title='Time and Watches, Freak Vision',url='https://www.timeandwatches.com/2018/02/sihh-2018-ulysse-nardin-freak-vision.html'),dict(title='GPHG, Freak Vision',url='https://gphg.org/en/watches/freak-vision')],
     front_corrected='Lugs and strap start drawn again from an official front photo: shorter, curved lugs, the strap touches the case without a gap, and the tab at 6 is wider.')
    sheet(68,parts)
