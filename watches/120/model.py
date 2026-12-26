# Breguet Classique 5157 (5157BB/11/9V6). Case 38 mm = 138 units, so 1 mm = 3.63 units. 5.5 mm thick = 20 units.
# The front comes from draw.py. Back after the maker's straight photo of the back; side heights after two angled dealer photos.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,os.path.join(os.path.dirname(H),'091')]
from common import *
import draw as dr
from math import log
M,ML,MD,MK='#c3c7ca','#e2e4e6','#9aa0a4','#6f757a';ST,LIN_='#24262b','#d9c5b8'
F=Front('120/front.svg');N=len(F.kids)-1
EY,EZ,ER=75.5,.2,5.4                                                                     # round eye at the end of a lug, with the screw of the strap bar
lug=[(52,10.2),(66,6.7),(79.6,3.3),(81,1.6)]+[(EY+ER*cos(D(a)),EZ+ER*sin(D(a))) for a in range(0,-191,-15)]+[(68.6,1.3),(52,5)]
parts=[body(circle(66.8),[(-4,0),(-1.2,.8),(0,2.4),(0,4.2)],ML,bottom=ML,bias=-6),       # polished rim of the back with its window
 body(circle(67.8),[(0,4.2),(0,9.4)],M,s=1.1,knurl=180,line='#7d8388',bias=-3),          # finely fluted band all round the case side
 body(circle(68.3),[(0,9.4),(0,12.6)],ML,s=1.1,bias=-2),                                  # plain polished step above the flutes
 body(circle(69),[(-1.2,12.6),(0,13.8),(-.5,16.4),(-2.8,18.2),(-7,19)],ML,cap=ML,layer=1), # narrow rounded rim
 flat(F,(5,N),19),
 body(circle(61.8),[(0,19),(-1,19.8),(-7,20.2)],GL,s=1.1,layer=1,views=SIDES,bias=5),     # nearly flat glass
 rod(90,67.4,77,8.8,6.4,M,ML,ridges=26,cap_ring=.8),
 holes(EY,EZ,43.2,r=1.5,c=MD)]
