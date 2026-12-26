# Outlines of the Serpenti Tubogas, measured on the dealer photo. The head sits right of the middle (axis x=26), the second turn of the coil left of it.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'031'))
from extra import *
AX=26;Y=lambda py:(py-441)*.29
def sym(T,n=6,flat_end=False):
    R=smooth([(w*.29,Y(p)) for p,w in T],n)
    return [(AX+x,y) for x,y in R]+[(AX-x,y) for x,y in R[::-1] if x>.05]
HEAD=sym([(193,0),(196,24),(203,48),(222,76),(245,97),(275,115),(310,131),(345,144),(380,154),(440,165),(490,168),(530,165),(565,155),(600,140),(625,127),(650,117),(690,111)])
DIAL=sym([(235,0),(237,17),(243,32),(262,53),(300,76),(350,97),(400,111),(450,119),(500,120),(530,115),(555,102),(575,78),(585,52),(590,26),(592,0)])
BEZ=sym([(193,0),(196,24),(203,48),(222,76),(245,97),(275,115),(310,131),(345,144),(380,154),(440,165),(490,168),(530,163),(565,148),(595,122),(615,90),(628,50),(632,0)])
CY=Y(425);X0=AX+48
coil=lambda y:-40-.105*y            # middle of the second turn at height y
CH=18.5                               # half width of the coil
NECK=Y(690)
bandhalf=lambda d:32-max(0,d-NECK)*.03
PITCH=9.2
if __name__=='__main__':
    M,ML,MD,LN='#c2c5c9','#e2e4e7','#8b9097','#565a61'
    sh=lambda P:[(x+100,y+140) for x,y in P];K=[]
    def rib(P,Q): # one rib between two lines of the coil: polished tile with a dark gap
        a,b=P;c,d=Q;m=lambda p,q,t:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
        return poly(sh([a,b,d,c]),M,1.2)+poly(sh([m(a,c,.16),m(b,d,.16),m(b,d,.5),m(a,c,.5)]),ML,0)
    o='';y=-150
    while y<150:
        e=lambda y,h:(coil(y)+h*CH,y+h*2.2);o+=rib((e(y,-1),e(y,1)),(e(y+PITCH,-1),e(y+PITCH,1)));y+=PITCH
    o+=path(pd(sh([(coil(q)-CH,q) for q in(-150,150)]),False),s=2)+path(pd(sh([(coil(q)+CH,q) for q in(-150,150)]),False),s=2);K.append(f'<g>{o}</g>')
    o='';y=NECK
    while y<146:
        e=lambda y,h:(AX+h*bandhalf(y),y);o+=rib((e(y,-1),e(y,1)),(e(y+PITCH,-1),e(y+PITCH,1)));y+=PITCH
    o+=path(pd(sh([(AX-bandhalf(q),q) for q in(NECK,146)]),False),s=2)+path(pd(sh([(AX+bandhalf(q),q) for q in(NECK,146)]),False),s=2);K.append(f'<g>{o}</g>')
    K.append(poly(sh([(X0-4,CY-5),(X0+3,CY-7.5),(X0+9,CY-6.5),(X0+9,CY+6.5),(X0+3,CY+7.5),(X0-4,CY+5)]),M,1.6))
    K.append(f'<path d="M{f(X0+99)} {f(CY+137.5)}H{f(X0+109)}M{f(X0+99)} {f(CY+142.5)}H{f(X0+109)}" stroke="{LN}" stroke-width=".9" fill="none"/>')
    K.append(f'<path d="M{f(X0+109)} {f(CY+135)}Q{f(X0+117.5)} {f(CY+140)} {f(X0+109)} {f(CY+145)}Z" fill="#d8397a" stroke="{INK}" stroke-width="1.2"/>')
    K.append(poly(sh(HEAD),M,2.2))
    K.append(path(pd(sh([(AX-31,NECK-7),(AX-16,NECK-5),(AX+16,NECK-5),(AX+31,NECK-7)]),False),s=1,c=LN))
    K.append(poly(sh(BEZ),'none',1.1,LN))
    K.append(f'<path d="{pd(sh(grow(BEZ,-3.6)),True)}" fill="none" stroke="{ML}" stroke-width="3"/>')
    K.append(poly(sh(grow(DIAL,1.8)),MD,1.2))
    K.append(poly(sh(DIAL),'#1d1e23',1))
    c=(AX,-2.3);g=Polygon(DIAL);R=''
    for i in range(60):
        a=2*pi*i/60;q=LineString([c,(c[0]+90*sin(a),c[1]-90*cos(a))]).intersection(g);e=q.coords[-1];R+=f'M{f(c[0]+100+7*sin(a))} {f(c[1]+140-7*cos(a))}L{f(e[0]+100)} {f(e[1]+140)}'
    K.append(f'<path d="{R}" stroke="#3a3b42" stroke-width=".7" fill="none"/>')
    gi=Polygon(grow(DIAL,-2.6));o=''
    for h in(1,2,3,4,5,7,8,9,10,11):
        a=h*pi/6
        if h in(1,11):a=(.62 if h==1 else 2*pi-.62)
        e=LineString([c,(c[0]+90*sin(a),c[1]-90*cos(a))]).intersection(gi).coords[-1];l=hypot(e[0]-c[0],e[1]-c[1]);L=13.5 if h in(2,3,4,8,9,10) else 15
        p=lambda r,w:(c[0]+sin(a)*r-cos(a)*w,c[1]-cos(a)*r-sin(a)*w);o+=poly(sh([p(l,-1.35),p(l,1.35),p(l-L,.75),p(l-L,-.75)]),'#d9dcdf',.5)
    K.append(f'<g>{o}</g>')
    T,B=Y(247),Y(326);t,b=Y(510),Y(585);r=lambda x1,w1,y1,x2,w2,y2:poly(sh([(AX+x1-w1/2,y1),(AX+x1+w1/2,y1),(AX+x2+w2/2,y2),(AX+x2-w2/2,y2)]),'#d9dcdf',.5)
    K.append('<g>'+r(-6.2,3.6,T+3,-8,3,B)+r(-8.8,1.1,T+4,-4.6,1.1,B-1)+r(.6,3.6,T,.4,2.4,B-2)+r(5.4,3.6,T+1,6.4,2.4,B)+'</g>')
    K.append('<g>'+r(-3.6,3,t,-5.6,4,b)+r(-7.4,1.1,t,-5,1.4,b)+r(4,2.6,t,5.2,4,b)+'</g>')
    K.append(bar(100+AX,140+Y(382),28,2.2,'#9ea0a3'))
    def hand(a,l,w):
        p=lambda r,q:(c[0]+sin(a)*r-cos(a)*q,c[1]-cos(a)*r-sin(a)*q);return poly(sh([p(-4,-.9),p(l*.5,-w),p(l,0),p(l*.5,w),p(-4,.9)]),'#e2e4e7',.8)
    K.append(hand(radians(-60),17,1.9));K.append(hand(radians(56),25,1.7));K.append(C_(3,'#e2e4e7',.9,100+c[0],140+c[1]))
    open(os.path.join(HERE,'040/front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" stroke-linejoin="round">'+'\n'.join(K)+'</svg>')
