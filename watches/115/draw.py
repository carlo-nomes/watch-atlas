# A. Lange & Söhne Datograph, first version, reference 403.035: platinum, black dial, black alligator strap. Writes front.svg and idx.json.
# Measured on a straight dealer photo: case 578 px wide = 140 units, so 1 px = 0.242 units and 1 mm = 3.59 units.
import os,sys;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(os.path.dirname(H),'111'))
from dk import *
M,ML,MD='#c6c9cd','#e3e5e7','#9fa4a9';BK,WH,SUB,BLU='#1b1b1e','#f2f1ec','#e4dfd0','#1d3f8f';APP='#d5d8db'
SER='Times New Roman,Liberation Serif,Times,serif';SE=f' font-family="{SER}"'
S=Sheet()
# strap: black alligator with tone-on-tone stitching
for v in(-1,1):
    y0=140+v*72.5 if v>0 else -6;h=140-72.5+6
    S.add('band',re(63.7,y0,72.6,h,'#26282e',2),croc(66.5,133.5,y0,h,115+v,'#31343b','#111216'))
# lugs: short and straight with squared tips
for h in(1,-1):
    for v in(1,-1):
        S.add('lugs',pa('M36.3 50V83.5H44.6L45.6 82.3L46.6 74L49.6 54.6L47.6 51.4L46 50Z',M,2,extra=f' transform="translate(100 140) scale({h} {v})" stroke-linejoin="round"'))
# two rectangular stopwatch buttons at 2 and 4, flat date button at 10, crown at 3
def button(a,w,r1,fill=ML):
    """wide rectangular button that lies right against the case, its outer face curved like the case"""
    q=w/2;return f'<g transform="rotate({a} 100 140)"><path d="M{f(100-q)} 72V{f(140-r1+1.7)}Q100 {f(140-r1-1.7)} {f(100+q)} {f(140-r1+1.7)}V72Z" fill="{fill}" stroke="{INK}" stroke-width="1.7" stroke-linejoin="round"/><path d="M{f(100-q)} {f(140-r1+3.4)}Q100 {f(140-r1)} {f(100+q)} {f(140-r1+3.4)}" fill="none" stroke="{MD}" stroke-width=".9"/></g>'
for a in(60,120):S.add('pushers',button(a,18,76.3))
S.add('pushers',button(290,17,73.4))
S.add('crown',re(168,136,4,8,MD,1.3))
S.add('crown',re(170.6,128.2,11,23.6,ML,1.9,rx=2.2))
S.add('crown',pa(''.join(f'M172 {f(y)}H181' for y in[131.2+2.94*i for i in range(7)]),'none',.9))
# case and wide stepped polished ring
S.add('case',ci(70,M,2))
S.add('ring',ci(67.2,ML,.9),ci(62,'none',.8,MD))
S.add('open',ci(59.3,'#8f949a',1.4))
# black dial; outer ring with the speed scale, a white line, then a fine seconds track
S.add('dial',ci(58.2,BK,.6))
S.add('dial',ci(49,'none',.6,WH))
S.add('dial',ci(47.95,'none',2.1,WH,extra=' stroke-dasharray=".28 .72426" stroke-dashoffset=".14" stroke-linecap="butt"'))     # five fine lines per second, as a dashed circle to keep the file small
S.add('dial',ticks(46.3,49,[6*i for i in range(60) if i%5],WH,.5))
S.add('dial',ticks(46,49,[30*i for i in range(12)],WH,.8))
for i in range(12):
    if i in(4,8):continue                                        # 20 and 40 are covered by the small dials
    S.add('dial',rtx(44.2,30*i,str(i*5 or 60),2.9,WH,flip=True))
# speed scale: 70 to 400, base 1000 metres. Angle = 21600 / speed
sp=[70,80,90,100,110,120,130,140,150,160,170,180,190,210,240]
S.add('dial',ticks(49,50.4,[21600/v for v in sp+[280,330,400]],WH,.7))
S.add('dial',pa(arc(50.9,52,91),'none',.4,WH),ticks(49.9,50.9,[21600/v for v in range(240,401,10)],WH,.3))
for v in sp:
    a=21600/v
    if v<=120:S.add('dial',rtx(54,a,str(v),5.2,WH,flip=a<=270,extra=SE))
    else:
        x,y=P(54.2,a);S.add('dial',f'<text x="{f(x)}" y="{f(y+1.55)}" font-size="4.3" fill="{WH}"{SE} transform="rotate({f(a-90)} {f(x)} {f(y)})">{v}</text>')
