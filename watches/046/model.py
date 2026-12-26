# Timex Ironman 8-Lap. Case width 140 units = 39 mm, so 1 mm = 3.6 units. Thickness 10.5 mm = 39 units.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'041'))
from more import *
F=Front('046/front.svg');G=col(F,11);GD,GL='#6b6962','#a5a49d';STEEL='#c9cbca'
O=F.outline(11,220)
P=[Polygon(F.outline(i,160)).buffer(.3) for i in(14,13,15)];U=unary_union(P);U=max(U.geoms,key=lambda g:g.area) if hasattr(U,'geoms') else U
K=resample(list(U.exterior.coords)[:-1],300)
bl=[(x,y) for x,y in F.outline(6,60)];br=[(x,y) for x,y in F.outline(8,80)]
parts=[
 body(O,[(-10,0),(-9.4,.8),(-9.4,4.4)],STEEL,bottom=STEEL),           # steel plate with four screws
 solid([(inset(O,-3),4.4),(O,8),(O,26),(inset(O,-3.4),30.5)],G,cap=G,bottom=GD),   # resin case
 solid([(br,7),(br,25)],G,cap=G,at=(67,0,16),s=1.4),                    # bump on the right with two buttons
 solid([(bl,8),(bl,24)],G,cap=G,at=(-64,23,16),s=1.4),                 # bump on the left with the orange button
 solid([(K,30.5),(K,35.5),(inset(K,-1.4),37.2)],'#1c1d20',cap='#141518',layer=1), # black front plate
 art(F,(14,68),37.2),
 prism([(-32,11),(-30,9),(-21,9),(-19,11),(-19,18),(-21,20),(-30,20),(-32,18)],72,75.4,'#3b3a37','#54534e',s=1.2),
 rod(90,71,74.4,4.2,15,'#3b3a37','#54534e',at_xy=(0,27),s=1.2),
 prism([(6,13),(9,10.5),(31,10.5),(34,13),(34,18),(31,20.5),(9,20.5),(6,18)],-69,-75.6,'#e09018','#e09018',s=1.3),
]
for h in(-1,1):
    for v in(-1,1):parts.append(prism([(v*d,z) for d,z in((66,24),(73,24),(84,8),(83.5,2),(66,4))],h*35,h*44.6,G,G,GD,s=1.4,bias=-50))
curve=smooth([(68,24),(72,23.8),(79,21.4),(88,15.6),(99,6.6),(111,-5),(124,-19),(136,-33)])
B=Band(curve,lerp([(66,44.8),(144,43.2)]),9.5,'#26282b','#1e2022',None,F,(0,5),close=False)
parts=B.parts()+joints(B,[86,95,104,113,122],1,'#0b0c0d')+parts
if __name__=='__main__':sheet(46,parts)
