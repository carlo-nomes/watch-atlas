# First Grand Seiko (calibre 3180, case J14070). Case 35 mm = 138 units, so 1 mm = 3.94 units. 11.4 mm thick with the domed glass = 45 units.
# The front comes from draw.py. Side after two straight dealer photos, back after the Phillips photo: plain domed snap back with a round medallion.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
G,GL_,GD,GE='#d7b15c','#edd391','#b08a3c','#8f6d2a';S,SE,LI='#6f4a33','#553726','#a89c8c'
F=Front('054/front.svg');w=contour(pts(F,9));N=len(F.kids)-1
top=[(0,19),(46,19)]+smooth([(52,18.4),(61,15.5),(70,10.5),(78,5),(84.5,-.5)])
low=[(0,8),(50,8)]+smooth([(57,7),(66,3.6),(76,-1),(84.2,-4)])
parts=[body(circle(66),[(-42,0),(-26,.8),(-12,2.6),(-4,5.4),(0,8.5)],G,bottom=G,bias=-6),      # smooth domed snap back
 body(circle(67.5),[(0,8),(0,17)],G,s=1.5,bias=-3),                                            # low upright case side
 body(circle(69),[(-1.5,16.5),(0,18),(0,20),(-2,24),(-4.6,27)],GL_,cap=GL_,layer=1),          # slim sloping ring
 flat(F,(12,N),27),
 body(circle(64.4),[(0,27),(-.6,32),(-3.5,38),(-11,42.6),(-28,45)],GL,s=1.1,layer=1,views=SIDES,bias=5), # tall domed plastic glass
 turned_part(90,[(66,3.2),(70,3.2),(70.3,7.4),(71.2,8.4),(75,8.4),(77.4,6.8),(78.6,3.6)],10.5,G,GL_,ridges=22,rr=(71.2,75,8.4),ring=.5)]
parts+=plank2(top,low,35.5,w,w,GL_,G,GD)
curve=smooth([(66.5,.5),(68,4.6),(72,5.8),(79,3.6),(88,-2.4),(98,-10.5),(110,-21.5),(124,-36),(142,-58)])
parts+=Band(curve,35.3,4.2,S,SE,LI,F,(0,5)).parts()
if __name__=='__main__':
    # underside of the strap: pale lining, the brown leather folded round the pin, one short stitch at each corner
    a=strap_back(66.5,lambda d:35.5,LI,S,9)
    for v in(-1,1):a+=f'<path d="M-30.5 {v*79}V{v*86}M30.5 {v*79}V{v*86}" fill="none" stroke="{SE}" stroke-width="1.1" stroke-linecap="butt"/>'
    # plain polished domed back, a thin seam at the edge, and the round medallion as a plain disc
    b=C_(69,G,2)+C_(66,G,1.3)+C_(63.2,GL_,.8,c=GE)+C_(26.5,GD,1.3)+C_(25,'#c7a566',.7,c=GE)
    write_back(54,[6,7,8,9],b,F,before=a);sheet(54,parts)
