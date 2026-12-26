"""The movement of the Datograph 403.035 (calibre L951.1) as seen through the back.
Every position was read from a straight dealer photo (European Watch Company 66089-4) in four enlarged quarters:
A upper left, B upper right, C lower left, E lower right. One unit of the drawing is 4.04 photo pixels, or 16.2 pixels of an enlarged quarter."""
import h
from h import *
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.') if abs(v)>.04 else '0'
h.f=f                                   # one decimal is enough here and keeps the file small
K=.2473/4
Q={'A':(300,265),'B':(515,265),'C':(300,485),'E':(515,485)}
def T(q,x,y):a,b=Q[q];return 100+(a+x/4-521)*.2473,140+(b+y/4-493)*.2473
def pts(t):
    """'A 10,20 30,40 B 5,6' -> list of drawing points; the letter says which quarter the numbers belong to"""
    o=[];q='A'
    for w in t.split():
        if w in Q:q=w
        else:x,y=w.split(',');o.append(T(q,float(x),float(y)))
    return o
def curve(p,closed):
    """smooth path through the points"""
    n=len(p);g=(lambda i:p[i%n]) if closed else (lambda i:p[max(0,min(n-1,i))]);d=f'M{f(p[0][0])} {f(p[0][1])}'
    for i in range(n if closed else n-1):
        a,b,c,e=g(i-1),g(i),g(i+1),g(i+2);k=.15
        d+=f'C{f(b[0]+(c[0]-a[0])*k)} {f(b[1]+(c[1]-a[1])*k)} {f(c[0]-(e[0]-b[0])*k)} {f(c[1]-(e[1]-b[1])*k)} {f(c[0])} {f(c[1])}'
    return d+('Z' if closed else '')
def plate_(t,fill,s=.75):return P(curve(pts(t),True),fill,s)
def lever(t,w,c='#c5c9ce'):
    d=curve(pts(t),False);return P(d,'none',w+1,INK,'stroke-linecap="round"')+P(d,'none',w,c,'stroke-linecap="round"')