parts+=lugs(lug,36.5,43.1,ML,M,MD)
curve=smooth([(71.6,-1),(72.2,1.6),(74.4,3.5),(77.5,3.8),(82,2.8),(90,-1.4),(100,-8.6),(112,-19),(124,-31.5),(140,-49.5)])
parts+=Band(curve,dr.half,4.6,ST,'#17181c',LIN_,F,(0,1)).parts()
if __name__=='__main__':
    G='#8a9095';GO='#c9a35b'
    lining=strap_back(69,dr.half,LIN_,ST,fold=8,stitch='#5d6168',end=146,inset=4.2)
    b=''.join(f'<path d="M{h*36.5} {v*70}H{h*43.1}" stroke="{INK}" stroke-width="1" fill="none"/>' for h in(-1,1) for v in(-1,1))   # the thicker round eyes at the lug ends
    b+=C_(69,ML,1.9)+C_(66.4,'none',1.2,c='#f4f5f6')+C_(60.6,'none',.7,c='#b9bec2')+C_(52.6,MD,1)+C_(51.3,'#a9aeb3',1.2)
    # engraved rim: two bands of wavy lines at the sides, lettering at the top (the reference) and at the bottom (name and number) as bars
    for a0,a1 in((21,149),(212,337)):
        for r in(54.8,56.8,58.8):
            n=int((a1-a0)/1.8);b+='<path d="M'+'L'.join(f'{f((r+.75*cos(D(i*67.5)))*sin(D(a0+(a1-a0)*i/n)))} {f(-(r+.75*cos(D(i*67.5)))*cos(D(a0+(a1-a0)*i/n)))}' for i in range(n+1))+f'" fill="none" stroke="{G}" stroke-width=".55" stroke-linejoin="round"/>'
    b+=arcbar(56.4,-17,-7,2.8,G)+arcbar(56.4,3,16,2.8,G)+arcbar(56.4,207,183,2.8,G)+arcbar(56.4,175,162,2.8,G)+arcbar(56.4,156,154,2.8,G)
    # movement: striped plates, and a round opening, set a little off-centre, in which the half-round winding weight turns
    b+='<clipPath id="w120"><circle r="51.3"/></clipPath><g clip-path="url(#w120)">'
    stripes=lambda c,w:'<path d="'+''.join(f'M{-95+k*8.6:.1f} -56L{-95+k*8.6+62:.1f} 56' for k in range(0,20))+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="butt"/>'
    b+=stripes('#d6d9dc',4.6)
    cx,cy,R=5.6,1.6,42
    b+=C_(R+2,'#c9cdd0',1,cx,cy)+C_(R,'#8f959a',.8,cx,cy)+C_(4.8,'#dfe2e4',.8,9.3,-38.4)+C_(1,MD,.4,9.3,-38.4)
    for x,y in((-.8,-45.5),(-1,47.5),(-44.6,7.6)):b+=C_(3.1,ML,.7,x,y)+f'<path d="M{x-1.2} {y+2.4}L{x+1.2} {y-2.4}" stroke="{INK}" stroke-width=".9" fill="none"/>'
    # above the weight: a gold wheel at the right, the grooved barrel with its gold teeth, and two striped bridges that cover part of both
    b+=f'<circle cx="34.4" cy="-12" r="5.6" fill="{GO}" stroke="{INK}" stroke-width=".7"/><circle cx="34.4" cy="-12" r="3.6" fill="#d9dcde" stroke="{INK}" stroke-width=".5"/>'
    b+=C_(15.8,GO,.8,0,-18.5)+C_(14.2,'#5a5e63',.6,0,-18.5)+''.join(C_(q,'none',.45,0,-18.5,c='#b9bdc1') for q in(5,7.3,9.6,11.9))
    B1=[(-20,-26.5),(-13.5,-22.2),(-3.5,-23),(11.7,-33.4),(20,-32.6),(20,-26),(13,-21),(1.4,-10),(-.6,-3.6),(-.6,4),(-30,4),(-27,-10)]
    B2=[(23.4,-28.6),(26,-26.5),(35.4,-7.5),(34.4,4),(21.4,4),(18.2,-7.5),(18.2,-16.6),(15.4,-20.4),(20,-26)]
    for i,B in enumerate((B1,B2)):
        q=' '.join(f'{x},{y}' for x,y in B);b+=f'<clipPath id="b{i}120"><polygon points="{q}"/></clipPath>'+poly(B,'#c0c5c9',.9)+f'<g clip-path="url(#b{i}120)">{stripes("#e2e4e6",4.6)}</g>'+poly(B,'none',.9)
    for x,y in((-1,-17.8),(23.5,-18.4),(31.2,-11.5),(21.4,-8)):b+=C_(2.1,'#e4e6e8',.5,x,y)+C_(1.3,'#8e2f6b',.4,x,y)
    for x,y in((-19.8,-28.6),(15.6,-30),(-20.7,-6.9)):b+=C_(2.6,ML,.7,x,y)+f'<path d="M{x-1.9} {y+1.2}L{x+1.9} {y-1.2}" stroke="{INK}" stroke-width=".8" fill="none"/>'
    for x,y,wd in((-7,-20.2,20),(-11.5,-12.4,7),(-5,-10.4,17),(-9,-2.6,12)):b+=bar(x,y,wd,1.2,GO,-28)     # gold-coloured engraved lines
    b+=bar(-28.5,-27.5,30,1.5,GO,-47)                                             # engraved signature on the plate
    # winding weight: gold in a silver colour, engine-turned with a fan of crossing curves, a smooth edge and a smooth plate in the middle
    b+=f'<path d="M{cx-R} {cy}A{R} {R} 0 0 0 {cx+R} {cy}Z" fill="#dfe2e4" stroke="{INK}" stroke-width="1.2"/><clipPath id="r120"><path d="M{cx-38} {cy+1}A38 38 0 0 0 {cx+38} {cy+1}Z"/></clipPath><g clip-path="url(#r120)"><path d="'
    for sg in(-1,1):
        for k in range(48):
            L=[]
            for i in range(5):
                q=16+22*i/4;a=k*7.5+sg*52*log(q/16);L.append(f'{f(cx+q*cos(D(a)))} {f(cy+q*sin(D(a)))}')
            b+='M'+'L'.join(L)
    b+=f'" fill="none" stroke="#8e9499" stroke-width=".45"/></g><path d="M{cx-38} {cy+1}A38 38 0 0 0 {cx+38} {cy+1}" fill="none" stroke="#9aa0a4" stroke-width=".7"/>'
    b+=f'<path d="M{cx-16.5} {cy}A16.5 16.5 0 0 0 {cx+16.5} {cy}Z" fill="#cfd3d6" stroke="{INK}" stroke-width=".8"/>'+arcbar(12.4,238,122,2,G,cx,cy)
    b+=C_(8,'#dfe2e4',.9,cx,cy-.6)+C_(2.7,MD,.6,cx,cy-.6)+'</g>'+C_(51.3,'none',1.2)
    write_back(120,[2,3],b,F,before=lining);sheet(120,parts)
