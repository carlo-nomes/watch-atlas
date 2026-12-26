# Cartier Tank Louis Cartier. Case 112 units = 23.5 mm, so 1 mm = 4.8 units. 5.3 mm = 25 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'001'))
from parts import *
F=Front('003/front.svg');G,GL_,GD='#dcbb62','#f1dc97','#b38b36'
def rr(x0,x1,h,r,n=6):
    o=[]
    for cx,cy,a in((x1-r,-h+r,0),(x1-r,h-r,90),(x0+r,h-r,180),(x0+r,-h+r,270)):o+=[(cx+r*sin(D(a+90*i/n)),cy-r*cos(D(a+90*i/n))) for i in range(n+1)]
    return o
def bar(v):  # one of the two rounded side bars
    P=lambda d:[(v*x,y) for x,y in rr(43+d,56-d,72-d,6-d*.6)]
    def ex(V):
        o=''
        for y in(-65,65):o+=spot((v*56,y,7.5),2.9,v,V,35 if y<0 else 120,G)
        if V.v[2]>.01:o+=path(pd([V.pr(v*49.5,-68,24.6),V.pr(v*49.5,68,24.6)],False),s=2.2,c=GL_)
        elif abs(V.v[0])>.5:o+=path(pd([V.pr(v*56,-69,21.5),V.pr(v*56,69,21.5)],False),s=1.6,c=GL_)
        return o
    q=solid([(P(0),1.5),(P(0),18.5),(P(.9),21.3),(P(2.6),23.4),(P(4.6),24.6)],G,G,1.7,extra=ex,at=(v*49.5,0,12));q.g=[(q.g[0][0]+q.g[1][0],G,1.7),q.g[2]];return q
B=[(-56,-56),(56,-56),(56,56),(-56,56)];M=[(-44,-56),(44,-56),(44,56),(-44,56)]
n=len(F.kids);dial=flat(F,(14,n-1),20);dial.layer=0;dial.bias=-2
strips=flat(F,(5,7),19.4);strips.layer=0;strips.bias=-3
parts=[solid([(B,0),(B,2)],GD,None,.9,bias=-12),solid([(M,2),(M,19.4)],G,G,1.6,bias=-6),
 bar(1),bar(-1),strips,dial,
 solid([([(-42,-48),(42,-48),(42,48),(-42,48)],20),([(-40.5,-46.5),(40.5,-46.5),(40.5,46.5),(-40.5,46.5)],25.3)],GL,GL,1.1,views=SIDES,bias=-3),
 turned_part(90,[(54,5),(56,8.8),(58.5,10.6),(63,10.6),(66,8.8),(68,6.6)],12.5,G,G,ridges=16,rr=(57.5,64.5,10.6),bias=8),
 turned_part(90,[(67.5,5.6),(71,5.2),(74,3.6),(75.6,1.6),(76.1,.4)],12.5,'#1f2c5c','#1f2c5c',bias=20,s=1.3)]
curve=smooth([(54,15.5),(64,14.5),(74,11.8),(84,7),(94,.5),(105,-9),(115,-19.5),(126,-32)])
b=Bracelet(curve,plin([(54,41.5),(72,41.5),(144,38)]),9,'#4a3413',G,None,F,[0,1],joints=(66,78,90,102,113),jc='#6d4f17')
def link(p,w):   # one link as a small block with cut corners, which keeps the file small
    X=[q[0] for q in p];Y=[q[1] for q in p];a,b_,c,d=min(X),max(X),min(Y),max(Y);k=1.5 if b_-a>3 else .6
    return [(a+k,c),(b_-k,c),(b_,c+k),(b_,d-k),(b_-k,d),(a+k,d),(a,d-k),(a,c+k)]
b.sh=[(link(p,w) if c and len(p)>9 and max(q[0] for q in p)-min(q[0] for q in p)<12 else p,c,fl,st,w) for p,c,fl,st,w in b.sh]
b.sh=[q for q in b.sh if max(p[0] for p in q[0])-min(p[0] for p in q[0])<12]
parts+=b.parts()
if __name__=='__main__':
    a=P('M44 85H156V195H112.5V198.5H87.5V195H44Z',G,1.8)+P('M46 90H154M46 190H154','none',.7,GD)
    for x,y,t in((52.5,92.5,60),(147.5,92.5,60),(52.5,187.5,70),(147.5,187.5,60)):a+=screw(x,y,3.2,t,GL_,.9)
    a+=P('M82 111H118','none',3.6,GD,'stroke-linecap="round"')+P('M91 160H109','none',2.8,GD,'stroke-linecap="round"')+P('M96 168.5H104','none',2.4,GD,'stroke-linecap="round"')
    back(3,'0-4 8 11',a);sheet(3,parts)
