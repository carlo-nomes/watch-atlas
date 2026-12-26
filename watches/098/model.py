# Sturmanskie Gagarin 1961-2001. Case 146 units = 42 mm, so 1 mm = 3.48 units. Thickness 14 mm = 48.7 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD='#a3a19a','#bdbbb4','#7f7d77';S,SE,LI='#24201e','#181513','#a89f74'
F=Front('098/front.svg');w=contour(pts(F,12))
top=[(0,25),(44,25)]+smooth([(52,23.6),(62,18),(72,9.4),(82.4,-1)])
low=[(0,7),(48,7)]+smooth([(56,5),(66,-.6),(75,-7),(82,-11)])
n=len(F.kids)
parts=[body(circle(67),[(-2,0),(0,1.5),(0,7)],M,bottom=M,bias=-26),
 body(circle(69.5),[(0,7),(0,26)],M,bias=-20),
 body(circle(73),[(-1.5,26),(0,27.4),(0,36),(-1.6,38.4),(-5,39.4)],M,cap=ML,layer=1),
 flat(F,(14,n-1),39.4),
 body(circle(67.8),[(0,39.3),(-2,42),(-10,45.6),(-24,48),(-40,48.7)],GL,s=1.2,layer=1,views=SIDES,bias=5),
 turned_part(90,[(68,6),(74.2,6),(74.6,11.6),(75.6,12.5),(86.4,12.5),(87.5,11.6)],16,M,ML,ridges=26,rr=(75.6,86.4,12.5),ring=.8,bias=6),
 turned_part(299,[(68,5),(75,5),(75.2,9),(76,9.5),(84.6,9.5),(85.5,8.7)],16,M,ML,ridges=20,rr=(76,84.6,9.5),ring=.8,bias=4)]
for a in(62,117):parts.append(turned_part(a,[(66,8),(77.6,8),(78,6.8),(83,6.8),(84,6)],16,M,ML,bias=5))
parts+=plank2(top,low,38.5,w,w,ML,M,MD,q=3)
curve=smooth([(71,-1.4),(71.6,1.6),(74,3.8),(77.5,4),(86,.4),(97,-7.4),(109,-18),(118,-27),(126,-36),(142,-56)])
parts+=Band(curve,37.5,8.5,S,SE,LI,F,(0,5)).parts()
if __name__=='__main__':
    a=strap_back(70.5,lambda y:37.5,LI,S,18,'#6f6847')
    b=C_(73,M,1.8)+C_(69.5,MD,1.2)+C_(67,M,1.7)+C_(58.5,'none',.8,c=MD)
    for i in range(6):b+=f'<g transform="rotate({5+60*i})"><rect x="-4" y="-66.6" width="8" height="6.6" fill="#5d5b56" stroke="{INK}" stroke-width="1.2"/></g>'
    for p,q in((-84,-40),(-30,30),(40,58),(68,150),(160,186),(196,262)):b+=arcbar(47.5,p,q,5,'#84827b')
    b+=C_(36.5,ML,1.4)+f'<clipPath id="win98"><circle r="33.5"/></clipPath>'+C_(33.5,'#77756d',1.2)+'<g clip-path="url(#win98)">'
    G,GD='#d9bf4a','#8c7a26'
    def wheel(x,y,r,k):return C_(r,'#5d5b53',.9,x,y)+C_(r-1.6,'none',2.4,x,y,G)+''.join(f'<path d="M0 0V{-(r-2.6)}" transform="translate({x} {y}) rotate({360*i/k+20})" stroke="{G}" stroke-width="1.5"/>' for i in range(k))+C_(1.9,G,.7,x,y)
    b+=poly(smooth([(-36,-30),(-10,-36),(20,-34),(36,-18),(26,-14),(14,-18),(4,-10),(-6,6),(-20,20),(-38,14)]),'#b4b2aa',1)
    b+=poly(smooth([(-34,18),(-18,24),(-6,20),(2,28),(4,38),(-30,36)]),'#a3a19a',1)
    b+=wheel(-1,1,11.5,4)+wheel(14,17,9.5,4)+wheel(24,1,10.5,3)
    b+=poly(smooth([(8,24),(14,17),(20,12),(24,14),(17,22),(12,29)]),'#cfcdc6',1)
    b+=poly([(-31,-3),(-14,-27),(-9,-27),(0,-2),(0,4),(-6,5),(-14,-4),(-26,6),(-31,3)],'#d8d6cf',1.4)
    for x,y in((-28,1),(-3,1),(-12,-23)):b+=C_(2.8,'#8f8d86',.9,x,y)+f'<path d="M{x-2} {y+1.2}l4 -2.4" stroke="{INK}" stroke-width=".9"/>'
    b+=C_(2,'#a8386b',.6,14,17)+C_(1.8,'#a8386b',.6,-1,1)+C_(2.4,'#8f8d86',.8,8,-24)+C_(2.4,'#8f8d86',.8,-20,25)+bar(-15,-10,12,1.8,'#84827b')+'</g>'
    write_back(98,list(range(6,13)),b,F,before=a);sheet(98,parts)
