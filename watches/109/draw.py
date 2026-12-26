# Casio Casiotron, first model of 1974 (module QW02): steel case marked 02-501 on the back, green dial marked 02-511, steel bracelet. Writes front.svg.
# Measured on straight photos of worn examples sold at Yahoo Auctions Japan (c1252562449 pictures 1, 6 and 9; s1249069272 picture 1). Case 39.0 mm wide = 138 units, so 1 mm = 3.54 units.
# Element numbers used by model.py are printed at the end.
import os
from math import sin,cos,pi
from shapely.geometry import Polygon,Point,box
from shapely.ops import unary_union
INK='#15171c';M,ML,MD='#c1c5c9','#e2e4e6','#8b9196';BR='#abb0b4'
LCD,SEG='#8d927b','#15171c';RED='#a01f26';MAT='#b9bdbd'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
o=[];IDX={}
R=69;L=75.2;CR=65.6;PITCH=13.2          # body radius, half length over the two hoods, where the hood folds down, length of a link
half=lambda d:35-(d-L)*.06              # half width of the bracelet
# ---- steel bracelet: plain links in the middle with an open gap between them; the side links are shifted by a third of a link
for v in(-1,1):
    Y=lambda d:140+v*d;g=''
    def link(a,b,x0,x1,x2,x3,c):          # x0,x1 at distance a; x2,x3 at distance b
        return pg([(x0,Y(a)),(x1,Y(a)),(x3,Y(b)),(x2,Y(b))],c,f' stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"')
    g+=pg([(100-half(L)+1,Y(L-1)),(100+half(L)-1,Y(L-1)),(100+half(146)-1,Y(146)),(100-half(146)+1,Y(146))],'#3a3e44')
    for h in(-1,1):
        for k in range(6):
            a=L+2.4+PITCH*k;b=a+PITCH-.5;p=.59
            g+=link(a,b,100+h*half(a)*p,100+h*half(a),100+h*half(b)*p,100+h*half(b),M)
    for a,b in [(L-1,L+6.6)]+[(L+8+PITCH*k,L+8+PITCH*k+PITCH-1.5) for k in range(5)]:
        g+=link(a,b,100-half(a)*.59,100+half(a)*.59,100-half(b)*.59,100+half(b)*.59,ML)
    IDX['band_top' if v<0 else 'band_bottom']=len(o);o.append(f'<g>{g}</g>')
