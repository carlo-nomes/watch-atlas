# A. Lange & Söhne Datograph 403.035. Case 140 units = 39 mm, so 1 mm = 3.59 units. 12.8 mm thick = 46 units.
# The front comes from draw.py. Back after a straight dealer photo: ring with six screws, glass, hand-wound stopwatch movement.
import sys,os,json;V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path[:0]=[V+"/115",V+"/081"]
from h import *
I=json.load(open(V+'/115/idx.json'));F=Front('115/front.svg')
M,ML,MD='#c6c9cd','#e3e5e7','#9fa4a9'
top=[(40,25.5),(52,25.5)]+smooth([(56,25.5),(64,24),(72,20),(79,14),(83.5,9.5)]);low=smooth([(83.5,2.5),(79,3),(72,7),(64,11),(56,12.5)])+[(40,12.5)]
art=sorted(set(I['open']+I['dial']+I['date']+I['subs']+I['hands']))
parts=[
 body(circle(68.8),[(-3,0),(-1.2,1.2),(0,5)],ML,bottom=ML,bias=-22),                               # screwed back ring with glass
 body(circle(70),[(-.8,5),(0,6.5),(0,26),(-.6,27.5)],M,bias=-20,lines=(8,24.5)),                   # brushed middle between two polished edges
 body(circle(69.4),[(0,27.5),(0,31),(-2.2,33.5),(-2.8,36.5),(-7.4,39.6),(-10.1,40.4)],ML,cap=ML,layer=1),   # wide stepped ring
 fl(F,art,40.5),
 body(circle(59.3),[(0,40.2),(-1.2,43.4),(-6,45.4),(-18,46)],GL,s=1.1,layer=1,views=SIDES,bias=5),  # domed glass
 turned_part(90,[(66,4),(70.6,4),(70.8,11.8),(80.4,11.8),(81.6,10.6)],17,M,ML,ridges=24,rr=(71,80.4,11.8),bias=-3,ring=.7)]
for a in(60,120):parts+=[block(a,66,76.6,18,10.5,23.5,M,ML,bias=-3)]
parts.append(block(290,66,73.8,17,12.5,22.5,M,ML,bias=-4))                                        # flat date button at 10
parts+=lugs(top+low,36.3,lin([(40,49.6),(54.6,49.6),(74,46.6),(82.3,45.6),(83.5,44.6)]),ML,M,MD,crease=(0,len(top)-1,len(top)))
parts+=strap(72.5,8,36.3,9,'#26282e','#15161a','#d9d3cf',F,I['band'])
if __name__=='__main__':
    from movement import art
    a=C(69.4,M,1.6)+C(68.6,ML,1.2)
    for k in(0,45,135,180,225,315):a+=screw(100+63*sin(D(k)),140-63*cos(D(k)),2.6,35+50*k,SL,.9)          # six screws, not evenly spaced
    for p,q in((-121,-58),(62,117),(193,213),(148,166)):a+=arcbar(63,p,q,2,MD)
    a+=art()
    back(115,' '.join(map(str,I['band'][:1]+I['band'][2:3])),lining(36.3,72.5,9,'#d9d3cf','#2a2c31'));s=open(HERE+'/115/back.svg').read()
    back(115,' '.join(map(str,I['lugs']+I['pushers']+I['crown'])),a);t=open(HERE+'/115/back.svg').read()
    open(HERE+'/115/back.svg','w').write(s.replace('</svg>','')+re.sub(r'^<svg[^>]*>','',t));sheet(115,parts)
