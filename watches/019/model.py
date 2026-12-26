# Zenith A384 Revival. 150 units = 37 mm, so 1 mm = 4.05 units. Thickness 13 mm = 53 units.
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,os.path.dirname(H_)]
from kit import *
from extra import *
M,ML,MD='#c6c8c9','#e9eaeb','#93979a'
F=Front('019/front.svg');a_,b_=edge(F,[43]),edge(F,[15]);w=lambda y:a_(y) if y<71 else b_(y)
top=line((0,38),(72,38),(75,36.5),(95,20));low=curve_((0,11),(50,11),(72,9),(95,5))
parts=[
 body(circle(71),[(-14,0),(-12.5,1.5),(-5,3),(-1,8.5),(0,11)],ML,bottom=ML),                             # round back, sticks out below the case
 hull(w,95,[(-2,95,low),(0,95,lambda y:low(y)+2),(0,95,lambda y:top(y)-5.5),(-4.5,94.5,top)],[M,M,ML],M,n=60),
 *[drape(F,q,lambda x,y:top(y)+.1,(0,v*85,20),views=TURN+(n,),bias=10) for v,q,n in((-1,[29,30,31],'top'),(1,[12,13,14],'bottom'))],     # end link
 body(circle(66),[(0,37),(-.5,40),(-2.7,41)],MD,cap=ML,layer=1),
 body(circle(62.5),[(0,41),(0,46.5),(-2,49.8),(-9,52),(-24,52.8)],'#dfe9ef',s=1.2,layer=1,views=EDGE,bias=5),
 art(F,[46],41),art(F,(47,129),39.5,1),
 rod(90,70,78,6,22,MD,MD),rod(90,75.5,86.5,12.5,22,M,ML,ridges=26,cap_ring=.72),
 *[q for a in(62.5,117.5) for q in(rod(a,80,84,4.4,22,MD,MD),rod(a,83,92,7.4,22,M,ML,cap_ring=.8))],
]
cu=[(91,20),(96,18),(104,14),(112,8.5),(124,-1.5),(140,-19)]
B=lambda p:Band(cu,lambda y:37 if y<126 else 35.5,11,'#ffffff',M,None,F,p,close=False)
a,b=B((17,28)),B((0,11));parts+=[a.parts()[0],b.parts()[1]]+joints(a,[96,],2.4)
if __name__=='__main__':sheet(19,parts)
