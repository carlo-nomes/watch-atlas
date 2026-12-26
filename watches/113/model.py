# Heuer Carrera 1158 CHN (1970). 149.6 units = 38 mm, so 1 mm = 3.93 units. About 14 mm thick with the glass = 55.5 units (measured on straight side photos of one black-date watch at OnTheDash).
# The front comes from draw.py. Side and back after the straight photos of the black-date watch 241006 at OnTheDash.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'091'))
from common import *
G,GL,GD='#d6ae57','#f0d592','#9c7430'
F=Front('113/front.svg');N=len(F.kids)-1;O=pts(F,14);w=contour(O)
parts=[body(circle(68),[(-6,0),(-3.4,.6),(0,7),(0,10.4)],GL,bottom=G,bias=-30),                                 # screwed back with a sloped edge
 body(circle(68.6),[(-1,10.4),(-1,11.2),(0,11.6),(0,23)],G,bias=-26),                                   # recessed round step under the case
 body(circle(73.6),[(0,36),(0,42.6),(-1.2,44),(-7.6,45)],GL,cap=GD,layer=1),                           # polished ring
 body(circle(65),[(0,44.5),(-.5,48),(-3.5,51.4),(-12,54.2),(-32,55.5)],'#cfe3ee',s=1.1,layer=1,views=SIDES,bias=5),
 flat(F,(16,N),44.8),
 turned_part(270,[(72,8.5),(75,8.5),(75,11.4),(82.4,11.4),(84.2,9.2)],27,G,GL,s=1.2,ridges=24,rr=(75,82.4,11.4),lw=.8)]
for a in(59.5,120.5):parts+=[turned_part(a,[(68,4.4),(78.5,4.4)],27,GD,GD),turned_part(a,[(77.4,7),(85,7),(86.6,5.4)],27,G,GL,n=10,phase=pi/10,ridges=10,rr=(77.4,85,7))]
top=[(0,42.5),(30,42.3),(43,41),(55,39),(66,36),(76,32),(84.8,27.5)];low=[(0,23),(30,22.6),(55,20.5),(70,17.5),(84.8,13.7)]
parts+=plank2(top,low,38.5,w,w,G,G,GD)
parts.append(body([(x,y) for x,y in rrect(39,70.8,1)],[(0,23),(0,40)],G,cap=G,bias=-2))                # body between the two sides
curve=smooth([(71.2,21),(72,24.5),(75,26),(80,25.6),(88,21.5),(97,13),(108,0),(124,-22)])
half=table([(71,38),(90,38),(146,33.8)])
class Mesh(Band):
    def svg(s,V,v):  # the many links share one path, which keeps the file small
        out='';last=None
        for m in re.split(r'(<path [^>]*/>)',super().svg(V,v)):
            q=re.fullmatch(r'<path d="([^"]*)"( [^>]*#5c4117[^>]*/>)',m)
            if q:
                L=[[float(t) for t in k.split()] for k in re.findall(r'[ML]([^MLZ]+)',q[1])];n=lambda t:('%.1f'%t).rstrip('0').rstrip('.').replace('-0.','-.').replace('0.','.',1) if abs(t)<1 else ('%.1f'%t).rstrip('0').rstrip('.')
                g=f'M{n(L[0][0])} {n(L[0][1])}l'+' '.join(f'{n(y[0]-x[0]) or 0} {n(y[1]-x[1]) or 0}' for x,y in zip(L,L[1:]))+'z';g=g.replace(' -','-')
                if last and last[1]==q[2]:last[0]+=g
                else:
                    if last:out+=f'<path d="{last[0]}"{last[1]}'
                    last=[g,q[2]]
            elif m:
                if last:out+=f'<path d="{last[0]}"{last[1]}';last=None
                out+=m
        return out
parts+=Mesh(curve,half,8,'#7f5c22',G,None,F,[1,4]).parts()
if __name__=='__main__':
    # bracelet from behind: same woven links, folded around a gold tube in the notch; the screwed back with its sloped edge and six notches fills almost the whole case
    c=''
    for i in range(6):c+=f'<g transform="rotate({i*60})"><rect x="-3" y="-64" width="6" height="5.6" fill="{GD}" stroke="{INK}" stroke-width="1"/></g>'
    b=C_(68,GL,1.6)+C_(62,G,1.2)+c+''.join(f'<rect x="-37.4" y="{min(v*72.4,v*80.4)}" width="74.8" height="8" rx="1.6" fill="{G}" stroke="{INK}" stroke-width="1.4"/>' for v in(-1,1))
    dark=''.join(poly([(-38,v*69),(38,v*69),(38,v*77),(-38,v*77)],'#7f5c22',1.6) for v in(-1,1))
    write_back(113,(0,14),b,F,before=dark);sheet(113,parts)
