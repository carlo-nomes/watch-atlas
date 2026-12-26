# IWC Mark 11 (6B/346). Case 36 mm = 138 units, so 1 mm = 3.83 units. About 12 mm thick with the domed glass = 46 units.
# The front comes from draw.py. Back after a straight dealer photo: flat screwed back with six notches, broad arrow and 6B/346.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD='#b7bbbe','#d3d6d8','#8e9396';S,SE,SL_='#7d8388','#5d6267','#959ba0'
F=Front('043/front.svg');w=contour(pts(F,9));N=len(F.kids)-1
top=[(0,24),(46,24)]+smooth([(52,23),(61,19.5),(71,13),(81,4.5),(88,-2.5)])
low=[(0,5),(48,5)]+smooth([(55,4.2),(65,.5),(77,-5.5),(87.6,-10.5)])
parts=[body(circle(63),[(-1.2,0),(0,1.2),(0,5)],ML,bottom=ML,bias=-6),              # flat screwed back
 body(circle(69),[(0,4),(0,24)],M,s=1.5,bias=-3),                                    # case side
 body(circle(69),[(0,23.5),(-1,26),(-2.5,27.5),(-2.5,30.5),(-9.5,31.5)],ML,cap=ML,layer=1), # flat polished ring with a small step
 flat(F,(11,N),31.5),
 body(circle(59.5),[(0,31.5),(-.6,37),(-3,41.5),(-9,44.5),(-24,46)],GL,s=1.1,layer=1,views=SIDES,bias=5), # tall domed plastic glass
 turned_part(90,[(68,4.5),(71.5,4.5),(71.7,9.5),(73,10.5),(83,10.5),(84,9.4)],14.5,M,ML,ridges=26,rr=(73,83,10.5),ring=.78),
 holes(81,-2.5,50.4,r=1.9,c='#8e9396')]+plank2(top,low,34.5,w,w,ML,M,MD)
curve=smooth([(66,-2),(67.5,1),(72,2.6),(79,1.6),(87,-3),(97,-11),(108,-21),(123,-37),(142,-59)])
parts+=Band(curve,34.2,4,S,SE,None,F,(0,5)).parts()
if __name__=='__main__':
    def ribs(v):return ''.join(f'M-33.2 {v*y}H33.2' for y in range(72,146,6))
    a=''
    for v in(-1,1):a+=poly([(-34.5,v*66),(34.5,v*66),(34.5,v*146),(-34.5,v*146)],SL_,2)+f'<path d="{ribs(v)}" fill="none" stroke="{SE}" stroke-width=".9"/>'
    b=C_(66,M,1.3)+C_(62.5,ML,1.7)
    for i in range(6):b+=f'<g transform="rotate({20+60*i})"><rect x="-3.4" y="-62" width="6.8" height="6" fill="{MD}" stroke="{INK}" stroke-width="1.1"/></g>'
    b+=C_(53.5,'#c6c9cb',1.3)
    # engraving: broad arrow, the store number 6B/346, and a bar for the serial number and year
    b+=f'<path d="M-17 -23V-3M-17 -23L-25.5 -5M-17 -23L-8.5 -5" fill="none" stroke="#6f7478" stroke-width="2.2" stroke-linecap="butt" stroke-linejoin="miter"/>'
    b+=f'<text x="13" y="-6" font-family="Arial, Helvetica, sans-serif" font-size="10.5" font-weight="bold" text-anchor="middle" fill="#6f7478">6B/346</text>'
    b+=bar(4,14,44,4.4,MD)
    write_back(43,[6,7,8,9],b,F,before=a);sheet(43,parts)
