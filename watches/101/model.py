# Seikosha Laurel, 1913. Case 29.6 mm = 132 units, so 1 mm = 4.46 units. Thickness about 8.5 mm = 38 units (estimate, no listed size).
# The front comes from draw.py. Side after an angled photo and a photo with the back open; back: plain hinged silver cover.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
M,ML,MD='#b9babb','#d6d7d6','#8f9193';LE,LD,LI='#a98a55','#8a6d3e','#b99c6c'
F=Front('101/front.svg');N=len(F.kids)-1
parts=[body(circle(64),[(-34,0),(-18,.8),(-7,2.6),(-1.5,5),(0,7)],M,bottom=M,bias=-6),             # domed hinged back
 body(circle(66),[(-2,6.5),(-.4,10),(0,14),(-.6,18),(-2.4,21)],M,s=1.5,bias=-3),                    # rounded case side
 body(circle(62.6),[(1,20.5),(0,23.5),(-1.6,25.6),(-3.8,26.6)],ML,cap=ML,layer=1),                  # rounded ring
 flat(F,(17,N),26.6),
 body(circle(58.8),[(0,26.6),(-2,30),(-8,33.6),(-20,36.4),(-38,37.6)],GL,s=1.1,layer=1,views=SIDES,bias=5), # domed glass
 turned_part(90,[(64,3.4),(67.6,3.4),(67.9,9.4),(70,11.8),(74,12.5),(78,11.8),(80.4,9),(81.4,4.4)],13.5,M,ML,ridges=16,rr=(68.4,80,12.3),ring=.3),
 block(288,63.5,68.4,6.4,6,20,MD,MD),block(251,63.5,68.4,6.4,6,20,MD,MD)]
WZ=9.5
def wire(V,v): # wire loop that swings in a tube on the case edge
    H=[(19,70.4,WZ),(22.8,71,WZ),(24.4,74.6,WZ),(24.4,85,WZ),(23.2,88,WZ),(20.6,89,WZ)];Q=H+[(-x,y,z) for x,y,z in H[::-1]]
    p=pd([V.pr(x,v*y,z) for x,y,z in Q],False);return path(p,s=4.4)+path(p,s=2.2,c=ML)
for v in(-1,1):
    parts.append(Part([],(0,v*72,WZ-4),None,lambda V,v=v:wire(V,v)))
    parts.append(body([(-20,v*69-2.7),(20,v*69-2.7),(20,v*69+2.7),(-20,v*69+2.7)],[(0,WZ-2.7),(0,WZ+2.7)],M,cap=M,s=1.3,at=(0,v*70,WZ)))
parts.append(body([(65*sin(D(a)),-65*cos(D(a))) for a in(136,121,106)]+[(68.4*sin(D(a)),-68.4*cos(D(a))) for a in range(110,133,4)],[(0,6.6),(0,8.4)],MD,cap=MD,s=1.2,at=(57,34,7)))
curve=smooth([(78.5,12.4),(84,13.4),(90,12.6),(98,8.6),(110,-1),(124,-15),(142,-38)])
parts+=Band(curve,21.4,4.2,LE,LD,LI,F,(4,6),close=False).parts()
if __name__=='__main__':
    a='<g transform="scale(-1 1)">'+F.xml([0,1,2,3])+'</g>'
    for v in(-1,1):a+=poly([(-21.4,v*78.5),(21.4,v*78.5),(21.4,v*146),(-21.4,v*146)],LI,2)
    b=C_(66,M,2)+C_(63.4,ML,1)+C_(59.5,'none',.7,c=MD)+C_(36,'none',.6,c='#c6c7c7')
    write_back(101,[7,8,9,10,11,12,13,14],b,F,before=a);sheet(101,parts)
