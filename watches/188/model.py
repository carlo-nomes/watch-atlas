# All numbers are in spec.yaml, except the bracket that locks the ring (as solid bars) and the teeth of the ring in the side views.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
from math import sin,cos,radians
parts=make(__file__)
def edge_(V):
    d=''
    for i in range(120):
        a=radians(3*i);x,y=sin(a),-cos(a)
        if dot((x,y,0),V.v)>.25:d+=pd([V.pr(73*x,73*y,32),V.pr(73*x,73*y,36.4)],False)
    return path(d,s=.6)
parts.append(free(edge_,(0,0,300),('left','right','top','bottom'),bias=40))
t_=free(edge_,(0,0,38),TURN,bias=200);t_.layer=1;parts.append(t_)
# the bracket: a frame over the ring whose outer end folds down to the case beside the crown, with cut corners (level photo 4: top at 41)
inner_=[(60.4+1.3*(1-(y/17.2)**2),y) for y in(17.2,11,5.5,0,-5.5,-11,-17.2)]
arms_=[(inner_+[(62.6,-14.6),(63.4,-7),(63.8,0),(63.4,7),(62.6,14.6)],39)]
arms_+=[([(60.4,-17.2),(72.8,-17.2),(71,-14.6),(62.4,-14.6)],39),([(60.4,17.2),(72.8,17.2),(71,14.6),(62.4,14.6)],39)]
for o_,lo in arms_+[([(72.8,-17.2),(77.2,-13),(77.2,13),(72.8,17.2),(71,14.6),(71,-14.6)],25)]:
    b_=solid([(o_,lo),(o_,41)],'#d6d3cd','#e8e6e1',1.1,bias=260);b_.layer=1;b_.views=('top','bottom')+TURN;parts.append(b_)
wall_=solid([([(71,-17.2),(77.2,-13),(77.2,13),(71,17.2)],25),([(71,-17.2),(77.2,-13),(77.2,13),(71,17.2)],41)],'#d6d3cd','#e8e6e1',1.1,bias=-1);wall_.views=('right',);parts.append(wall_)
fold_=free(lambda V:''.join(path(pd([V.pr(77.2,y,25),V.pr(77.2,y,41)],False),s=.7) for y in(-13,13)),(77.2,0,33),('right',),bias=0);parts.append(fold_)
def frame_(V):
    top=pd([V.pr(x,y,41) for x,y in inner_[::-1]+[(72.8,17.2),(77.2,13),(77.2,-13),(72.8,-17.2)]]);hole=pd([V.pr(x,y,41) for x,y in((62.6,-14.6),(63.4,-7),(63.8,0),(63.4,7),(62.6,14.6),(70.4,14.6),(71.6,7),(72,0),(71.6,-7),(70.4,-14.6))])
    return path(top+' '+hole,'#e8e6e1',1.1).replace('<path ','<path fill-rule="evenodd" ',1)
top_=free(frame_,(0,0,41),TURN,bias=900);top_.layer=2;parts.append(top_)
# seen from behind, the ring sticks out a little past the case and lies behind it
import watch as W_
back_=W_.write_back
W_.write_back=lambda *a,before='',**k:back_(*a,before=before+'<circle r="73" fill="#a5a29b" stroke="#15171c" stroke-width="1.3"/><path d="M-70 -17.2H-72.8L-77.2 -13V13L-72.8 17.2H-70z" fill="#77746e" stroke="#15171c" stroke-width="1.1"/>',**k)
if __name__=='__main__':finish(__file__,parts)
