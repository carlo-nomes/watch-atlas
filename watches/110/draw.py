# Casio G-Shock DW-5000C-1A (1983, module 240). Writes front.svg.
# Sizes measured on the straight photo by Stollenbaeck on Wikimedia Commons (px), 680 px case width = 151 units.
# Element order matters for model.py: STRAP, buttons, bumper, wings, bezel, then glass and dial.
import os,json
from PIL import ImageFont
from shapely.geometry import Polygon,LineString,MultiLineString
INK='#15171c';K,KL,KD='#33343a','#48494f','#26272b';ST,STL='#a9adb1','#d3d6d9'
RED,YEL,TEAL,WH='#cf2a2c','#d9b63c','#55b0d2','#e9e8e3';LCD,DIG='#c4c7b5','#1d2422'
S=.222
f=lambda v:('%.2f'%v).rstrip('0').rstrip('.') if abs(v)>.004 else '0'
g=lambda dx,dy:(100+dx*S,140+dy*S)                        # px from the middle of the watch -> units
def poly(P,fill,sw=0,c=INK,extra=''):
    return '<path d="M'+'L'.join(f'{f(x)} {f(y)}' for x,y in P)+f'Z" fill="{fill}"'+(f' stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"' if sw else '')+extra+'/>'
def mir(L):  # left upper quarter, given from the top middle anticlockwise to 9 o'clock -> full outline
    q=[(-abs(x),-abs(y)) for x,y in L];return [g(*p) for p in q+[(x,-y) for x,y in q[::-1]]+[(-x,-y) for x,y in q]+[(-x,y) for x,y in q[::-1]]]
def circ(x,y,r,fill,sw=0,c=INK):return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"'+(f' stroke="{c}" stroke-width="{sw}"' if sw else '')+'/>'
FB=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',200);FR=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',200)
def text(t,cx,cy,w,cap,fill,bold=True,rot=0):
    """words centred at cx,cy, w wide with capitals cap high (units)"""
    fs=cap/.716;k=w/((FB if bold else FR).getlength(t)/200*fs)
    return f'<text transform="translate({f(cx)} {f(cy)})'+(f' rotate({rot})' if rot else '')+f' scale({f(k)} 1)" y="{f(cap/2)}" font-size="{f(fs)}"'+(' font-weight="700"' if bold else '')+f' fill="{fill}">{t}</text>'
o=[]
# ---- strap: three stepped ridges beyond the case cover, each with a darker lip and two round dimples
seg=[(383,446,196,183,424,126,20),(446,502,176,166,484,115,18),(502,560,160,151,540,106,17),(560,625,146,140,598,98,16)]
for v in(-1,1):
    for a,b,w0,w1,dy,dx,r in reversed(seg):
        x=lambda y:w0+(w1-w0)*(y-a)/(b-a);lip=a+20
        o.append(poly([g(s*w,v*y) for s,w,y in((-1,w0,a),(1,w0,a),(1,w1,b),(-1,w1,b))],K,1.6))
        o.append(poly([g(s*w,v*y) for s,w,y in((-1,w0,a),(1,w0,a),(1,x(lip),lip),(-1,x(lip),lip))],KD,.9))
        for s in(-1,1):o+=[circ(*g(s*dx,v*dy),r*S*.8,KD,.9)]
nS=len(o)
# ---- four round steel buttons, short, two on each side
for h in(-1,1):
    for v in(-1,1):
        x,y=g(h*309,v*118);o.append(f'<rect x="{f(min(x,x+h*5.6))}" y="{f(y-6)}" width="5.6" height="12" rx="1.6" fill="{ST}" stroke="{INK}" stroke-width="1.3"/>')
nB=len(o)
# ---- resin cover: stepped blocks at the sides
side=[(-150,-262),(-234,-262),(-254,-252),(-271,-252),(-290,-222),(-285,-214),(-300,-193),(-311,-191),(-309,-163),(-311,-124),(-338,-70),(-338,70),(-311,124),(-309,163),(-311,191),(-300,193),(-285,214),(-290,222),(-271,252),(-254,252),(-234,262),(-150,262)]
o.append(poly([g(*p) for p in side]+[g(-x,-y) for x,y in side],KD,1.8))
# ---- wide ends of the cover over the strap, one round dimple at each side
for v in(-1,1):
    o.append(poly([g(x,v*y) for x,y in((-206,381),(206,381),(246,279),(236,266),(-236,266),(-246,279))],K,1.8))
    for s in(-1,1):
        x,y=g(s*163,v*341);o+=[circ(x,y,5.2,KD,1.1),circ(x,y+v*.0+.9,3.2,K)]
