# Zenith El Primero A386, first series (about 1969 to 1971), steel, on the steel ladder bracelet. Writes front.svg.
# Measured on a straight dealer photo: case 38 mm = 138 units. Element numbers used by model.py are printed at the end.
import os
from math import sin,cos,radians as D,atan2,acos,degrees,hypot
INK='#15171c';M,ML,MD='#b9bdc0','#dcdfe1','#8f9498'
DIAL,RING,WH='#eceae3','#34373b','#f3f2ed';GREY,BLUE,ANT='#b4b1ab','#4d6781','#47444a';RED='#d2222b';LU='#ddd3a6';PALE='#e3ebee'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a,c=(100,140):(c[0]+r*sin(D(a)),c[1]-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
def quad(r0,r1,a,w,c=(100,140)):
    dx,dy=cos(D(a))*w/2,sin(D(a))*w/2;a0,a1=P(r0,a,c),P(r1,a,c)
    return [(a0[0]-dx,a0[1]-dy),(a0[0]+dx,a0[1]+dy),(a1[0]+dx,a1[1]+dy),(a1[0]-dx,a1[1]-dy)]
def tick(r0,r1,a,c=(100,140)):(x0,y0),(x1,y1)=P(r0,a,c),P(r1,a,c);return f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
def txt(s,r,a,size,fill,rot,c=(100,140),w='normal',ls=0):
    x,y=P(r,a,c);return f'<text x="{f(x)}" y="{f(y+size*.36)}" font-size="{size}" fill="{fill}"'+(f' font-weight="{w}"' if w!='normal' else '')+(f' letter-spacing="{ls}"' if ls else '')+(f' transform="rotate({f(rot)} {f(x)} {f(y)})"' if rot else '')+f'>{s}</text>'
o=[];IDX={}
R=69;HW=34.7;TIP=82
# ---- ladder bracelet: two rows of long links, joined by short bars with open gaps between them
for v in(-1,1):
    Y=lambda d:140+v*d
    IDX['band_top' if v<0 else 'band_bottom']=len(o)
    for d0 in(80,111.5,148):                                     # short centre bars
        o.append(f'<rect x="86.6" y="{f(min(Y(d0),Y(d0+10.5)))}" width="26.8" height="10.5" fill="{ML}" stroke="{INK}" stroke-width="1.3"/>')
    for d0,hw in((83.6,32.8),(120.6,32.2)):                       # long outer links
        for h in(-1,1):
            x0=100+h*13.4;x1=100+h*hw
            o.append(f'<rect x="{f(min(x0,x1))}" y="{f(min(Y(d0),Y(d0+35)))}" width="{f(abs(x1-x0))}" height="35" rx="1.2" fill="{M}" stroke="{INK}" stroke-width="1.6"/>')
    # end link: fills the space between the lugs, cut to the curve of the case, in three parts
    arc=[(100+x,Y((70.2**2-x*x)**.5)) for x in [HW-2*HW*i/16 for i in range(17)]]
    o.append(pg([(100-HW,Y(TIP)),(100+HW,Y(TIP))]+arc,M,f' stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"'))
    o.append(f'<path d="M86.8 {f(Y(TIP))}V{f(Y(68.5))}M113.2 {f(Y(TIP))}V{f(Y(68.5))}" fill="none" stroke="{INK}" stroke-width="1.1"/>')
IDX['crown']=len(o)
# ---- crown: large, ridged, on a short stem
o.append(f'<rect x="168" y="135.5" width="4.5" height="9" fill="{MD}" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<rect x="171.8" y="128.6" width="10.6" height="22.8" rx="2.6" fill="{ML}" stroke="{INK}" stroke-width="1.8"/>')
o.append('<path d="'+''.join(f'M172.8 {f(y)}H181.4' for y in [131.4+2.46*i for i in range(8)])+'" fill="none" stroke="#5e6266" stroke-width=".9"/>')
# ---- two pump pushers at 2 and 4, pointing away from the centre: thin neck, wide cap with a rounded end
IDX['pushers']=len(o)
for a in(67,113):
    o.append(pg(quad(67,74.5,a,7),MD,f' stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"'))
    q=quad(74,84.6,a,13.4);e=P(85.9,a);l=P(84.6,a)
    cap=[q[0],q[1],q[2]]+[(e[0]+cos(D(a))*k,e[1]+sin(D(a))*k) for k in(3.4,-3.4)]+[q[3]]
    o.append(pg(cap,ML,f' stroke="{INK}" stroke-width="1.7" stroke-linejoin="round"'))
# ---- case: round at 3 and 9, with straight flanks that run to four pointed lugs
IDX['case']=len(o)
tipx,tipin=37.6,35.3
t0=degrees(atan2(tipx,TIP));tt=degrees(acos(R/hypot(tipx,TIP)));ta=t0+tt            # where the flank leaves the circle
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
tp=(R*sin(D(ta)),-R*cos(D(ta)))                                                        # tangent point, upper right
lug=lambda sx,sy:Polygon([(sx*tipin,sy*40),(sx*tipin,sy*(TIP-.5)),(sx*(tipin+.5),sy*TIP),(sx*(tipx-.3),sy*TIP),(sx*(tipx+.45),sy*(TIP-1)),(sx*tp[0],-sy*tp[1]),(sx*20,0)])
U=unary_union([Point(0,0).buffer(R,64)]+[lug(sx,sy) for sx in(-1,1) for sy in(-1,1)])
out=[(x,y) for x,y in list(U.simplify(.05).exterior.coords)[:-1]]
o.append(pg([(100+x,140+y) for x,y in out],M,f' stroke="{INK}" stroke-width="2" stroke-linejoin="round"'))
# ---- narrow polished ring, then the glass
IDX['ring']=len(o)
o.append(f'<circle cx="100" cy="140" r="{R}" fill="{ML}" stroke="{INK}" stroke-width="2"/>')
o.append(f'<circle cx="100" cy="140" r="67.4" fill="none" stroke="{MD}" stroke-width=".7"/>')
IDX['dial']=len(o)
o.append(f'<circle cx="100" cy="140" r="63.6" fill="{WH}" stroke="{INK}" stroke-width="1.3"/>')
# white outer ring with the speed scale (tachymeter)
TA={n:21600/n for n in(60,65,70,75,80,90,100,110,120,130,140,150,160,180,200,220,250,300,400,500)}
o.append('<path d="'+''.join(tick(54.8,56.6,a) for a in TA.values())+f'" fill="none" stroke="{INK}" stroke-width=".7"/>')
o.append('<path d="'+''.join(tick(54.8,55.7,21600/n) for n in(62.5,67.5,72.5,77.5,85,95,105,115,125,135,145,155,170,190,210,235,275,350,450))+f'" fill="none" stroke="#6d7074" stroke-width=".4"/>')
for n,a in TA.items():
    a%=360
    if n in(220,200,180,160):rot={220:0,200:-10,180:-20,160:-30}[n]      # these four stand almost upright on the real dial
    elif 140<a<230:rot=a-180
    else:rot=a if a<=180 else a-360
    o.append(txt(n,59.6,a if n!=60 else 0,3.5,'#26282b',rot))
# the word TACHYMETRE, letter by letter along the ring
for i,ch in enumerate('TACHYMETRE'):o.append(txt(ch,59.6,9.5+2.75*i,3.1,'#8d9093',9.5+2.75*i))
# dark ring with the scale in hundredths: a number every five, four lines between them
o.append(f'<circle cx="100" cy="140" r="51.4" fill="none" stroke="{RING}" stroke-width="6.8"/>')
o.append('<path d="'+''.join(tick(49,53.9,3.6*i) for i in range(100) if i%5)+f'" fill="none" stroke="{PALE}" stroke-width=".45"/>')
for i in range(20):
    a=18*i;n=100 if i==0 else 5*i
    rot=a-180 if 140<a<220 else (a if a<=180 else a-360)
    o.append(txt(n,51.4,a,5.3,PALE,rot))
# dial centre with the fine seconds track: a line per second and four short ones between
o.append(f'<circle cx="100" cy="140" r="48" fill="{DIAL}"/>')
o.append('<path d="'+''.join(tick(46.7,48,1.2*i) for i in range(300) if i%5)+'" fill="none" stroke="#3a3c40" stroke-width=".3"/>')
o.append('<path d="'+''.join(tick(45.2,48,6*i) for i in range(60))+'" fill="none" stroke="#26282b" stroke-width=".45"/>')
# ---- three small dials: the dark grey one at 6 lies lowest; the pale grey one at 9 and the blue one at 3 both lie over it
IDX['small']=len(o)
SR=19.4;CD=25.3
def small(c,fill,rim,nums,ticks,tc):   # ticks: (degrees, inner radius, outer radius); nums: (text, x, y) from the centre of the small dial
    s=f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{SR}" fill="{fill}" stroke="{rim}" stroke-width=".7"/>'
    s+=''.join(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{r}" fill="none" stroke="{rim}" stroke-width=".35" opacity=".55"/>' for r in(5,9,13,16.4))
    d=''.join(tick(r0,r1,a,c) for a,r0,r1 in ticks)
    s+=f'<path d="{d}" fill="none" stroke="{tc}" stroke-width=".5"/>'
    for n,x,y in nums:s+=f'<text x="{f(c[0]+x)}" y="{f(c[1]+y+1.6)}" font-size="4.5" fill="{tc}">{n}</text>'
    return '<g>'+s+'</g>'
c9,c6,c3=(100-CD,140),(100,140+CD),(100+CD,140)
S9=[(30*i,16.7 if i%4==0 else 14,18.7) for i in range(12)]                       # twelve lines, short ones outside the numbers
S6=[(30*i,16 if i%3==0 else 14,17.4 if i%3==0 else 18.7) for i in range(12)]
S3=[(12*i,14 if i in(5,15,25) else 16.5,18.7) for i in range(30)]                # a line per minute, long ones at 5, 15 and 25
o.append(small(c6,ANT,'#2c2a2e',[('12',0,-12.6),('3',13.4,0),('6',0,13.4),('9',-13.4,0)],S6,'#eceae3'))
o.append(small(c9,GREY,'#8d8a85',[('60',0,-12.4),('20',9,6.8),('40',-9,6.8)],S9,'#f7f7f4'))
o.append(small(c3,BLUE,'#35495d',[('30',0,-12.4),('10',10,6.8),('20',-9.2,6.8)],S3,'#eef1f2'))
# short black bars at 3, 6 and 9, where a small dial takes the place of the hour marker
o.append('<path d="'+''.join(tick(45,48,a) for a in(90,180,270))+f'" fill="none" stroke="{INK}" stroke-width="1"/>')
# ---- hour markers: slim raised steel bars with a glowing strip, at every hour except 3, 6 and 9
IDX['markers']=len(o)
for h in(12,1,2,4,5,7,8,10,11):
    o.append(pg(quad(36.6,45.6,30*h,3.5),'#d5d7d8',f' stroke="{INK}" stroke-width=".6" stroke-linejoin="round"'))
    o.append(pg(quad(37.8,44.4,30*h,1),LU))
# ---- date between 4 and 5: the window and its figures are turned by 45 degrees, so the figures read outwards along the radius
IDX['date']=len(o)
def box(r0,r1,h):   # rectangle along the radius at 4:30, h = half width across it
    (x0,y0),(x1,y1)=P(r0,135),P(r1,135);k=h*.7071;return [(x0+k,y0-k),(x1+k,y1-k),(x1-k,y1+k),(x0-k,y0+k)]
o.append(pg(box(37.4,46.2,5.9),'#d3d3cd',f' stroke="{INK}" stroke-width=".6" stroke-linejoin="round"'))
o.append(pg(box(39,45.9,4.5),'#fbfbf8',' stroke="#5c5f63" stroke-width=".4"'))
dx,dy=P(42.4,135);o.append(f'<text x="{f(dx)}" y="{f(dy+2)}" font-size="5.6" font-weight="bold" fill="{INK}" transform="rotate(45 {f(dx)} {f(dy)})">15</text>')
# ---- lettering under 12: a bar for the maker name, two words that say what the watch does, a bar for the model name
IDX['text']=len(o)
o.append('<rect x="89" y="114.2" width="22" height="2.2" rx="1.1" fill="#4a4c50"/>')
o.append(f'<text x="100" y="120.6" font-size="2.9" letter-spacing=".45" fill="#2d2f33">CHRONOGRAPH</text>')
o.append(f'<text x="100" y="124.2" font-size="2.9" letter-spacing=".45" fill="#2d2f33">AUTOMATIC</text>')
o.append('<rect x="89.8" y="125.8" width="20.4" height="1.7" rx=".85" fill="#77797d"/>')
# ---- hands
IDX['hands']=len(o)
def hand(a,pts,fill,st=INK,sw=.7,c=(100,140)):
    cs,sn=cos(D(a)),sin(D(a));return pg([(c[0]+x*cs+r*sn,c[1]+x*sn-r*cs) for x,r in pts],fill,f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"')
def subhand(c,a,L):return hand(a,[(-.45,0),(-.45,L),(0,L+1),(.45,L),(.45,0)],'#f6f6f3',INK,.35,c)+f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="2" fill="#f6f6f3" stroke="{INK}" stroke-width=".5"/><circle cx="{f(c[0])}" cy="{f(c[1])}" r=".6" fill="{INK}"/>'
o.append('<g>'+subhand(c9,195,16.8)+subhand(c6,0,14.5)+subhand(c3,0,16.5)+'</g>')
HA,MA=305,60
for a,L in((HA,28.4),(MA,43.2)):                                  # straight steel hands: glowing strip, then a black end piece
    o.append(hand(a,[(-1.55,0),(-1.55,L-.6),(-.9,L),(.9,L),(1.55,L-.6),(1.55,0)],'#e6e7e8'))
    o.append(hand(a,[(-.6,6.5),(-.6,L*.66),(.6,L*.66),(.6,6.5)],LU,'none',0))
    o.append(hand(a,[(-.85,L*.72),(-.85,L-1.7),(.85,L-1.7),(.85,L*.72)],'#1d1e21','none',0))
# red stopwatch hand with an open box near the tip, resting at 12
o.append(f'<path d="M100 139V112.2M100 105.8V92.8" fill="none" stroke="{RED}" stroke-width="1.1" stroke-linecap="butt"/>')
o.append(f'<rect x="98.5" y="105.8" width="3" height="6.4" fill="none" stroke="{RED}" stroke-width=".9"/>')
o.append(f'<path d="M100 140V154.2" fill="none" stroke="{RED}" stroke-width="1.8"/>')
o.append(f'<circle cx="100" cy="140" r="2.6" fill="{RED}" stroke="#7d1218" stroke-width=".6"/>')
o.append('<circle cx="100" cy="140" r=".8" fill="#e9c9a0"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements',IDX)
