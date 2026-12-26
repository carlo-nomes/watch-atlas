# Breguet Classique 5157 (5157BB/11/9V6). Case 38 mm = 138 units, so 1 mm = 3.63 units. 5.5 mm thick = 20 units.
# The front comes from draw.py. Back after the maker's straight photo of the back; side heights after two angled dealer photos.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,os.path.join(os.path.dirname(H),'091')]
from common import *
import draw as dr
M,ML,MD,MK='#c3c7ca','#e2e4e6','#9aa0a4','#6f757a';ST,LIN_='#24262b','#d9c5b8'
F=Front('120/front.svg');N=len(F.kids)-1
lug=[(52,12.4),(66,12),(76,8.8),(79.4,7.2),(81,5.2),(80.6,3),(79,1.7),(76,1.8),(66,5.2),(52,5.8)]   # thin straight bar, sloping down a little, round tip
parts=[body(circle(65.5),[(-4,0),(-1.2,.7),(0,3)],ML,bottom=ML,bias=-6),                 # rim of the back with its window
 body(circle(68),[(0,3),(0,12.6)],M,s=1.4,knurl=150,line='#7d8388',bias=-3),             # case side, finely fluted all round
 body(circle(69),[(-1.2,12.4),(0,13.8),(-.5,16.4),(-2.8,18.2),(-7,19)],ML,cap=ML,layer=1), # narrow rounded rim
 flat(F,(5,N),19),
 body(circle(61.8),[(0,19),(-1,19.8),(-7,20.2)],GL,s=1.1,layer=1,views=SIDES,bias=5),     # nearly flat glass
 rod(90,67.4,77,8.8,9.6,M,ML,ridges=30,cap_ring=.7),
 holes(77,4.5,43.2,r=1.3,c=MD)]
