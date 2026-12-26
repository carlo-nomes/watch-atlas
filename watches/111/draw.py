# Vacheron Constantin Overseas 4500V/110A-B128: steel, blue dial, steel bracelet. Writes front.svg and idx.json.
# Measured on a straight dealer photo: case 576 px wide = 148 units, so 1 px = 0.257 units and 1 mm = 3.61 units.
import os,sys;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from dk import *
ST,SL,SD,SW='#c2c7cc','#e6e9ec','#8d939a','#f1f3f4'
BL,BD,BF='#24389c','#182670','#41548f';W='#f4f5f3'
S=Sheet()
HALF=[(0,74),(10,73.6),(20,71.8),(31,68.2),(40,65.4),(56,59.2),(74.5,51.3),(88,41.7)]   # half width of the case at distance |y| from the centre; corner at 74.5
def half(y):
    y=abs(y)
    for (a,p),(b,q) in zip(HALF,HALF[1:]):
        if a<=y<=b:return p+(q-p)*(y-a)/(b-a)
    return 41.7-(y-88)*.04                                                  # bracelet narrows slowly
PITCH=20.5
# bracelet: each link is one brushed piece whose narrower middle reaches back into the link before it; a polished wedge cuts in at both sides of every joint (the half cross)
for v in(-1,1):
    Y=lambda d:140+v*d
    S.add('band',pg([(100-half(86),Y(86)),(100+half(86),Y(86)),(100+half(141),Y(141)),(100-half(141),Y(141))],ST,2))
    j=[88+PITCH*k for k in(1,2)]
    S.add('band',pa(''.join(f'M{f(100-half(d))} {f(Y(d))}H87.8V{f(Y(d-8.3))}H112.2V{f(Y(d))}H{f(100+half(d))}' for d in j),'none',1.4))
    w=''
    for d in[88]+j:
        for h in(-1,1):w+=f'M{f(100+h*(half(d)-1))} {f(Y(d))}L{f(100+h*8)} {f(Y(d+4))}L{f(100+h*12.2)} {f(Y(d))}Z'
    S.add('band',pa(w,SD,.9))
# crown: fluted, at 3, no guards
S.add('crown',re(172,129.8,11.6,20.4,ST,1.8,rx=2.6))
S.add('crown',pa(''.join(f'M174.6 {f(y)}H183' for y in[132.6+2.96*i for i in range(6)]),'none',.9))
# case: barrel shape with straight slanted shoulders, brushed top, polished slanted edge
ys=[-88+176*i/88 for i in range(89)]
out=[(100+half(y),140+y) for y in ys]+[(100-half(y),140+y) for y in ys[::-1]]
S.add('case',pg(out,ST,2))
ch='';fc=''
for v in(-1,1):
    fc+=f'M52.4 {f(140+v*74.5)}H147.6L141 {f(140+v*88)}H59Z'
    for h in(-1,1):
        ch+='M'+'L'.join(f'{f(100+h*x)} {f(140+v*y)}' for x,y in[(65.4,40),(59.2,56),(51.3,74.5),(41.7,88),(41,88),(47.6,74.5),(62.4,44)])+'Z'
S.add('caseart',pa(fc,'#d2d6d9',.9))                                      # each end of the case slopes down beyond a straight edge
S.add('caseart',pa(ch,SL,.7))
S.add('caseart',pa(''.join(f'M87.8 {f(140+v*88)}V{f(140+v*70)}M112.2 {f(140+v*88)}V{f(140+v*70)}M87.8 {f(140+v*79.7)}H112.2' for v in(-1,1)),'none',1))
# ring: round base, and on it a polished ring with six notches (at 12, 2, 4, 6, 8 and 10)
S.add('base',ci(72,'#aeb4ba',1.6))
pts=[]
for k in range(6):
    c=30+60*k
    pts+=[P(72,c+t) for t in[-14.5+29*i/8 for i in range(9)]]+[P(65,c+t) for t in[14.5+31*i/8 for i in range(9)]]
S.add('ring',pg(pts,SL,1.6))
S.add('ringart',ci(61.6,'none',.7,'#aab0b6'))
S.add('open',ci(60,'#d9dde0',1.3))
# dial: pale blue sloped ring with minute numbers, dark track with white minute lines, blue centre
S.add('dial',ci(59,BF,.7))
S.add('dial',ticks(56.2,58.6,[6*i for i in range(60) if i%5],'#dfe5f2',.45))
for i in range(12):S.add("dial",rtx(55.9,30*i,str(i*5 or 60),3.5,"#eef1f8",extra=' font-weight="bold"',flip=True))
S.add('dial',ci(52.5,BD,.7))
S.add('dial',ticks(45.2,49.6,[6*i for i in range(60) if i%5],W,.9))
S.add('dial',ci(44.4,BL,.5,'#3c53b4'))
# hour markers: wide tapered blocks at 12, 6 and 9, slim tapered bars elsewhere, nothing at 3
for i in range(12):
    if i==3:continue
    big=i%3==0
    S.add('dial',pg(quad(35 if big else 34,51,30*i,4.2 if big else 2.1,7 if big else 2.7),'#aeb5bd',.6))
    S.add('dial',pg(quad(36.2 if big else 34.8,50,30*i,2.6 if big else 1,5.2 if big else 1.5),W))
# date at 3: white window in a steel frame
S.add('dial',re(135.7,134.6,14.2,10.8,'#c9ced3',.7))
S.add('dial',re(136.8,135.6,12,8.8,'#fbfbf8',.4))
S.add('dial',tx(142.8,142.7,'22',7.6,INK,extra=' font-weight="bold"'))
# lettering: emblem and maker name as plain bars, the city as a word
S.add('dial',bar(100,112.5,5,2,'#aeb9de'))
S.add('dial',bar(100,121.2,47,2.3,'#aeb9de'))
S.add('dial',tx(100,128.6,'GENEVE',3.3,'#dfe4f3',extra=' font-weight="bold" letter-spacing=".3"'))
# hands: straight bars with a pointed tip and a glowing strip, thin seconds needle with a long leaf-shaped tail
HA,MA,SA=304,52,218
S.add('dial',hand(HA,[(-1.1,2.5),(-1.8,7),(-1.8,31.5),(0,36.7),(1.8,31.5),(1.8,7),(1.1,2.5)],'#c9ced3'))
S.add('dial',hand(HA,[(-.85,12),(-.85,30.8),(0,33.3),(.85,30.8),(.85,12)],W,0))
S.add('dial',hand(MA,[(-1,2.5),(-1.6,7),(-1.6,44),(0,49),(1.6,44),(1.6,7),(1,2.5)],'#c9ced3'))
S.add('dial',hand(MA,[(-.75,14),(-.75,43.4),(0,45.8),(.75,43.4),(.75,14)],W,0))
S.add('dial',hand(SA,[(-.3,0),(-.3,55),(.3,55),(.3,0)],'#d9dde0',.25))
S.add('dial',hand(SA,[(-.45,0),(-.6,-12),(-1.7,-21),(0,-27),(1.7,-21),(.6,-12),(.45,0)],'#d9dde0',.4))
S.add('dial',ci(3.4,'#d9dde0',.8))
S.add('dial',ci(1.5,'#5d6369',0))
S.write(H,'font-family="Arial, Helvetica, sans-serif" text-anchor="middle"')