for v in(280,330,400):
    a=21600/v;x,y=P(53.3,a);S.add('dial',f'<text x="{f(x)}" y="{f(y+1)}" font-size="2.5" fill="{WH}"{SE} transform="rotate({f(a-90)} {f(x)} {f(y)})">{v}</text>')
S.add('dial',rtx(56.9,58,'BASE 1000',2.2,WH,extra=SE),rtx(56.9,76,'METERS',2.2,WH,extra=SE))
S.add('dial',pa(arc(53.7,-37,37),'none',2.6,'#b9b9b4',' stroke-linecap="round"'))          # maker name as a curved bar
# hour markers: Roman numerals at 2, 6 and 10, faceted bars at 1, 5, 7 and 11, studs at 3 and 9, a double stud at 12
for a,t in((60,'II'),(180,'VI'),(300,'X')):
    S.add('dial',rtx(38.6,a,t,12.6,APP,extra=SE+f' font-weight="bold" stroke="{INK}" stroke-width=".25"'))
for a in(30,150,210,330):S.add('dial',pg(quad(35,43.4,a,2.3),APP,.4))
for x in(58.6,141.4):S.add('dial',re(x-1.1,138.4,2.2,2.2,APP,.3))
S.add('dial',re(97.6,98,2,2.4,APP,.3),re(100.4,98,2,2.4,APP,.3))
# large date in two panes under 12
S.add('date',re(87.9,102,24.2,14.5,'#c9ccd0',.8),re(89,103.1,10.6,12.3,'#f6f6f3',.4),re(100.4,103.1,10.6,12.3,'#f6f6f3',.4))
S.add('date',tx(94.3,113.4,'2',12.4,INK,extra=SE+' font-weight="bold"'),tx(105.7,113.4,'5',12.4,INK,extra=SE+' font-weight="bold"'))
# lettering: model name as a bar, FLYBACK as a word
S.add('dial',bar(100,122,30,2.1,'#a9a9a5'),tx(100,126.6,'FLYBACK',2.9,'#dcdcd6',extra=SE+' letter-spacing=".6"'))
# two pale small dials below the centre line: seconds on the left, 30 minutes on the right
def sub(cx,nums,n,ha,tail):
    cy=150.4;o=ci(17,SUB,.7,cx=cx,cy=cy)
    o+=ticks(14.2,16.3,[360/n*i for i in range(n)],INK,.45,cx,cy)+ticks(13.2,16.3,[60*i for i in range(6)],INK,.9,cx,cy)
    for i,t in enumerate(nums):
        o+=rtx(10.6,60*i,t,4,INK,cx,cy,SE,flip=True)
    o+=hand(ha,[(-.35,-tail),(-.5,0),(-.25,13.8),(.25,13.8),(.5,0),(.35,-tail)],BLU,.2,cx=cx,cy=cy)
    if tail:o+=hand(ha,[(0,-tail),(1.2,-tail-1.4),(0,-tail-3),(-1.2,-tail-1.4)],SUB,.6,BLU,cx=cx,cy=cy)          # open diamond on the tail
    o+=ci(1.5,BLU,.4,cx=cx,cy=cy)+ci(.55,'#d6dbe6',cx=cx,cy=cy)
    return f'<g>{o}</g>'
S.add('subs',sub(73.9,['60','10','20','30','40','50'],60,236,5.6),sub(126.1,['30','5','10','15','20','25'],30,0,0))
# hands: alpha-shaped with a glowing strip; stopwatch hand at rest on 12 with a diamond-shaped tail
HA,MA=303.9,47
S.add('hands',hand(HA,[(-.7,3),(-1.9,8.5),(0,34.6),(1.9,8.5),(.7,3)],'#d9dcdf',.6),hand(HA,[(-.8,11),(0,27),(.8,11)],'#f4f3ea',0))
S.add('hands',hand(MA,[(-.7,3),(-1.8,9),(0,46.2),(1.8,9),(.7,3)],'#d9dcdf',.6),hand(MA,[(-.75,12),(0,37),(.75,12)],'#f4f3ea',0))
S.add('hands',hand(0,[(-.35,-21),(-.3,48.6),(.3,48.6),(.35,-21)],'#d9dcdf',.25),pg([(100,161.2),(102.8,164.2),(100,167.2),(97.2,164.2)],BK,.9,'#d9dcdf'))
S.add('hands',ci(4.3,'#d9dcdf',.8),ci(2.4,'none',.5,'#8b9096'),ci(.9,'#8b9096'))
S.write(H)