nW=len(o)
# ---- raised frame around the glass: flat top, soft eight-sided outline, no separate plates
BZ=[(0,-287),(-146,-287),(-181,-284),(-215,-268),(-258,-228),(-292,-182),(-308,-139),(-312,-99),(-312,0)]
IN=[(0,-231),(-150,-231),(-172,-224),(-207,-197),(-241,-163),(-260,-130),(-267,-99),(-267,0)]
o.append(poly(mir(BZ),K,2))
o.append(poly(mir(IN),'#0d0e11',1.4))
nZ=len(o)
# ---- red line and brick pattern
RL=[(0,-173),(-138,-173),(-155,-168),(-206,-103),(-217,-84),(-219,-70),(-219,0)]
RL=[(0,-171),(-146,-171),(-160,-166),(-208,-104),(-216,-88),(-217.5,-74),(-217.5,0)]
BR=[(0,-161),(-142,-161),(-151,-157),(-197,-99),(-205,-84),(-206,-70),(-206,0)]
o.append(poly(mir(RL),'none',1.7,RED))
field=Polygon(mir(BR));o.append(poly(mir(BR),'#1b1715'))
rowh,bw=1.95,5.6;x0,y0,x1,y1=field.bounds;L=[];n=0;y=y0+rowh/2
while y<y1:
    L.append(LineString([(x0-2,y),(x1+2,y)]))
    x=x0+(bw/2 if n%2 else 0)
    while x<x1:L.append(LineString([(x,y),(x,min(y+rowh,y1))]));x+=bw
    y+=rowh;n+=1