def at(q,x,y):return dict(zip('xy',T(q,x,y)))
def scr(q,x,y,r,a=40,c='#2b4c9b'):X,Y=T(q,x,y);dx,dy=r*.8*cos(D(a)),r*.8*sin(D(a));return C(r,c,.6,x=X,y=Y)+P(f'M{f(X-dx)} {f(Y-dy)}L{f(X+dx)} {f(Y+dy)}','none',.6,'#dfe4ee')
def ruby(q,x,y,r=1.6):z=at(q,x,y);return C(r+1.5,'#dcb67c',.6,**z)+C(r,'#b0225a',.5,**z)
def wheel(q,x,y,r,n,spokes=4,rim=2,a0=0,fill='#dcb258'):
    """toothed gold wheel with open spokes"""
    X,Y=T(q,x,y);o=gear(X,Y,r,n*3//5,fill,s=.6)+C(r-rim,'#b9b3a2',.6,x=X,y=Y)
    for i in range(spokes):
        a=a0+360/spokes*i;o+=P(f'M{f(X)} {f(Y)}L{f(X+(r-rim)*sin(D(a)))} {f(Y-(r-rim)*cos(D(a)))}','none',1.5,fill)
    return o+C(2,fill,.5,x=X,y=Y)
BASE,PL,PL2,ST_,DK,GT='#c0baa9','#e6e2d5','#d8d3c4','#c5c9ce','#25272d','#c08f35'
def art():
    o=C(54.2,'#8f949a',1.2)+'<clipPath id="mv"><circle cx="100" cy="140" r="53.2"/></clipPath><g clip-path="url(#mv)">'+C(53.6,BASE,0)
    # polished rings on the base plate (the real pattern is much finer)
    d=''
    for q,x,y in(('A',470,180),('A',420,130),('A',600,370),('A',700,410),('A',790,450),('B',300,120),('B',420,140),('B',720,330),('B',740,470),('B',720,600),('C',640,470),('C',700,440),('C',240,420),('C',560,60)):
        X,Y=T(q,x,y);d+=f'M{f(X-3.2)} {f(Y+1.4)}A3.6 3.6 0 0 1 {f(X+3.2)} {f(Y+1.4)}'
    o+=P(d,'none',.7,'#a9a390')
    # balance wheel at the upper right, on its round sunk plate
    X,Y=T('B',360,535);o+=C(20.6,PL2,.6,x=X,y=Y)+C(16,PL,.6,x=X,y=Y)
    o+=scr('B',545,465,2.1,75)+scr('B',255,690,2.1,40)
    o+=P(f'M{f(X-1)} {f(Y+5)}L{f(X+7)} {f(Y+16.5)}L{f(X+11)} {f(Y+14.4)}L{f(X+2.2)} {f(Y+4)}Z','#d9b468',.6)
    o+=C(18.2,'none',2.6,INK,x=X,y=Y)+C(18.2,'none',1.3,'#d9b04a',x=X,y=Y)
    for a in(-18,2,32,47,62,88,104,141,170,190,226,268,284):o+=C(.9,'#e3bd5c',.4,x=X+20*sin(D(a)),y=Y-20*cos(D(a)))
    # gold wheels of the going train and the stopwatch
    o+=wheel('B',290,905,11.6,46,4,1.8,8)                                         # wheel that cuts across the balance rim
    o+=wheel('A',885,895,13.6,54,4,1.7,30)                                        # centre stopwatch wheel
    o+=C(9.6,'#e2bb62',.6,**at('A',885,895))
    o+=wheel('C',470,215,7.6,34,0,1.6)                                            # jumping minute counter
    # right side: bright plate with the train jewels, black steel part, plate below it
    o+=plate_('B 60,745 150,812 270,862 420,872 530,828 620,822 700,775 800,706 880,730 990,800 990,920 E 990,60 680,84 600,160 520,62 420,46 330,92 270,165 185,168 172,60 B 175,900 100,820',PL)
    o+=P(curve(pts('B 440,866 530,830 640,826 676,870 684,915 E 678,46 604,146 540,70 440,30'),True),DK,.6)+ruby('B',555,895,1.8)+C(1.7,'#8d2a5e',.6,**at('B',282,912))
    o+=plate_('E 690,92 990,96 990,300 900,420 775,470 640,464 520,432 430,372 420,300 540,220 690,230 725,130',PL)
    # wheels that link the going train with the stopwatch
    o+=wheel('E',440,210,10.2,42,4,1.8,0)+wheel('E',165,305,8.2,36,4,1.6,45)
    # round disc with black clamp at the right
    o+=C(7.8,PL2,.9,**at('E',545,345))+plate_('E 575,190 640,170 690,118 722,114 716,200 664,268 622,236',DK,.5)
    o+=plate_('E 440,270 510,265 640,288 640,312 600,315 585,340 600,368 640,366 640,386 520,372 455,325',DK,.5)
    o+=scr('E',665,205,1.9,-25,ST_)+scr('E',505,325,2.3,60,ST_)+scr('E',615,338,1.6,0,'#50545c')
    o+=C(6.6,ST_,.7,**at('E',440,210))+C(4.9,DK,.5,**at('E',440,210))+ruby('E',440,210)
    # dark steel under the column wheel and along the rim at the bottom
    o+=lever('C 160,440 260,600 430,745 600,830 780,868 920,872 E 200,868 420,800 600,690 740,500',4.6,'#a9adb2')
    o+=lever('C 118,392 210,512 330,622 450,712 600,778 760,806 910,810 E 120,802 252,770',3.4)
    # steel bridge from the column wheel up to the wheel jewel, and its hook
    o+=lever('E 60,400 130,350 190,300 270,352 380,415 465,485 505,560 490,640 420,672 330,655 215,672',2.5)
    o+=C(4.8,ST_,.7,**at('E',165,305))+ruby('E',165,305)
    for x,y,a in((178,238,90),(100,332,90),(222,352,60)):o+=scr('E',x,y,1.3,a)
    o+=scr('E',362,430,1.7,75,ST_)+scr('E',318,600,2.6,-30,'#4a4d56')+scr('E',378,525,1.7,60,'#4a4d56')+scr('E',448,600,1.6,60,'#4a4d56')+scr('E',550,510,1.6,70,'#4a4d56')+scr('E',640,510,2,60,'#4a4d56')
    o+=lever('E 375,775 470,745 590,690 690,600',1.6)
    # levers between the pushers and the column wheel
    o+=lever('A 560,745 620,850 700,935 C 690,60 640,190 612,330 560,440 505,500',1.8)
    o+=lever('C 610,300 575,430 620,545 700,585 790,570 850,500 885,486',2)
    o+=lever('C 310,362 390,410 440,480 495,540 515,640 590,715 700,748 800,732',2.3)+C(3,ST_,.7,**at('C',805,732))+C(1.4,DK,.4,**at('C',805,732))
    o+=plate_('C 640,262 700,216 790,218 862,262 870,330 830,372 790,350 740,300 700,290 640,340 612,360',DK,.5)+C(2.4,'#c98f68',.7,**at('C',843,330))+C(1,DK,0,**at('C',843,330))
    # column wheel, dark, with its ratchet teeth, below the centre
    X,Y=T('E',80,597);o+=gear(X,Y,7.6,18,'#aeb3b9',s=.6)+C(7,DK,.7,x=X,y=Y)
    for i in range(9):
        a,b=40*i+4,40*i+24;p=lambda r,t:f'{f(X+r*sin(D(t)))} {f(Y-r*cos(D(t)))}'
        o+=P(f'M{p(6.4,a)}L{p(6.4,b)}L{p(4.7,b)}L{p(4.7,a)}Z','#8b9097',.4)
    o+=C(3.5,ST_,.6,x=X,y=Y)+P(f'M{f(X-3)} {f(Y+1)}L{f(X+3)} {f(Y-1)}','none',.9)
    # long bent spring at the left edge, small jewelled plate, black blade spring
    o+=lever('A 238,408 160,470 96,590 100,660 158,730 168,820 130,890 C 70,60 52,140 90,265',2)
    o+=plate_('C 62,322 108,270 180,264 262,298 256,350 200,376 92,366',PL)+C(1.4,'#8d2a5e',.6,**at('C',110,322))+scr('C',222,320,1.6,60)
    o+=C(4.2,DK,.6,**at('C',190,128))+C(2.6,ST_,.5,**at('C',190,128))+C(1.2,'#50545c',.4,**at('C',190,128))
    # small copper-coloured wheel and steel finger at the upper left
    o+=C(4.5,'#c79a6c',.6,**at('A',355,455))+lever('A 355,455 330,520 335,610',2.2)+C(1.7,ST_,.5,**at('A',355,455))
    o+=scr('A',260,365,2.3,60,'#30343d')+scr('A',222,670,2.2,75,'#30343d')+scr('A',55,780,3.1,30,'#30343d')+C(1.4,DK,.5,**at('A',238,432))
    o+=scr('C',340,445,2.7,65,'#30343d')+scr('C',505,455,2.3,50,'#50545c')+scr('B',850,895,3.2,-30,'#30343d')
    # bridge at the left with two jewels in gold settings, each held by three blue screws
    o+=plate_('A 262,715 290,650 345,618 410,614 462,642 488,700 490,790 498,905 C 485,60 545,150 572,210 565,270 515,302 430,300 345,268 312,205 255,170 288,60 A 300,850 272,775',PL)
    o+=ruby('A',372,730)+ruby('C',467,215)
    for q,x,y,a in(('A',374,656,-30),('A',314,764,-50),('A',436,764,60),('A',435,886,-40),('C',467,143,-20),('C',406,250,70),('C',531,250,50)):o+=scr(q,x,y,1.35,a)
    o+=P(curve(pts('A 325,820 312,910 C 310,40 305,108'),False)+curve(pts('A 380,810 372,900 C 350,60 325,160'),False),'none',1.5,GT,'stroke-linecap="round"')
    o+=scr('C',260,232,2.2,50,ST_)+plate_('C 130,266 200,206 250,184 235,250 270,285 320,260 330,296 270,300 200,272',DK,.4)+scr('C',260,232,2.1,50,ST_)
    o+=P(curve(pts('C 312,280 400,400 520,535 680,695'),False),'none',1.7,DK,'stroke-linecap="round"')+C(1.5,DK,0,**at('C',720,695))
    # long bridge from the upper left to the centre, with gold lettering drawn as bars
    o+=plate_('A 292,320 306,262 360,236 418,258 455,305 520,388 640,462 760,516 862,562 895,640 C 1010,-150 1000,20 985,90 890,146 830,60 790,-30 A 755,790 690,690 600,618 500,572 424,540 420,470 440,400 400,372 335,372',PL)
    o+=P(curve(pts('A 450,508 560,545 660,605 760,700 830,830'),False),'none',2.2,GT,'stroke-linecap="round"')+P(curve(pts('A 545,480 660,540 760,610 805,680'),False),'none',1.3,GT,'stroke-linecap="round"')
    o+=scr('A',365,305,2.9,80)+scr('A',490,435,1.6,-50)+scr('A',865,706,1.6,-20)
    o+=ruby('A',885,895,1.8)+scr('A',825,880,1.3,40)+scr('A',948,880,1.3,40)+scr('A',887,985,1.3,10)
    # blue screws and gold lettering of the plates at the right
    o+=scr('B',768,820,2.7,80)+scr('E',805,163,2.8,70)+scr('E',720,345,2.4,0)
    X,Y=T('E',720,345);o+=P(f'M{f(X-3)} {f(Y-4.6)}A5.500 5.500 0 1 1 {f(X-3)} {f(Y+4.6)}','none',1.4,GT,'stroke-linecap="round"')
    # hand-engraved balance cock, over the balance: scrolls, flower round the blue screw, black regulator spring
    o+=plate_('A 502,146 580,102 700,58 830,28 930,18 B 60,55 110,118 182,208 262,312 330,362 420,440 470,520 440,610 350,636 270,590 240,548 205,545 130,475 55,412 A 905,416 800,362 700,328 600,288 540,222','#d9d7d0',.8)
    X,Y=T('A',805,205)
    o+=C(7.6,'none',1.1,DK,x=X,y=Y)+P(curve(pts('A 900,95 B 60,105 120,200 180,310 220,356 262,352'),False)+curve(pts('A 700,285 800,352 905,388 B 60,390 130,430 200,500'),False),'none',1.3,DK,'stroke-linecap="round"')
    p='';
    for i in range(8):a=45*i;p+=('M' if i==0 else '')+(f'{f(X+4.3*sin(D(a)))} {f(Y-4.3*cos(D(a)))}' if i==0 else '')+f'Q{f(X+7.2*sin(D(a+22.5)))} {f(Y-7.2*cos(D(a+22.5)))} {f(X+4.3*sin(D(a+45)))} {f(Y-4.3*cos(D(a+45)))}'
    o+=P(p+'Z','#eceae3',.5,'#7e7b72')+C(3.9,'none',.5,'#7e7b72',x=X,y=Y)+scr('A',805,205,2.9,-55)
    # engraved scrolls: open spirals on the wide end, a few fine lines along the arm
    s=''
    for q,x,y,r,g,a0 in(('A',610,190,4.6,1,0),('A',690,130,2.4,-1,40),('A',655,275,2,-1,200)):
        x,y=T(q,x,y);s+='M'+'L'.join(f'{f(x+r*t/14*sin(D(a0+g*48*t)))} {f(y-r*t/14*cos(D(a0+g*48*t)))}' for t in range(1,15))
    s+=curve(pts('B 90,205 150,270 215,330 280,378'),False)+curve(pts('B 60,235 125,300 190,355 250,405'),False)
    o+=P(s,'none',.6,'#7e7b72','stroke-linecap="round"')
    X,Y=T('B',360,535);o+=P(curve(pts('B 150,340 215,405 285,470'),False),'none',2.2,DK)+P(curve(pts('B 62,268 100,295 150,338'),False),'none',2,'#f0efeb','stroke-linecap="round"')
    o+=plate_('B 340,370 395,365 415,385 440,355 490,365 482,410 455,440 430,470 350,430',DK,.4)+scr('B',374,390,1.2,70,ST_)+scr('B',462,400,1.4,60,ST_)
    o+=P(curve(pts('B 455,550 550,575'),False),'none',1.9,DK)
    o+=C(6,DK,.5,x=X,y=Y)+C(5.2,'#dfe2e4',.4,x=X,y=Y)+C(3.2,'#dcb258',.4,x=X,y=Y)+C(2.2,'#a1238a',.4,x=X,y=Y)
    # the outline colour and round joins are set once on the group, to keep the file small
    o=o.replace(' stroke-linejoin="round" ',' ').replace(' stroke-width="0.6"','').replace(' />','/>').replace('fill="none" stroke="#dfe4ee"','stroke="#dfe4ee"').replace(f' stroke="{INK}"','').replace('\n','').replace('<g clip-path=',f'<g stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" clip-path=',1)
    return o+'</g>'+C(53.6,'none',1,x=100,y=140)
