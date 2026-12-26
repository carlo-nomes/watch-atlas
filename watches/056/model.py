# Breitling Chronomat 81950. Case about 142 units = 39 mm, so 1 mm = 3.65 units. 14.5 mm = 53 units thick.
import sys,os,json;V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,V+"/051")
from more import *
F=Front('056/front.svg');GO,GL_,GD='#d9a531','#edc861','#a87716'
L=lin([(0,70),(28,68),(52,59),(70,52),(86,45.5)]);Rb=plin([(0,75.5),(26,75.5),(36,67),(52,59),(86,45.5)])
top=lin([(0,27),(40,27),(60,23),(74,15),(86,7)]);bot=lin([(0,6),(45,6),(66,2.4),(86,-3)])
def tab(a):
    i=lambda r,q:(r*sin(D(a))+q*cos(D(a)),-r*cos(D(a))+q*sin(D(a)))
    return slab([i(56.4,-6.3),i(74,-6.3),i(74,6.3),i(56.4,6.3)],31.5,42.6,GD,GO,GD,s=1.3,at=(i(74,0)[0],i(74,0)[1],44),layer=1,bias=4)
sc=flat(F,(18,25),27.2);sc.layer=0;sc.bias=18
def studs(V,h=1):
    o=''
    for i in range(8):
        a=D((15 if 0 else 0)+[30,60,120,150,210,240,300,330][i]);x,y=72.4*sin(a),-72.4*cos(a)
        if x*h<0:continue
        if x*V.v[0]+y*V.v[1]>8:
            X,Y=V.pr(x,y,28.5);o+=f'<circle cx="{f(X)}" cy="{f(Y)}" r="2.4" fill="{GO}" stroke="{INK}" stroke-width=".9"/>'
    return o
parts=[body(circle(66),[(-4,0),(-1,1.4),(0,6.2)],SL,bottom=SL,bias=-24),body(circle(69),[(0,6),(0,27)],SL,bias=-22),
 flank(1,86,37.5,Rb,top,bot,ST,SL,SD,None),flank(-1,86,37.5,L,top,bot,ST,SL,SD,None),free(studs,(56.6,0,17)),free(lambda V:studs(V,-1),(-56.6,0,17)),prism([(50,8),(50,27),(69,27),(69,8)],-37.5,37.5,ST,SL,SL,bias=-34),prism([(-50,8),(-50,27),(-69,27),(-69,8)],-37.5,37.5,ST,SL,SL,bias=-34),
 body(circle(69),[(-1,27),(0,28),(0,37),(-2.4,40.5)],SL,cap=ST,layer=1),tab(0),tab(90),tab(180),tab(270),
 flat(F,(26,97),40.6),flat(F,(98,109),42.8),
 body(circle(59.8),[(0,40.4),(0,46),(-3,50),(-14,52.4),(-26,53)],GL,s=1.2,layer=1,views=SIDES,bias=5),dome(59,[(0,40.6),(0,45),(-3,49.6)]),
 turned_part(90,[(70,6),(75.5,6),(76,12.4),(80,14),(87,13),(91.5,8.6),(93,4)],17,GO,GL_,ridges=18,rr=(76.5,88,13.4),bias=-3)]
for a in(57.6,122.4):parts.append(turned_part(a,[(64,4),(73,4),(73.4,6.4),(77,7.4),(82,6.8),(85.6,3)],17,GO,GL_,ridges=12,rr=(74,82,7),bias=-3))
DK,ED,LI='#7e2a25','#5a1a17','#c98f62'
curve=smooth([(70,3),(70.4,7),(72.4,10.2),(76.5,11),(83,8.6),(92,2.8),(102,-5.4),(113,-14),(124,-24),(140,-40)])
parts+=Band(curve,plin([(70,37.2),(140,36.4)]),10.5,DK,ED,LI,F,(0,5)).parts()
if __name__=='__main__':
    e=''
    for v in(1,-1):
        y=lambda d:140+v*d
        e+=P(f'M62.8 {y(71)}L63.6 {y(140)}H136.4L137.2 {y(71)}Z',LI,2)+P(f'M62.8 {y(71)}L63 {y(83)}H137L137.2 {y(71)}Z',DK,1.4)
        e+=P(f'M69 {y(88)}V{y(98)}M69 {y(104)}V{y(114)}M69 {y(120)}V{y(130)}M131 {y(88)}V{y(98)}M131 {y(104)}V{y(114)}M131 {y(120)}V{y(130)}','none',1.8,'#8a5a3a')
    a=C(66.5,ST,1.6)+C(63.5,SW,.9)
    for i in range(6):a+=f'<rect x="-3.8" y="-63.5" width="7.6" height="7.4" fill="{SD}" stroke="{INK}" stroke-width="1.1" transform="translate(100 140) rotate({30+60*i})"/>'
    a+=arcbar(50,-70,70,3.4,SD)+arcbar(50,-100,-150,3.4,SD)+arcbar(50,100,165,3.4,SD)
    a+=C(38.5,GO,1)+C(36,SL,.9)+P('M86 118H114','none',3.4,SD,'stroke-linecap="round"')+P('M80 136H120','none',5,GO,'stroke-linecap="round"')+P('M84 148H116','none',3.6,GO,'stroke-linecap="round"')+P('M86 162H114','none',3,SD,'stroke-linecap="round"')
    back(56,'0 3 6-16',e+a);sheet(56,parts)
