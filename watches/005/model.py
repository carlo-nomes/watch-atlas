# Patek Philippe Nautilus 3700. Case 149 units = 42 mm with the ears, so 1 mm = 3.55 units. 7.5 mm = 27 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'001'))
from parts import *
F=Front('005/front.svg');M,ML,MD,MW='#c3cbcb','#dfe5e5','#a3adad','#eef2f3'
out=lin([(0,62.2),(34,61),(50.5,51.6),(62,47.2),(77.6,45.8),(81.6,45.1)])
top=lin([(0,13.5),(48,13.5),(62,12.8),(74,9.5),(81.6,4)]);bot=lin([(0,3),(34,3),(52,1.5),(68,-3),(81.6,-8)])
E8=[33.14,61.64,118.36,146.86,213.14,241.64,298.36,326.86];A,B=rays(pts(F,10),E8),rays(pts(F,12),E8);n=len(F.kids)
cor=[(x-100,y-140) for x,y in((140.07,78.63),(163.54,105.7),(163.54,174.3),(140.07,201.37),(59.93,201.37),(36.46,174.3),(36.46,105.7),(59.93,78.63))]
cin=[(x-100,y-140) for x,y in((137.91,81.88),(159.93,107.51),(159.93,172.49),(137.91,198.12),(62.09,198.12),(40.07,172.49),(40.07,107.51),(62.09,81.88))]
def edge(V):
    o=''
    for (x,y),(u,v) in zip(cor,cin):
        r=hypot(x,y);o+=lines([((x,y,14.5),(x,y,19),(x/r,y/r,0)),((x,y,19),(u,v,25),(x/r,y/r,.9 if V.v[2]>.01 else 0))],V,.9)
    return o
def horn(V):
    o=''
    if V.v[2]>.01:o+=on(F,[0,1],lambda x,y:top(y),V,keep=box(-60,-81.8,60,81.8).difference(box(-60,-58,60,58)))
    for h in(-1,1):
        for v in(-1,1):o+=spot((h*out(76),v*76.5,1.5),2.3,h,V,None,ML)
    return o
def ear(h):
    P=[(h*x,y) for x,y in((54.2,-38.8),(63.5,-30.3),(69,-27.4),(74.5,-25.2),(74.5,27),(69,29.2),(63.5,33.4),(54.2,41.1))]
    ex=lambda V:lines([((h*74.5,y,3.2),(h*74.5,y,14.6),(h,0,0)) for y in(-25.2,27)]+[((h*74.5,-17.5,3.2),(h*74.5,-17.5,14.6),(h,0,0)),((h*74.5,19,3.2),(h*74.5,19,14.6),(h,0,0))],V,.9)
    return solid([(P,3.2),(P,13),([(x-h*1.2 if abs(x)>74 else x,y) for x,y in P],14.6)],M,ML,1.6,extra=ex)
parts=[body(circle(61),[(-8,0),(0,2.4),(0,4)],ML,bottom=ML,bias=-20),bridge(81.6,out,top,bot,M,M,horn),ear(1),ear(-1),
 solid([(A,13.5),(A,19),(B,25)],MW,ML,1.7,layer=1,at=(0,0,10),extra=edge),
 flat(F,(12,n-1),25.1),
 solid([(rays(pts(F,13)),24.8),([(x*.985,y*.985) for x,y in rays(pts(F,13))],26.6)],GL,GL,1,layer=1,at=(0,0,30),views=SIDES),
 turned_part(90,[(72.5,5),(73,8),(77.6,8),(79.4,6.4)],9,ML,ML,ridges=14,rr=(73,77.6,8),bias=6,ring=.7,lw=.5)]
curve=smooth([(81.2,4),(88,.4),(96,-5.2),(105,-12.8),(113,-20.5),(127,-36)])
parts+=Bracelet(curve,plin([(81.6,45.1),(146,37)]),10,M,M,None,F,[0,1],joints=(100.2,118.8)).parts()
if __name__=='__main__':
    a=''
    b='M37.5 104.5Q46 93 50 82Q54 70 54.9 58.4H145.1Q146 70 150 82Q154 93 162.5 104.5V175.5Q154 187 150 198Q146 210 145.1 221.6H54.9Q54 210 50 198Q46 187 37.5 175.5Z'
    a+=P(b,M,1.8)+P('M37.5 122.5H26M37.5 159H26M162.5 122.5H174M162.5 159H174','none',1.2)
    for y in(53.5,215.5):a+=f'<rect x="76.9" y="{y}" width="46.2" height="11.2" rx="3.2" fill="{ML}" stroke="{INK}" stroke-width="1.5"/>'
    a+=C(61.5,MW,1.6)+C(53.2,M,1)+P('M70 105V175M85 95V185M100 92V188M115 95V185M130 105V175','none',.6,MD)
    back(5,'0-4 7',a);sheet(5,parts)
