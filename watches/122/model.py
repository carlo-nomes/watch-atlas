# TAG Heuer Formula 1, ref. 383.513. Case 34 mm = 132 units, so 1 mm = 3.88 units. Thickness about 9.5 mm = 37 units (estimate from a side photo).
# The front comes from draw.py. Back and side after seller photos: round steel back with six notches, set into the black case.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
K,KL,KD='#2b2d31','#3d4046','#1d1e21';S,SE='#232427','#3a3c41';ST,STL='#b9bdc0','#dcdfe1'
F=Front('122/front.svg');N=len(F.kids)-1
case=pts(F,7);ring=pts(F,10)
zt=lambda y:21 if abs(y)<50 else 21-9*(abs(y)-50)/24            # the flat ends slope down towards the strap
def shell():
    """case as slices, so that the hooded ends droop"""
    g=Polygon(case);L=[]
    return solid([(resample(case,120),4),(resample(case,120),17),(resample(grow(case,-2.5),120),21)],K,cap=KL,bottom=KD,s=1.6,bias=-3)
parts=[body(circle(50),[(-3,0),(-1.5,1.2),(0,4.2)],ST,bottom=ST,bias=-6),                         # steel back
 shell(),
 body(ring,[(0,20),(0,25.5),(-2.4,29)],KL,cap=KL,s=1.4,layer=1),                                # sloped turning ring with its blocks
 flat(F,(11,39),29.1),                                                                         # numbers, dots and triangle on the ring
 body(circle(48),[(0,29),(-1.4,32)],K,cap='#a9adb0',s=1.1,layer=1),
 flat(F,(39,N),32.2),
 body(circle(46.6),[(0,32),(-.5,33.2)],GL,s=1,layer=1,views=SIDES,bias=5),                         # flat glass
 turned_part(90,[(64,3.6),(67.6,3.6),(67.8,6.6),(68.6,7.4),(77.4,7.4),(78.2,6.4)],12.5,ST,STL,ridges=20,rr=(68.6,77.4,7.4),ring=.6),
 block(90,66,72.6,7,6,19,K,KL,at_xy=(0,-14)),block(90,66,72.6,7,6,19,K,KL,at_xy=(0,14))]
curve=[(58,9),(74,6.5),(84,3),(96,-4),(110,-15),(124,-29),(140,-48)]
parts+=Band(curve,lambda y:34 if y<79 else 37,7,S,SE,None,F,(0,3)).parts()
if __name__=='__main__':
    a=''
    for v in(-1,1):a+=poly([(-34,v*60),(34,v*60),(34,v*79),(37,v*80),(37,v*146),(-37,v*146),(-37,v*80),(-34,v*79)],S,2)+''.join(f'<path d="M{x} {v*76}V{v*146}" fill="none" stroke="{SE}" stroke-width="1"/>' for x in range(-24,25,6))
    b=C_(52,ST,1.5)
    for i in range(6):b+=f'<g transform="rotate({30+60*i})"><rect x="-2.6" y="-51.6" width="5.2" height="4" fill="#8f9498" stroke="{INK}" stroke-width=".9"/></g>'
    b+=C_(46.5,STL,.9,c='#7d8286')
    # engraving: words round the edge, the reference, and plain bars where the maker name and emblem stand
    b+='<path id="tr122" d="M-37.5 0A37.5 37.5 0 1 1 37.5 0A37.5 37.5 0 1 1 -37.5 0" fill="none"/>'
    b+='<text font-family="Arial, Helvetica, sans-serif" font-size="4.6" font-weight="bold" fill="#6f7478" letter-spacing=".3"><textPath href="#tr122" startOffset="2%">WATER RESISTANT 200 METERS TESTED · STAINLESS STEEL BACK · SWISS MADE ·</textPath></text>'
    b+='<text x="0" y="-17" font-family="Arial, Helvetica, sans-serif" font-size="5.6" text-anchor="middle" fill="#6f7478">383.513</text>'
    b+=bar(0,-6,26,3.4,'#8f9498')+bar(0,6,22,5,'#8f9498')+bar(0,14,22,5,'#8f9498')
    write_back(122,[4,5,6,7],b,F,before=a);sheet(122,parts)
