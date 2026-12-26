# Cartier Tank Louis Cartier large model WGTA0011. Case 25.5 mm = 110 units, so 1 mm = 4.31 units. 6.6 mm thick = 28.4 units.
# The front comes from draw.py. Back and side after the straight official pictures of the same reference: flat back plate held by eight screws.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
G,GL_,GD,BLU='#e2b091','#f4d6c0','#c08a6a','#2b4fa0';S,SE,LIN_='#4d3d37','#332723','#a59c94'
F=Front('105/front.svg');N=len(F.kids)-1
def rr(x0,x1,h,r,n=6):
    o=[]
    for cx,cy,a in((x1-r,-h+r,0),(x1-r,h-r,90),(x0+r,h-r,180),(x0+r,-h+r,270)):o+=[(cx+r*sin(D(a+90*i/n)),cy-r*cos(D(a+90*i/n))) for i in range(n+1)]
    return o
def sidebar(v):  # one of the two rounded side bars, with two screw heads on its outer side
    P=lambda d:[(v*x,y) for x,y in rr(42.4+d,55-d,73.4-d,6-d)]
    def ex(V):
        o=''
        for y in(-37,37):o+=spot((v*55,y,15.5),2.4,v,V,35 if y<0 else 120,G)
        if V.v[2]>.01:o+=path(pd([V.pr(v*48.6,-70,27),V.pr(v*48.6,70,27)],False),s=2.2,c=GL_)
        elif abs(V.v[0])>.5:o+=path(pd([V.pr(v*55,-70,23),V.pr(v*55,70,23)],False),s=1.6,c=GL_)
        return o
    q=solid([(P(0),6),(P(0),21.5),(P(.9),24.4),(P(2.6),26.3),(P(4.6),27)],G,G,1.7,extra=ex,at=(v*48.7,0,16));q.g=[(q.g[0][0]+q.g[1][0],G,1.7),q.g[2]];return q
R_=lambda w,h:[(-w,-h),(w,-h),(w,h),(-w,h)]
dial_=flat(F,(14,N),23.2);dial_.layer=0;dial_.bias=-2
strips=flat(F,(5,7),23.6);strips.layer=0;strips.bias=-3
parts=[solid([(R_(51.9,56),0),(R_(51.9,56),6)],GD,None,.9,bias=-12),                      # flat back plate
 solid([(R_(42.4,56),6),(R_(42.4,56),23.6)],G,G,1.6,bias=-6),                             # middle of the case with the two cross rails
 sidebar(1),sidebar(-1),strips,dial_,
 solid([(R_(40.3,48.5),23.6),(R_(38.8,47),28.4)],GL,GL,1.1,views=SIDES,bias=-3),          # glass, a little higher than the rails
 turned_part(90,[(53,5),(54,8.8),(55,9.6),(59.6,9.6),(60.6,8.4)],16,G,G,ridges=18,rr=(54.2,60,9.6),bias=8),
 turned_part(90,[(60.6,8.4),(66.2,5.8)],16,GL_,GL_,bias=14),
 turned_part(90,[(66.2,5.4),(70,4.4),(72.6,2.6),(73.9,.4)],16,BLU,BLU,bias=20,s=1.3)]
curve=smooth([(56,15.5),(66,14.8),(75,12.2),(85,7.2),(95,.5),(106,-9),(116,-19.5),(127,-32),(143,-52)])
hw=plin([(56,41.7),(143,39.4)])
parts+=Band(curve,hw,9.5,S,SE,LIN_,F,[0,1]).parts()
if __name__=='__main__':
    def scr(x,y,a):
        dx,dy=2.1*cos(D(a)),2.1*sin(D(a));return C_(2.4,GL_,.9,x,y)+f'<path d="M{f(x-dx)} {f(y-dy)}L{f(x+dx)} {f(y+dy)}" fill="none" stroke="{INK}" stroke-width="1"/>'
    a=strap_back(56,hw,LIN_,S,fold=9,stitch='#d8d2cb')
    b=poly(R_(51.9,56),G,1.8)+poly(R_(46.2,50.5),'none',.7,GD)
    for h in(-1,1):b+=f'<path d="M{h*51.9} -56L{h*46.2} -50.5M{h*51.9} 56L{h*46.2} 50.5" fill="none" stroke="{GD}" stroke-width=".7"/>'
    for x in(-48.6,48.6):
        for y,t in((-51.6,20),(-20.7,95),(19.9,150),(51.6,60)):b+=scr(x,y,t+(15 if x>0 else 0))
    # engraving: maker name in script as a bar, then the lines of small print
    b+=bar(0,-27,48,4.2,GD)+bar(0,-6.5,30,2.4,GD)
    b+=f'<text x="0" y="5" font-family="Arial, Helvetica, sans-serif" font-size="5.6" text-anchor="middle" fill="#a8765a">SWISS MADE</text>'
    b+=bar(-12,12.5,11,2.2,GD)+bar(11,12.5,14,2.2,GD)+bar(0,21,40,2.4,GD)+bar(0,31,34,2.2,GD)
    write_back(105,list(range(8,14))+[2,3,4],b,F,before=a);sheet(105,parts)
