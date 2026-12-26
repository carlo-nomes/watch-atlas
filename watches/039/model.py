# Tudor Submariner 7928. Case 148 units = 39 mm, so 1 mm = 3.8 units. Thickness 12 mm = 46 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'031'))
from extra import *
M,ML,MD,DK='#acadae','#cfcfcd','#7d7f82','#4c5056'
F=Front('039/front.svg')
side=table([(0,73),(15,72.4),(28,68),(47,62),(64,55.5),(80,51.5),(86,50),(89,48.5),(90,46)])
top=[(0,18.5),(48,18.5)]+smooth([(52,18.4),(64,17.4),(76,15),(84,12),(88.6,8.5),(90,4)])
low=[(0,1),(60,1),(72,0),(84,-1.5),(89.6,-.5)]
parts=[body(circle(65),[(-8,-7),(-5,-6),(-1,-2.5),(0,1)],ML,bottom=ML),body(circle(72.6),[(0,1),(0,18.5)],M,s=1.7,bias=-1),
 body(circle(66),[(0,18.5),(0,21)],MD,layer=1,s=1.2),
 body(circle(72),[(-2,20.5),(0,22),(0,26.5),(-3,28.5),(-5,29.5)],ML,cap=ML,layer=1,knurl=74,line=DK,s=1.5),
 body(circle(56),[(0,29.5),(-.5,33),(-4,36),(-14,38),(-28,39)],'#cfe3ee',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 flat(F,[8],28.6),flat(F,(9,18),29.6),flat(F,(19,47),29.6),
 turned_part([(70,7.4),(75.5,7.4),(76,10.6),(86.6,10.6),(88,9.4)],9.6,side=ML,cap=ML,ridges=22,cap_r=.74,line=DK)]
G0=[(58,-42),(77.5,-22),(78,-19),(70,-11),(62,-11)]
for v in(-1,1):parts.append(solid(clockwise([(x,v*y) for x,y in G0]),2,17,M,ML,at=(66,v*-20,9)))
parts+=rails(top,low,37,side,ML,M,MD)+[pin_holes(82,4,50.6,1.6)]
half=table([(56,37),(90,37),(143,33.8)])
b=Band([(58,17.5),(66,16.8),(76,14.6),(84,11.6),(90,8)]+[(90+d,8-.6*d-.006*d*d) for d in range(4,56,4)],half,7.5,M,M,None,F,[0,1],s_=1.6)
b.sh=[q for q in b.sh if not(q[1] and max(abs(x) for x,y in q[0])>38.5)]
parts+=band_parts(b,(90,104,122.5))
def rivets(b,ds,r=2.2):
    """domed rivet heads on the edge of the bracelet, one at every joint, as on the dealer's side photo"""
    E=Polygon(b.C+b.IN()[::-1]).buffer(-.5)
    def one(v):
        def fn(V):
            h=1 if V.v[0]>.01 else -1 if V.v[0]<-.01 else 0;o=''
            if h:
                for d in ds:
                    dz=(b.z(d+1)-b.z(d-1))/2;l=hypot(1,dz);c=(d+dz/l*b.t/2,b.z(d)-b.t/2/l)
                    for q,fill,w in((r,ML,.9),(r*.45,'#e4e4e2',0)):
                        g=Point(c[0]-(r-q)*.3,c[1]+(r-q)*.3).buffer(q,12).intersection(E)
                        if not g.is_empty and g.geom_type=='Polygon':o+=path(pd([V.pr(h*b.half(y),v*y,z) for y,z in list(g.exterior.coords)[:-1]]),fill,w,DK if w<1 and fill!=ML else INK)
            return o
        m=(b.C[0][0]+b.end)/2;return free(fn,(0,v*m,b.z(m)),bias=.02)
    return [one(-1),one(1)]
parts+=rivets(b,(95.5,108,122.5))  # the first one sits just clear of the lug tip, as on the photo
if __name__=='__main__':
    o=C_(68,M,1.7)+C_(65,ML,1.1)+C_(50,M,1.4)+ticks(46.8,49.6,130,.8,DK)+C_(46.2,'#bfc0c0',1)
    o+=''.join(arcbar(40,a,e,3.4,DK) for a,e in((-68,-26),(-19,28),(36,66),(74,90),(98,128),(142,172),(182,246)))+arcbar(40,258,264,3.4,DK)
    e=''.join(f'<g transform="scale(1 {v})">'+poly([(-36,80),(36,80),(36,90),(-36,90)],ML,1.3)+poly([(-36.5,84)]+[(x,78-6*(1-(x/36)**2)) for x in range(-36,37,6)]+[(36.5,84),(28,86),(-28,86)],M,1.2)+'</g>' for v in(1,-1))
    write_back(39,[0,1,2,4,5,6,7],e+C_(72,M,2)+o,F)
    sheet(39,parts)
