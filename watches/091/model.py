# Hamilton Khaki Field Mechanical 38. Case 146 units = 38 mm, so 1 mm = 3.84 units. Thickness 9.5 mm = 36.5 units.
from common import *
M,ML,MD='#b7bbbe','#cdd0d2','#8e9396';S,SE,SL_='#5b4f38','#453b29','#6d6044'
F=Front('091/front.svg');w=contour(pts(F,9))
top=[(0,22),(48,22)]+smooth([(54,21.2),(63,18),(74,12),(84,5.6),(89.6,3)])
low=[(0,4),(50,4)]+smooth([(56,3.2),(66,.2),(78,-4.2),(89,-6.5)])
parts=[body(circle(66),[(-1.2,0),(0,1.2),(0,5)],ML,bottom=ML,bias=-6),
 body(circle(70),[(0,4),(0,22)],M,s=1.5,bias=-3),
 body(circle(71.5),[(0,21.5),(-.4,25),(-2,28.4),(-5,31),(-10,33)],ML,cap=ML,layer=1),
 flat(F,(11,56),33),
 body(circle(61.5),[(0,33),(-.3,35.2),(-2,36.4),(-20,36.5)],GL,s=1.1,layer=1,views=SIDES,bias=5),
 turned_part(90,[(69,5),(77.3,5),(77.5,12.8),(78.5,13.5),(92.8,13.5),(94,12.4)],14,M,ML,ridges=26,rr=(78.5,92.8,13.5),ring=.78),
 holes(81.5,.6,53.6)]+plank2(top,low,40,w,w,ML,M,MD)
curve=smooth([(71,3),(72,5),(76,6),(81,5.4),(88,2.4),(98,-4),(109,-13),(124,-28),(142,-49)])
parts+=Band(curve,39.5,5,S,SE,None,F,(0,5)).parts()
if __name__=='__main__':
    def ribs(v):return ''.join(f'M-38.5 {v*y}H38.5' for y in range(74,146,4))
    a=''
    for v in(-1,1):a+=poly([(-39.5,v*71),(39.5,v*71),(39.5,v*146),(-39.5,v*146)],SL_,2)+f'<path d="{ribs(v)}" fill="none" stroke="{SE}" stroke-width="1"/>'
    b=C_(69.5,M,1.3)+C_(66,ML,1.7)+C_(63.5,'none',.7,c=MD)
    for i in range(6):b+=f'<g transform="rotate({7+60*i})"><rect x="-4.2" y="-65.6" width="8.4" height="7.6" fill="{MD}" stroke="{INK}" stroke-width="1.2"/></g>'
    b+=C_(42.5,'#c2c6c8',1.3)+f'<path d="M-42.5 0A42.5 42.5 0 0 0 42.5 0Z" fill="{ML}" stroke="{INK}" stroke-width="1"/>'
    b+=bar(0,-17,20,4.6,MD)+bar(0,8,54,4,MD)+arcbar(50.5,-28,20,3.6,MD)+arcbar(50.5,34,76,2.6,MD)+arcbar(50.5,238,142,3.6,MD)+arcbar(50.5,298,272,3,MD)
    write_back(91,[6,7,8,9],b,F,before=a);sheet(91,parts)
