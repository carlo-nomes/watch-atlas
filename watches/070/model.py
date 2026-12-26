# Vianney Halter Antiqua. Round body 134 units = 36 mm, so 1 mm = 3.72 units. About 12 mm = 44 units thick, measured on a side photo.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"061"))
from parts61 import *
from math import sqrt
G1,G2,G3='#d79f7c','#ecc3a5','#ab7552';RV='#f1f2f3';DARK,EDGE,LIN_='#5a3524','#432516','#8c5f45'
F=Front('070/front.svg');n=len(F.kids)
def first(p,k):
    """fixed drawing order on top of the plate in the turned views"""
    old=p.key;p.key=lambda V:(2,k) if V.v[2]>.01 else old(V);return p
ports=[(-50.2,-25.2,27.9,21,17.6,27.5,35,13),(-23.2,37.1,34.4,28,24.2,27.8,36.5,10),(32.2,34.2,16.6,11,8.4,26.8,32,16),(27.2,-31,45.5,39.3,34,28.5,42,19)]
def sides(cx,cy,r,z,m):  # rivets that stick up on the flange, seen from the side
    def fn(V):
        o=''
        for i in range(m):
            x,y=cx+r*sin(2*pi*i/m),cy-r*cos(2*pi*i/m)
            if (x-cx)*V.v[0]+(y-cy)*V.v[1]<-.3*r:continue
            p,q=V.pr(x,y,z),V.pr(x,y,z+1.6);o+=C(1.4,RV,.6,x=(p[0]+q[0])/2,y=(p[1]+q[1])/2).strip()
        return o
    return fn
def dots(V):
    o=''
    for x in(73.2,77):
        for i in range(10):
            a=2*pi*i/10
            if -V.v[1]*-cos(a)*0+cos(a)*V.v[1]+sin(a)*V.v[2]>.15 or V.v[0]>.9:
                q=V.pr(x,6.6*cos(a),13+6.6*sin(a));o+=C(1.1,RV,.4,x=q[0],y=q[1]).strip()
    return o
parts=[body(circle(64),[(-3,0),(-.6,1.6),(0,4),(0,7),(-1,8)],G2,bottom=G2,bias=-22),body(circle(63),[(0,7.6),(0,20)],G1,bias=-20),
 body(circle(67),[(-.8,19.6),(0,20.4),(0,23),(-.8,24)],G2,cap=G2,bias=-2),
 first(flat(F,(8,9),24),0)]
for k,(cx,cy,R_,r,q,zf,zr,i) in enumerate(ports):
    nr={13:7,10:9,16:5,19:12}[i];rr=(R_+r)/2
    parts+=[first(ring(cx,cy,[(R_-1,20.5 if hypot(cx,cy)+R_>67 else 23.6),(R_,22 if hypot(cx,cy)+R_>67 else 24),(R_,zf)],G1,G1,1.4),10*k+1),
     first(flat(F,[i],zf),10*k+2),
     first(ring(cx,cy,[(r,zf),(r,zr-1),(r-1,zr)],G2,G2,1.3,bias=1),10*k+3),
     first(flat(F,([0] if i==19 else [])+[i+1,i+2],zr),10*k+4),
     free(sides(cx,cy,rr,zf,nr),(cx,cy,zf),SIDES,30)]
for x,y in((-22.3,-54),(-57.2,11.3),(55,17.5),(18.5,55)):parts.append(free(lambda V,x=x,y=y:C(1.7,RV,.6,x=V.pr(x,y,24.8)[0],y=V.pr(x,y,24.8)[1]).strip(),(x,y,24),SIDES,-6))
for v in(-1,1):
    parts.append(solid([(circle(15.3,60,0,v*70),14.5),(circle(15.3,60,0,v*70),19.8)],G1,G2,1.5,at=(0,v*75,40),bias=4))
    for a in(90,270):
        parts.append(turned_part(a,[(36.2,8.5),(43,8.5)],9,G1,G2,at_xy=(0,v*77.5),bias=2))
        parts.append(turned_part(a,[(43,1.9),(44.6,1.5)],9,RV,RV,at_xy=(0,v*77.5),bias=5,s=.8,n=16))
