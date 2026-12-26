# Omega Speedmaster CK2915-1. Ring 39 mm = 138 units, so 1 mm = 3.54 units. Thickness about 13 mm with the domed glass = 46.5 units (estimate from side photos).
# The front comes from draw.py. Side and back after dealer photos of one watch (Menta Watches): screwed back with six square notches and a sloped polished rim.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD,BZ='#bdc2c6','#d9dcdf','#8f959a','#a9aeb2'
F=Front('104/front.svg');w=contour(pts(F,13));N=len(F.kids)-1
top=[(0,30),(36,30)]+smooth([(46,29.3),(58,26),(70,20.5),(83,14)])
low=[(0,9),(52,9)]+smooth([(64,8.2),(83,5)])
parts=[body(circle(64),[(-11,0),(-9.5,1.2),(-1.5,5.5),(0,9)],ML,bottom=ML,bias=-6),                 # screwed back with a sloped rim
 body(circle(68.6),[(0,9),(0,30)],M,s=1.5,bias=-3),                                              # case side
 body(circle(69),[(-.4,29.5),(0,31.6),(-1.2,34),(-9.4,35.6)],BZ,cap=BZ,layer=1),                  # wide steel ring, sloping a little
 flat(F,(15,N),35.6),
 body(circle(59.6),[(0,35.6),(-.5,40.5),(-2.6,43.6),(-8,45.6),(-22,46.5)],GL,s=1.1,layer=1,views=SIDES,bias=5), # domed plastic glass
 turned_part(90,[(67,4.6),(70.5,4.6),(70.7,10.2),(71.5,11.2),(79.2,11.2),(80.2,10)],19,M,ML,ridges=28,rr=(71.5,79.2,11.2),ring=.7)]
for a in(66,114):parts+=[rod(a,66,75,2.7,19,MD,MD),rod(a,74.2,84.6,5,19,ML,ML,cap_ring=.8)]       # round pushers at 2 and 4
parts+=plank2(top,low,34.2,w,w,M,ML,MD)
curve=[(68,26.5),(83,20),(90,17),(100,12.5),(112,5),(124,-4.5),(140,-20)]
B=lambda p:Band(curve,lambda y:33.7 if y<83 else 31.7-(y-83)*.04,7.5,'#ffffff',M,None,F,p,close=False)
parts+=[B((0,2)).parts()[0],B((3,5)).parts()[1]]
if __name__=='__main__':
    b=C_(67,M,1.5)+C_(64.5,ML,1.3)+C_(50,'#c6c9cb',1,c='#7d8286')
    for i in range(6):b+=f'<g transform="rotate({17+60*i})"><rect x="-2.7" y="-61" width="5.4" height="5.4" fill="{MD}" stroke="{INK}" stroke-width="1"/></g>'
    b+=arcbar(56.6,86,128,2.4,MD)                                                              # model name engraved on the sloped rim, as a bar
    for v in(-1,1):                                                                              # cut-outs for the spring bar at the corners of the end link
        for h in(-1,1):b+=f'<rect x="{f(h*29.6-2.4)}" y="{f(v*77-1.8)}" width="4.8" height="3.6" rx=".8" fill="#4a4d51" stroke="{INK}" stroke-width=".8"/>'
    write_back(104,list(range(0,15)),b,F);sheet(104,parts)