parts+=lugs(lug,36.5,43.1,ML,M,MD)
curve=smooth([(72.6,2.6),(73,5.4),(75,7.3),(78,7.6),(82,6.6),(90,2.4),(100,-5),(112,-15.5),(124,-28),(140,-46)])
parts+=Band(curve,dr.half,4.6,ST,'#17181c',LIN_,F,(0,1)).parts()
if __name__=='__main__':
    G='#8a9095';GO='#c9a35b'
    a=strap_back(69,dr.half,LIN_,ST,fold=8,stitch='#5d6168',end=146,inset=4.2)
    b=C_(69,ML,1.9)+C_(66.4,'none',1.2,c='#f4f5f6')+C_(54.6,MD,1)+C_(53,'#b9bdc1',1.2)
    # engraved rim: two wavy bands at the sides, lettering at the top (the reference) and at the bottom (name and number) as bars
    for a0,a1 in((33,147),(213,327)):
        for r in(57.8,60.6,63.4):
            n=int((a1-a0)/3);b+='<path d="M'+'L'.join(f'{f((r+(.9 if i%2 else -.9))*sin(D(a0+i*3)))} {f(-(r+(.9 if i%2 else -.9))*cos(D(a0+i*3)))}' for i in range(n+1))+f'" fill="none" stroke="{G}" stroke-width=".7" stroke-linejoin="round"/>'
    b+=arcbar(60.6,-17,-4,2.6,G)+arcbar(60.6,3,17,2.6,G)+arcbar(60.6,197,177,2.6,G)+arcbar(60.6,172,162,2.6,G)
    # movement: striped plates, a ring in which the winding weight turns, set a little off-centre, and the half-round weight itself
    b+='<clipPath id="w120"><circle r="53"/></clipPath><g clip-path="url(#w120)">'
    b+='<path d="'+''.join(f'M{-60+k*7.5} 60L{-60+k*7.5+70} -60' for k in range(-9,18))+'" fill="none" stroke="#d3d6d9" stroke-width="3.4" stroke-linecap="butt"/>'
    cx,cy,R=4.9,3.4,41.7
    b+=f'<circle cx="{cx}" cy="{cy}" r="{R+2.2}" fill="#c9cdd0" stroke="{INK}" stroke-width="1"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="#aeb3b8" stroke="{INK}" stroke-width=".8"/>'
    # what shows above the weight: the balance wheel under its bridge, a striped bridge with four jewels, a gold wheel
    b+=f'<circle cx="35.6" cy="-12.4" r="5.6" fill="{GO}" stroke="{INK}" stroke-width=".7" stroke-dasharray="1 .7"/>'
    b+=poly([(-21,-13),(-13,-30),(2,-34),(8,-20),(22,-33),(34,-22),(30,-3),(6,2),(-6,-6)],'#d9dcde',1)
    b+='<path d="M-14 -22L4 -34M-18 -12L16 -34M-8 -8L26 -30M2 0L33 -20" fill="none" stroke="#bfc3c7" stroke-width="2.6" stroke-linecap="butt"/>'
    b+=poly([(-21,-13),(-13,-30),(2,-34),(8,-20),(22,-33),(34,-22),(30,-3),(6,2),(-6,-6)],'none',1)
    b+=f'<circle cx="-7" cy="-21.5" r="8.6" fill="#3a3d42" stroke="{INK}" stroke-width=".8"/><circle cx="-7" cy="-21.5" r="7.4" fill="none" stroke="{GO}" stroke-width="1.7"/><circle cx="-7" cy="-21.5" r="4.2" fill="none" stroke="#8d8f93" stroke-width=".5"/><circle cx="-7" cy="-21.5" r="2.6" fill="none" stroke="#8d8f93" stroke-width=".5"/>'
    b+='<path d="M-17 -27L4 -14" stroke="#d9dcde" stroke-width="4.4" fill="none" stroke-linecap="round"/><path d="M-17 -27L4 -14" stroke="%s" stroke-width=".7" fill="none" transform="translate(1.2 -1.9)"/><path d="M-17 -27L4 -14" stroke="%s" stroke-width=".7" fill="none" transform="translate(-1.2 1.9)"/>'%(INK,INK)
    for x,y in((-1.2,-16),(23.5,-16),(31,-10.4),(20,-6.2)):b+=C_(1.9,'#e4e6e8',.5,x,y)+C_(1.2,'#8e2f6b',.4,x,y)
    for x,y,t in((-12,-25,-30),(13,-27,-30)):b+=C_(2,ML,.7,x,y)+f'<path d="M{x-1.7} {y+1}L{x+1.7} {y-1}" stroke="{INK}" stroke-width=".8" fill="none"/>'
    for i,wd in enumerate((17,6,15)):b+=bar(-4+i*2.2,-12.6+i*3.4,wd,1.1,GO,-30)
    b+=bar(-32,-9,20,1.6,GO,-52)                                              # engraved signature on the plate
    # winding weight: gold, engine-turned in a scale pattern, drawn as rings
    b+=f'<path d="M{cx-R} {cy+1}A{R} {R} 0 0 0 {cx+R} {cy+1}Z" fill="#e3e5e7" stroke="{INK}" stroke-width="1.2"/>'
    for r in(11,16,21,26,31,36):b+=f'<path d="M{cx-r} {cy+1.6}A{r} {r} 0 0 0 {cx+r} {cy+1.6}" fill="none" stroke="#b4b9bd" stroke-width=".6" stroke-dasharray="1.6 1"/>'
    b+=f'<path d="M{cx-12} {cy+1}A12 12 0 0 0 {cx+12} {cy+1}Z" fill="#cfd3d6" stroke="{INK}" stroke-width=".8"/>'+arcbar(8.6,205,155,1.3,G,cx,cy)
    b+=C_(4.6,'#dfe2e4',.9,cx,cy)+C_(1.7,MD,.6,cx,cy)+'</g>'+C_(53,'none',1.2)
    write_back(120,[2,3],b,F,before=a);sheet(120,parts)
