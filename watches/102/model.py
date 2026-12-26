# Patek Philippe Calatrava ref. 3919J. Case 33.5 mm = 136 units, so 1 mm = 4.06 units. 6.6 mm thick = 27 units.
# The front comes from draw.py. Side and back after straight dealer photos (Analog:Shift AS11304): thin case, sloping hobnail ring,
# lugs that bend down like claws, snap back with a polished slope and a flat brushed centre.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
G,GL_,GD,GE='#d9b45a','#edd391','#b08a3c','#8f6d2a';S,SE,LI='#1d1e22','#34363c','#cdbfa6'
F=Front('102/front.svg');N=len(F.kids)-1
top=[(0,15.5),(50,15.5)]+smooth([(56,15.2),(63,13.4),(69,10),(73.6,5),(76,-.6)])
low=[(0,7),(52,7)]+smooth([(57,6.6),(63,6),(67,3.6),(69.6,-1),(72,-4.8),(74.4,-5.2),(76,-2.6)])
zr=lambda x,y:16.5+min(1,max(0,(68-hypot(x,y))/5.6))*4.5
parts=[body(circle(64),[(-21,0),(-19.5,.4),(-6.5,3.4),(-6,4.2),(3.4,7)],G,bottom='#cfa850',bias=-6),            # snap back: slope and flat centre
 body(circle(68),[(-1,6),(0,7.5),(0,16.5)],G,s=1.5,bias=-3),                                          # low upright case side
 body(circle(68),[(0,16.5),(-5.6,21),(-8.6,23)],GL_,cap=GL_,layer=1,knurl=70,line=GE,views=SIDES),
 body(circle(68),[(0,16.5),(-5.6,21),(-8.6,23)],GL_,cap=GL_,layer=1,views=TURN),                          # sloping hobnail ring
 lay(F,[12],zr,(0,0,20),layer=1,bias=30),
 flat(F,(13,N),23),
 body(circle(57.8),[(0,23),(-1,25),(-6,26.4),(-22,27)],GL,s=1.1,layer=1,views=SIDES,bias=5),          # glass, almost flat
 turned_part(90,[(66,2.8),(68.2,2.8),(68.4,6),(75,6),(75.4,5.2)],11.5,G,GL_,ridges=18,rr=(68.4,75,6),ring=.55)]
parts+=plank2(top,low,37.05,lambda y:43.15,lambda y:43.15,GL_,G,GD)
curve=smooth([(67.4,-.6),(68.4,3),(71.4,4.2),(77,2.4),(86,-3.2),(97,-11.5),(110,-22.5),(124,-37),(142,-59)])
parts+=Band(curve,plin([(68.6,36.4),(144,33.4)]),3.8,S,SE,LI,F,(0,2)).parts()
if __name__=='__main__':
    a=strap_back(68.6,plin([(68.6,36.4),(144,33.4)]),LI,S,9,stitch='#a89c86')
    # snap back: case edge, thin seam, polished slope, flat brushed centre
    b=C_(68,G,2)+C_(57.5,GL_,1.2)+C_(43,'#cfa850',1.1)
    b+='<path d="'+''.join(f'M{f(-(43**2-q*q)**.5+2)} {q}H{f((43**2-q*q)**.5-2)}' for q in range(-36,37,6))+f'" fill="none" stroke="{GD}" stroke-width=".5" stroke-linecap="butt"/>'
    write_back(102,[3,4,5,6,7,8],b,F,before=a);sheet(102,parts)