parts+=[turned_part(90,[(58,6),(68.5,6),(68.5,8.5),(71.5,8.5)],13,G1,G1,bias=4),turned_part(90,[(71.5,6.4),(79,6.4)],13,G1,G2,bias=7,ring=.72),free(dots,(79,0,13),None,9)]
curve=smooth([(72.8,8.6),(73.6,12),(76,14.2),(79,14.4),(84,12.2),(92,6.4),(101,-1.6),(110,-10.8),(119,-21.6),(127,-32)])
parts+=Band(curve,35.6,9,DARK,EDGE,LIN_,F,[1,2]).parts()
if __name__=='__main__':
    a=''
    for v in(1,-1):
        y=lambda d:f(140+v*d)
        a+=P(f'M64.5 {y(92)}H135.5V{y(144)}H64.5Z',LIN_,1.8)+P(f'M64.5 {y(73)}H135.5V{y(92)}H64.5Z',DARK,1.8)+P(f'M69 {y(94)}V{y(143)}M131 {y(94)}V{y(143)}','none',1,'#d9c3b0','stroke-dasharray="3 2"')
        for h in(1,-1):a+=C(1.9,RV,.7,x=100+h*44,y=140+v*77.5)+f'<rect x="{f(100+h*40-3)}" y="{f(140+v*77.5-8.5)}" width="6" height="17" rx="1" fill="{G1}" stroke="{INK}" stroke-width="1.6"/>'
        a+=C(15.3,G1,1.8,y=140+v*70)
    a+=f'<g transform="translate(200 0) scale(-1 1)">'+f'<rect x="164" y="134" width="6" height="12" fill="{G3}" stroke="{INK}" stroke-width="1.2"/><rect x="168.5" y="131.5" width="3" height="17" rx="1" fill="{G1}" stroke="{INK}" stroke-width="1.4"/><rect x="171.5" y="133.6" width="7.4" height="12.8" rx="1" fill="{G1}" stroke="{INK}" stroke-width="1.6"/>'+''.join(C(1.1,RV,.4,x=x,y=y).strip() for x in(173.2,177) for y in(134.6,138.2,141.8,145.4))+'</g>'
    for cx,cy,R_,*_ in ports:a+=C(R_,G3,1.8,x=100-cx,y=140+cy)
    a+=C(67,G1,2)+C(63.6,G2,1.3)
    for i in range(8):
        x,y=pol(58,22.5+45*i);a+=C(1.6,G1,.6,x=x,y=y)
    for s,e in((-20,14),(70,86),(116,130)):a+=arcbar(58,s,e,2.2,G1)
    a+=C(52.5,'#5b5550',1.3)+C(51,'#c3c6ca',1)
    for i in range(18):
        x,y=pol(46,20*i);a+=C(1.8,'#dcb75c',.6,x=x,y=y)
    a+=C(40.5,'#8d8a86',1.1)+'<clipPath id="w70b"><circle cx="100" cy="140" r="39.8"/></clipPath><g clip-path="url(#w70b)">'+P(''.join(f'M{x-30} 185L{x+20} 95' for x in range(40,190,10)),'none',2.4,'#99968f')+'</g>'
    bx,by=pol(24,322);a+=C(14,'#55524f',1,x=bx,y=by)+C(11.4,'none',2,'#c79a45',x=bx,y=by)+P(f'M{f(bx-14)} {f(by+3)}L{f(bx+13)} {f(by-6)}','none',4.4)+P(f'M{f(bx-14)} {f(by+3)}L{f(bx+13)} {f(by-6)}','none',3,'#dcdddf')+C(3.6,'#dcdddf',.8,x=bx,y=by)+C(1.6,'#a8386b',.5,x=bx,y=by)
    for r,t in((22,15),(27,50),(20,75),(30,95),(26,215),(20,250),(30,195)):
        x,y=pol(r,t);a+=C(2,'#a8386b',.7,x=x,y=y)
    for r,t in((34,352),(34,62),(34,128),(34,205),(34,268)):
        x,y=pol(r,t);a+=screw(x,y,2.8,t,'#c3c6ca',.8)
    a+=arcbar(33,140,196,2.8,'#4a4744')+arcbar(24,146,184,2.2,'#4a4744')
    a+=C(10.6,'#c3c6ca',1.1)
    for i in range(5):
        x,y=pol(7.4,72*i);a+=C(1.6,'#dcb75c',.5,x=x,y=y)
    a+=C(3.2,'#77797e',.7)
    back(70,'',a)
    info(70,basis=dict(back='photo',side='photo'),thickness_mm=12.0,width_mm=40,
     back='A round gold rim around a wide window. Inside turns a steel ring with small gold rivets, joined by clear glass to a riveted hub, so it seems to float. Below it is a grey striped movement. Its golden balance wheel shows through an opening between the hub and the crown side. The four round windows stick out behind the rim.',
     side='A slim round body with a flat plate on top. The four riveted windows stand on it like portholes, each with its own height; the time window is the tallest. The riveted crown is at 3, and round plates at the strap ends hold the pins. Drawn about 12 mm thick, as measured on a photo; Phillips gives about 10 mm.',
     sources=[dict(title='Quill & Pad, Why I Bought It: Vianney Halter Antiqua',url='https://quillandpad.com/2016/07/30/bought-vianney-halter-antiqua/'),dict(title='A Collected Man, Antiqua in platinum',url='https://www.acollectedman.com/products/vianney-halter-antiqua-antiqua-perpetual-calendar')],
     front_corrected='Drawn again from photos: places and sizes of the four windows, round gold lobes without rivets, plates with rivets beside the strap, crown exactly at 3, letters that follow the circle, leap year as 1, 2, 3, IV.')
    json.dump({"facts":{"crown_buttons":"Riveted crown at 3, no buttons"},
     "description":"A round rose gold watch that looks like part of an old submarine. Four separate round windows of different sizes sit on a plain gold plate, each with a riveted ring. Three of them stick out past the edge of the case. The largest shows the time, the others the calendar.",
     "parts":[dict(name=x,text=y) for x,y in (("Case","Round rose gold body, 36 mm, or about 42 mm with the windows and the crown. Three windows break through the outline."),("Visible screws and rivets","Small pale rivets on every ring, the plate, the crown and the strap pieces. The real watch has 104; not all can be seen or are drawn."),("Lugs","No normal lugs. One plain round gold lobe sits at the top and one at the bottom. Beside the strap, small gold plates with a rivet hold the pin."),("Crown and buttons","Small gold crown with rows of rivets at 3, partly behind the large window. No buttons on the front."),("Ring","No ring around the whole watch. Each window has its own stepped gold ring with rivets."),("Glass","Four separate round glasses, one for each window."),("Dial","No shared dial. A plain gold plate links four small silver-coloured dials. A bar on the time dial stands in for the name."),("Hour markers","Black Arabic numerals 1 to 12 on the time dial at the upper right. They follow the circle, with a minute track outside them."),("Hour hand","Blue leaf shape on the time dial, not in the centre of the watch."),("Minute hand","Same blue shape, longer, on the time dial."),("Seconds hand","None."),("Weekday and month","Weekday at the upper left with single letters, hand on F. Month at the lower left with single letters, long hand on D. The letter style is simplified."),("Small dials","Three besides the time dial: weekday, month and date. The month dial also shows the leap year on an inner ring marked 1, 2, 3 and IV, with a short hand."),("Date","Shown as a number, 25, in the smallest round window at the lower right."),("Band","Dark brown crocodile strap."),("Join","The strap folds around a pin under the gold lobe, between the two small plates."))],
     "identify":["Four riveted windows of different sizes that break the round outline.","Hardly anything looks like it. Other watches with several dials keep them inside one round case."]},open(HERE+'/070/text_fix.json','w'),indent=1)
    sheet(70,parts)
