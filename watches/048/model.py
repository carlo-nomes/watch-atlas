# Patek Philippe 2499, first series. Case radius 72 units = 18.1 mm, so 1 mm = 3.98 units. Thickness about 12.8 mm = 51 units (estimate).
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'041'))
from more import *
F=Front('048/front.svg');M,ML,MD,DARK,EDGE,LINING='#d9b45c','#f0d894','#ab8432','#3a2320','#2a1613','#d8d2c8';R=72
parts=[
 body(circle(R),[(-11,0),(-7,1.4),(-5.6,4),(-5.4,7.5)],M,bottom=M),    # flat pressed-on back
 body(circle(R),[(-5,7.5),(-4,8.5),(-4,23)],M),
 body(circle(R),[(-3,23),(-.7,24.4),(0,27),(-.8,31.5),(-3.8,35.6),(-9.2,38)],M,cap=M,lines=(24.4,),layer=1), # high rounded ring
 body(circle(62.8),[(0,38),(-.3,41.5),(-3,46),(-10,49.4),(-25,51)],'#cfe3ee',s=1.2,layer=1,views=('left','right','top','bottom'),bias=5),
 art(F,(30,133),37.2,circle(66),37.6,M),
 rod(90,66,75,7,15.5,MD,MD),rod(90,73,88,13.3,15.5,M,ML,ridges=26,cap_ring=.76),
]
parts[4]=art(F,(31,133),36,circle(62.8),38,'#ece6d6')
for v in(-1,1):parts+=[block(90,62,69.5,6.4,12.5,19.5,MD,MD,at_xy=(0,v*32.5)),block(90,68,76.5,10,11,21,M,ML,at_xy=(0,v*32.5))]
out=lerp([(43,56),(58,51),(70,47),(80,44.4),(87,43)]);inn=lerp([(43,33),(60,33),(87,34)])
top=[(43,23)]+smooth([(52,23.4),(62,21.6),(72,15.6),(80,7),(86,-3),(88.6,-9)]);low=smooth([(87,-13),(83,-13),(78,-8.5),(70,-1.4),(60,4.6),(52,7)])+[(43,8)]
parts+=lugs(top+low,inn,out,M,'#cfa850',MD,crease=(0,len(top)-1,len(top)))
zt=lerp(top)
for h in(-1,1):
    for v in(-1,1):parts.append(line3([(h*x,v*d,zt(d)) for x,d in((39,87),(39.6,76),(42,66),(45,58))],1.5,MD,(h*44,v*64,6),None,.4,0,(0,v*.4,1)))
curve=smooth([(74.4,-6),(74.8,-3),(76.4,-.9),(80,0),(85,-1.2),(93,-5.2),(103,-12),(113,-20.4),(124,-31),(138,-46)])
parts=Band(curve,lerp([(72,31),(144,29)]),8.6,DARK,EDGE,LINING,F,(1,6)).parts()+parts
if __name__=='__main__':sheet(48,parts)
