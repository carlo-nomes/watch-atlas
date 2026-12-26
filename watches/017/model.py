# Day-Date 1803. 148 units = 36 mm, so 1 mm = 4.11 units. Thickness 12 mm = 49 units.
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,os.path.dirname(H_)]
from kit import *
from extra import *
G,GL,GD='#dfbd5c','#f5e19b','#b8913a'
F=Front('017/front.svg');w=edge(F,[39])
top=curve_((0,29),(35,29),(55,26.5),(70,20.5),(86,11));low=curve_((0,6),(40,6),(60,4),(74,0),(86,-5))
def flutes(V): # fluted ring: light and dark facets on the slope
    o={GL:'',GD:''}
    for i in range(72):
        for c,a,b in((GL,0,2.6),(GD,3.4,4.3)):
            q=[(r*sin(D(i*5+k)),-r*cos(D(i*5+k)),z) for r,z,k in((69.6,32.3,a),(62.8,38.6,a),(62.8,38.6,b),(69.6,32.3,b))];o[c]+=pd([V.pr(*p) for p in q])
    return path(o[GL],GL,0)+path(o[GD],GD,0)
fl=free(flutes,(0,0,38),TURN,90);fl.layer=2
parts=[
 body(circle(64),[(-13,0),(-9,1),(-1,4.5),(0,6)],G,bottom=G),                                          # screwed back, domed
 body(circle(70),[(0,6),(0,29)],G),
 *plank(top,low,86,40,w,(GL,G,GD),17),                                                                 # case side with the lugs, in one line
 drape(F,[83,40],lambda x,y:top(y)+.2,(60,0,17),bias=3),drape(F,[85,42],lambda x,y:top(y)+.2,(-60,0,17),bias=1),
 body(circle(70.5),[(0,28.5),(0,31.5),(-8,39.5)],G,cap=G,layer=1,views=TURN),
 body(circle(70.5),[(0,28.5),(0,31.5),(-8,39.5)],GL,layer=1,views=EDGE,knurl=80,line=GD),               # fluted ring
 body(circle(62.3),[(0,39.5),(-.6,44),(-3,46.5)],'#e4ebec',s=1.2,layer=1,views=EDGE,bias=5),             # glass and lens over the date
 slab([(22,-13),(46,-13),(46,13),(22,13)],46.3,49,'#e4ebec',s=1.1,layer=1,views=EDGE,bias=60),
 fl,art(F,(94,141),38,1),
 rod(90,70,77,8,17.5,GD,GD),rod(90,75,86,12,17.5,G,GL,ridges=24,cap_ring=.72),
]
cu=[(64,18),(74,14.5),(86,9),(100,2),(112,-7.5),(124,-18.5),(140,-36)]
B=lambda p:Band(cu,line((58,40),(141,34.4)),11.5,G,G,None,F,p,close=False)
a,b=B((43,81)),B((0,38));parts+=[a.parts()[0],b.parts()[1]]+joints(a,[74,88,102,116],1.4)
if __name__=='__main__':sheet(17,parts)
