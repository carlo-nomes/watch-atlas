# Outlines of the Crash London, traced from the auction photo. Strap axis at x=0; units centred like the model.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'031'))
from extra import *
Q=lambda P:[((x-495)*.303,(y-445)*.303) for x,y in P]            # photo points
Z=lambda P:[(.1525*x-68.2,.1525*y-103) for x,y in P]              # points of the enlarged photo
def closed(P,n=5):
    m=len(P);o=[]
    for i in range(m):
        a,b,c,d=P[i-1],P[i],P[(i+1)%m],P[(i+2)%m]
        for k in range(n):
            t=k/n;o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
    return o
CASE=closed(Q([(497,118),(530,130),(560,155),(595,195),(622,240),(638,290),(645,345),(645,400),(638,450),(627,500),(623,540),(630,590),(641,640),(641,690),(632,742),(612,772),(590,770),(540,748),(480,718),(420,680),(370,635),(325,580),(298,530),(286,480),(287,430),(298,380),(320,330),(345,285),(362,235),(385,190),(420,155),(460,128)]))
OPEN=closed(Q([(487,166),(515,180),(545,215),(570,255),(588,300),(597,350),(598,400),(592,450),(578,490),(569,520),(572,560),(584,610),(592,660),(591,704),(581,722),(560,721),(510,700),(450,665),(400,625),(365,580),(342,535),(334,490),(336,440),(345,390),(358,340),(370,290),(390,240),(430,195),(465,171)]))
LENS=Z([(380,402)])+smooth(Z([(380,402),(430,435),(470,490),(498,560),(505,640),(495,710),(465,790),(418,865)]),4)[1:]+smooth(Z([(418,865),(370,840),(330,795),(300,730),(287,660),(292,590),(310,520),(340,455),(380,402)]),4)[1:-1]
S=[ # strokes of the numerals: outer end, width, inner end, width
 (418,166,22,432,390,14),(442,183,6,400,388,6),(468,205,18,432,404,14),(494,235,21,452,435,16),
 (555,325,20,490,505,14),
 (588,480,15,512,555,9),(599,515,18,514,582,12),
 (605,619,15,512,619,9),(602,650,15,512,645,10),(598,682,17,511,669,11),
 (588,742,11,503,706,7),(573,790,20,500,735,13),(554,888,6,502,745,5),
 (590,1138,18,472,822,10),(515,1145,7,472,830,6),
 (357,1048,24,358,842,12),(383,1070,9,374,862,6),(460,1118,28,380,862,12),
 (285,975,17,314,800,11),(248,912,15,306,778,8),(224,870,14,300,762,7),
 (202,818,14,287,732,8),(194,756,13,284,708,8),(190,724,13,284,688,9),(188,690,13,284,664,9),
 (194,625,15,286,618,9),(204,545,20,290,590,13),(198,592,6,298,548,6),
 (232,470,25,310,508,16),(256,402,7,298,538,6),
 (342,235,23,357,406,14),(297,322,22,341,415,15),(340,318,6,316,446,6)]
def stroke(x1,y1,w1,x2,y2,w2):
    l=hypot(x2-x1,y2-y1);nx,ny=-(y2-y1)/l,(x2-x1)/l
    return Z([(x1+nx*w1/2,y1+ny*w1/2),(x1-nx*w1/2,y1-ny*w1/2),(x2-nx*w2/2,y2-ny*w2/2),(x2+nx*w2/2,y2+ny*w2/2)])
def hand(a,b,w):
    (x,y),(u,v)=Z([a])[0],Z([b])[0];l=hypot(u-x,v-y);dx,dy=(u-x)/l,(v-y)/l;p=lambda t,q:(x+dx*t-dy*q,y+dy*t+dx*q)
    return [p(-1,-1.1),p(l*.72,-w),p(l+1,0),p(l*.72,w),p(-1,1.1)]
CY=-6.8
if __name__=='__main__':
    G,GD,GL,LE,BL='#dcb05c','#b5853a','#f0cf85','#6d3f26','#27488f'
    sh=lambda P:[(x+100,y+140) for x,y in P];K=[]
    for v in(-1,1):
        a,b=140+v*40,140+v*143
        K.append(poly([(70,a),(130,a),(130,b),(70,b)],LE,2))
        K.append(f'<path d="M74.5 {a}V{b}M125.5 {a}V{b}" fill="none" stroke="#c79a6d" stroke-width=".9" stroke-dasharray="3 1.8"/>')
    K.append(f'<rect x="144" y="{f(140+CY-4)}" width="6" height="8" fill="{GD}" stroke="{INK}" stroke-width="1.2"/>')
    K.append(poly(sh([(49,CY-5),(51.5,CY-9.5),(55,CY-9.5),(57,CY-6.5),(57,CY+6.5),(55,CY+9.5),(51.5,CY+9.5),(49,CY+5)]),G,1.6))
    K.append('<g>'+''.join(C_(1.15,GL,.5,152.9,140+CY+k*3.1,GD) for k in(-2.6,-1.6,-.55,.55,1.6,2.6))+'</g>')
    K.append(f'<path d="M157 {f(140+CY-6)}Q168.5 {f(140+CY)} 157 {f(140+CY+6)}Z" fill="#2b4c9b" stroke="{INK}" stroke-width="1.2"/>')
    K.append(poly(sh(CASE),G,2.2))
    K.append(f'<path d="{pd(sh(grow(CASE,-3.4)),False)}" fill="none" stroke="{GL}" stroke-width="2"/>')
    K.append(poly(sh(grow(OPEN,1.4)),GD,1))
    K.append(poly(sh(OPEN),'#f5f0e2',1.2))
    K.append('<g>'+''.join(poly(sh(stroke(*q)),INK,0) for q in S)+'</g>')
    ser=lambda x,y,u,v,w:(lambda l:Z([(x-(v-y)/l*(w/2+5),y+(u-x)/l*(w/2+5)),(x+(v-y)/l*(w/2+5),y-(u-x)/l*(w/2+5))]))(hypot(u-x,v-y))
    K.append('<g>'+''.join(path(pd(sh(ser(a,b,c,d,w)),False),s=.65)+path(pd(sh(ser(c,d,a,b,q)),False),s=.55) for a,b,w,c,d,q in S)+'</g>')
    K.append(poly(sh(LENS),'none',.9))
    K.append('<g>'+bar(*sh(Z([(404,474)]))[0],13,1.9,'#636360',52)+bar(*sh(Z([(381,785)]))[0],15,1.9,'#636360',49)+'</g>')
    c=(380,637);K.append(poly(sh(hand(c,(300,550),1.6)),BL,.7));K.append(poly(sh(hand(c,(516,514),1.6)),BL,.7))
    x,y=sh(Z([c]))[0];K.append(C_(4.6,BL,.9,x,y));K.append(C_(1.1,'#8f9dc0',0,x,y))
    open(os.path.join(HERE,'033/front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" stroke-linejoin="round">'+'\n'.join(K)+'</svg>')