# ---- one round button, a little below 3, pointing straight sideways
IDX['button']=len(o)
o.append(f'<rect x="162" y="152.3" width="10.4" height="11.4" rx="1.4" fill="{ML}" stroke="{INK}" stroke-width="1.4"/>')
# ---- case: a round body that runs out into a broad hood at the top and bottom, with hollow flanks
IDX['case']=len(o)
SIDE=[(37,L),(40.3,CR),(42.4,61.4),(45.3,56.8),(50.8,48.4),(57.6,38)]
hood=lambda s:Polygon([(x,s*y) for x,y in SIDE]+[(-x,s*y) for x,y in SIDE[::-1]])
U=unary_union([Point(0,0).buffer(R,64),hood(1),hood(-1)])
out=list(U.simplify(.05).exterior.coords)[:-1]
sh=lambda P:[(100+x,140+y) for x,y in P]
o.append(pg(sh(out),ML,f' stroke="{INK}" stroke-width="2" stroke-linejoin="round"'))
# brushed top, with a polished edge along the flanks and a polished slope at the end of each hood
IDX['brushed']=len(o)
B=U.buffer(-2.6).intersection(box(-80,-CR,80,CR))
o.append(pg(sh(list(B.simplify(.08).exterior.coords)[:-1]),BR,f' stroke="{MD}" stroke-width=".9" stroke-linejoin="round"'))
o.append('<g>'+''.join(f'<path d="M{f(100-40.3)} {f(140+v*CR)}H{f(100+40.3)}" fill="none" stroke="{INK}" stroke-width="1.1"/>' for v in(-1,1))+'</g>')
# ---- polished ring with a sloped inner edge, then the dark gap around the glass
IDX['ring']=len(o)
o.append(f'<circle cx="100" cy="140" r="61.5" fill="{M}" stroke="{INK}" stroke-width="1.6"/>')
o.append(f'<circle cx="100" cy="140" r="58" fill="{ML}" stroke="{MD}" stroke-width=".8"/>')
o.append(f'<circle cx="100" cy="140" r="54.6" fill="#4c5258" stroke="{INK}" stroke-width="1"/>')
# ---- fluted metal ring under the glass
IDX['flange']=len(o)
o.append('<circle cx="100" cy="140" r="53" fill="#eceeef"/>')
n=120
o.append('<path d="'+''.join(f'M{f(100+48.9*sin(2*pi*i/n))} {f(140-48.9*cos(2*pi*i/n))}L{f(100+52.8*sin(2*pi*i/n))} {f(140-52.8*cos(2*pi*i/n))}' for i in range(n))+'" fill="none" stroke="#6a7177" stroke-width=".9" stroke-linecap="butt"/>')
# ---- dial: level bands, almost black at the top and bottom and pale green in the middle
IDX['dial']=len(o)
o.append(f'<circle cx="100" cy="140" r="48.5" fill="#0e1713" stroke="{INK}" stroke-width=".9"/>')
o.append('<defs><clipPath id="w109-c"><circle cx="100" cy="140" r="48.1"/></clipPath></defs>')
BANDS=[(-31,'#13231b'),(-25,'#1b3526'),(-19,'#274a35'),(-13.5,'#366045'),(-8.5,'#4a7657'),(-3.5,'#5f8d6b'),(1,'#74a07d'),(6,'#6a9774'),(11,'#527f5f'),(16,'#3a6549'),(21,'#274a35'),(26,'#192f23'),(31.5,'#0e1713')]
g=''.join(f'<rect x="50" y="{f(140+a)}" width="100" height="{f(b-a+.1)}" fill="{c}"/>' for (a,c),(b,_) in zip(BANDS,BANDS[1:]))
o.append(f'<g clip-path="url(#w109-c)">{g}</g>')
# lettering: raised steel bars where the maker name (above) and the model name (below) stand; at the foot a faint bar for the number, and JAPAN
IDX['text']=len(o)
o.append(f'<rect x="86.3" y="102.1" width="27.4" height="3.6" rx="1.8" fill="{ML}"/>')
o.append(f'<rect x="81.9" y="174.6" width="36.2" height="3.2" rx="1.6" fill="{ML}"/>')
o.append('<g fill="#8d9a92"><rect x="86.2" y="184" width="10.6" height="1.6" rx=".8" transform="rotate(7 91.5 184.8)"/><text x="109" y="185.8" font-size="3" letter-spacing=".5" transform="rotate(-9 109 185)">JAPAN</text></g>')
# ---- screen: polished frame with rounded corners, a mat of fine upright lines, and the screen itself
IDX['screen']=len(o)
o.append(f'<rect x="64.3" y="113.4" width="71.4" height="53.2" rx="6.4" fill="{ML}" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<rect x="68.4" y="115.9" width="63.2" height="48.6" rx="3.8" fill="{MAT}" stroke="#5e656a" stroke-width=".7"/>')
o.append('<path d="'+''.join(f'M{f(69.5+1.13*i)} {116.6 if 1<i<53 else 118}V{163.8 if 1<i<53 else 162.4}' for i in range(55))+'" fill="none" stroke="#7b8283" stroke-width=".45" stroke-linecap="butt"/>')
IDX['lcd']=len(o)
o.append(f'<path d="M73.6 119.6H126.4Q128.2 119.6 128.2 121.4V134.6H71.8V121.4Q71.8 119.6 73.6 119.6ZM71.8 136.3H128.2V155.6Q128.2 157.4 126.4 157.4H73.6Q71.8 157.4 71.8 155.6Z" fill="{LCD}" stroke="#5e656a" stroke-width=".4"/>')
SEGS={'0':'abcdef','1':'bc','2':'abdeg','3':'abcdg','4':'bcfg','5':'acdfg','6':'acdefg','7':'abc','8':'abcdefg','9':'abcdfg','S':'acdfg','U':'bcdef'}
def digit(ch,x,y,w,h,t,sl=.08):
    """seven-segment figure: x,y = top left, w,h = size, t = stroke; leans a little to the right"""
    m=h/2;q=lambda px,py:(x+px+(h-py)*sl,y+py)
    S={'a':[(t*.3,0),(w-t*.3,0),(w-t*1.1,t),(t*1.1,t)],'d':[(t*1.1,h-t),(w-t*1.1,h-t),(w-t*.3,h),(t*.3,h)],
       'g':[(t*.7,m),(t*1.2,m-t/2),(w-t*1.2,m-t/2),(w-t*.7,m),(w-t*1.2,m+t/2),(t*1.2,m+t/2)],
       'f':[(0,t*.3),(t,t*1.1),(t,m-t*.6),(0,m-t*.1)],'e':[(0,m+t*.1),(t,m+t*.6),(t,h-t*1.1),(0,h-t*.3)],
       'b':[(w,t*.3),(w,m-t*.1),(w-t,m-t*.6),(w-t,t*1.1)],'c':[(w,m+t*.1),(w,h-t*.3),(w-t,h-t*1.1),(w-t,m+t*.6)]}
    return ''.join('M'+'L'.join(f'{f(a)} {f(b)}' for a,b in (q(*p) for p in S[s]))+'Z' for s in SEGS[ch])
d=''
# row of flags: only the first and the last are lit. The first is blunt on the left and pointed on the right, the last is notched on the left and blunt on the right
d+='M74.1 126.7H78.1L79.8 128.4L78.1 130.1H74.1Q73.1 130.1 73.1 129.1V127.7Q73.1 126.7 74.1 126.7Z'
d+='M120.3 126.7H125.4Q126.6 126.7 126.6 127.9V128.9Q126.6 130.1 125.4 130.1H120.3L121.8 128.4Z'
# large time
W,H,T,Y0=9.8,16,2.1,139
d+=digit('1',65.6,Y0,W,H,T)+digit('0',79.2,Y0,W,H,T)
d+='M95.9 143a1.4 1.4 0 1 0 2.8 0a1.4 1.4 0 1 0-2.8 0ZM94.7 151.8a1.4 1.4 0 1 0 2.8 0a1.4 1.4 0 1 0-2.8 0Z'
d+=digit('5',102.8,Y0,W,H,T)+digit('8',115.3,Y0,W,H,T)
IDX['digits']=len(o)
o.append(f'<path d="{d}" fill="{SEG}"/>')
# printed rows: weekdays with Sunday in red, tens of seconds with PM in red
IDX['print']=len(o)
X=(76.2,84.1,91.9,99.8,107.8,115.4,123.2)
g='';w='#f4f5f2'
for x,s in zip(X,('Sun','Mon','Tue','Wed','Thu','Fri','Sat')):g+=f'<text transform="translate({f(x)} 125) scale(.72 1)" font-size="4.6" font-weight="bold" fill="{RED if s=='Sun' else w}">{s}</text>'
for x,s in zip(X,('0','10','20','30','40','50','PM')):g+=f'<text x="{f(x)}" y="133.7" font-size="3.1" font-weight="bold" fill="{RED if s=='PM' else w}">{s}</text>'
o.append(f'<g>{g}</g>')
if __name__=='__main__':
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
    print(len(o),'elements',IDX)