keep=field.difference(Polygon([g(-171,-106),g(171,-106),g(171,106),g(-171,106)])).difference(Polygon([g(-117,-158),g(-54,-158),g(-54,-112),g(-117,-112)]))
m=MultiLineString(L).intersection(keep);d=''.join('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in q.coords) for q in m.geoms if q.geom_type=='LineString' and q.length>.3)
o.append(f'<path d="{d}" fill="none" stroke="#6b5d4c" stroke-width=".34"/>')
# ---- words on the dial
o.append(text('PROTECTION',*g(4,-254),273*S,24*S,WH))
o.append(f'<rect x="{f(100-139*S)}" y="{f(140+247*S)}" width="{f(278*S)}" height="5" rx="2.5" fill="{WH}"/>')
o.append(f'<rect x="{f(g(-133,0)[0])}" y="{f(g(0,-201)[1])}" width="{f(105*S)}" height="3.3" rx="1.6" fill="{WH}"/>')
o.append(text('Lithium',*g(31,-192),71*S,16*S,YEL,False))
sx,sy=g(119,-192);o.append(circ(sx,sy,1.35,YEL));o.append('<path d="'+''.join(f'M{f(sx+h*(2.2+1.35*i))} {f(sy-1.75)}q{f(h*.35)} 1.75 0 3.5' for h in(-1,1) for i in range(4))+f'" fill="none" stroke="{YEL}" stroke-width=".6"/>')
bx,by=g(-85.5,-135);hx=30*S;o.append(poly([(bx-hx*.86,by-19.5*S),(bx+hx*.86,by-19.5*S),(bx+hx,by-15*S),(bx+hx,by+4*S),(bx,by+21*S),(bx-hx,by+4*S),(bx-hx,by-15*S)],'#1b1715',.75,YEL))
o.append(f'<path d="M{f(bx-4.7)} {f(by-2.35)}h9.4M{f(bx-4.7)} {f(by-.2)}h9.4" stroke="{YEL}" stroke-width="1.1" fill="none"/>');o.append(poly([(bx-4.4,by+1.35),(bx+4.4,by+1.35),(bx,by+3.7)],YEL))
def right(t,x1,y,w):
    X,Y=g(x1,y);a,b=g(x1+8,y);return text(t,X-w*S/2,Y,w*S,11.5*S,WH)+poly([(a,b-1.15),(a+4,b),(a,b+1.15)],WH)
R=lambda t,x1,y,w:'<g>'+right(t,x1,y,w)+'</g>'
o.append(R('ALM. ON·OFF',134,-144,104));o.append(R('LAP·RESET/REPEAT',134,-126,154))
o.append(R('START·STOP',134,124,98));o.append(R('SIG. ON·OFF',134,143,98))
o.append(text('WATER RESIST',*g(-73,122),186*S,14*S,TEAL));o.append(text('200M',*g(-73,145),109*S,18*S,TEAL))
o.append(text('ALARM CHRONOGRAPH',*g(0,190),233*S,14.5*S,YEL,False))
for t,h,y,dy,w,r in(('ADJUST',-1,-47,-88,60,-90),('MODE',-1,48,85,46,-90),('LIGHT',1,-50,-88,44,90),('24HR',1,54,85,42,90)):
    o.append(text(t,*g(h*232.5,y),w*S,11*S,WH,True,r));o.append(circ(*g(h*232.5,dy),5.3*S,WH))
# ---- screen
x,y=g(-170.5,-105);o.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(341*S)}" height="{f(210*S)}" rx="2.4" fill="#e4e4de" stroke="{INK}" stroke-width=".5"/>')
x,y=g(-163,-98);o.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(326*S)}" height="{f(196*S)}" rx="1.4" fill="{LCD}" stroke="#6f7266" stroke-width=".5"/>')
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg','-':'g','F':'aefg','R':'aefgbr','S':'afgcd','A':'abcefg'}
def digit(ch,x,y,w,h,t):
    """one figure from cut segments; x,y = lower left, leaning a little to the right"""
    e=t*.12;sl=.075;p=lambda u,v:(x+u+sl*v,y-v);m=h/2;q=t/2;r=''
    Z={'a':[(e*2,h),(w-e*2,h),(w-t-e,h-t),(t+e,h-t)],'d':[(e*2,0),(w-e*2,0),(w-t-e,t),(t+e,t)],'g':[(t*.55,m),(t+e,m+q),(w-t-e,m+q),(w-t*.55,m),(w-t-e,m-q),(t+e,m-q)],
       'f':[(0,h-e*2),(t,h-t-e),(t,m+q+e),(t*.4,m+e*1.5),(0,m+q)],'e':[(0,e*2),(t,t+e),(t,m-q-e),(t*.4,m-e*1.5),(0,m-q)],
       'b':[(w,h-e*2),(w-t,h-t-e),(w-t,m+q+e),(w-t*.4,m+e*1.5),(w,m+q)],'c':[(w,e*2),(w-t,t+e),(w-t,m-q-e),(w-t*.4,m-e*1.5),(w,m-q)],'r':[(w*.45,m-q-e),(w*.45+t,m-q-e),(w,0),(w-t,0)]}
    if ch=='-':Z['g']=[(0,m+q),(w,m+q),(w,m-q),(0,m-q)]
    for s in SEG[ch]:r+='M'+'L'.join(f'{f(a)} {f(b)}' for a,b in (p(*k) for k in Z[s]))+'Z'
    return r
d='';px=lambda cx:g((cx/3+230)-521,0)[0];py=lambda cy:g(0,(cy/3+300)-515)[1];u=S/3
for ch,cx in(('F',470),('R',585)):d+=digit(ch,px(cx),py(520),86*u,110*u,24*u)
for ch,cx in(('1',870),('2',975),('-',1062),('2',1140),('5',1236)):d+=digit(ch,px(cx),py(552),(76 if ch!='-' else 48)*u,134*u,25*u)
for ch,cx in(('1',425),('0',578),('0',795),('9',950)):d+=digit(ch,px(cx),py(880),122*u,226*u,38*u)
for ch,cx in(('3',1105),('7',1218)):d+=digit(ch,px(cx),py(882),88*u,162*u,29*u)
o.append(f'<rect x="{f(px(833))}" y="{f(py(388))}" width="{f(494*u)}" height="{f(195*u)}" rx="1.2" fill="none" stroke="{DIG}" stroke-width=".55"/>')
o.append(f'<path d="{d}" fill="{DIG}"/>');o+=[circ(px(752),py(716),1.35,DIG),circ(px(744),py(816),1.35,DIG)]
o.append(text('PM',px(470),py(598),70*u,38*u,DIG))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements; strap 0-',nS-1,'buttons -',nB-1,'bumper',nB,'wings -',nW-1,'bezel',nW,'glass',nW+1)
