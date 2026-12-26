# New front of the Calibre 101 after the photo of Sotheby's lot 167 (24.5 x 5.5 mm): 1 mm = 8 units.
import os
from math import sin,cos,radians
K='#15171c';G1,G2,G3='#dadbdc','#c6c9cb','#b0b4b7';o=[]
X=[(-22,-7.6),(-7.6,7.6),(7.6,22)]
def link(c,y0,y1):
    a,b=X[c];return f'<rect x="{100+a:g}" y="{140+y0:g}" width="{b-a:g}" height="{y1-y0:g}" rx="1" fill="{(G1,G2,G1)[c]}" stroke="{K}" stroke-width="1.3"/>'
top,bot=-98,98
A=[-33-38*2.5+38*k for k in range(-2,9)];B=[-33-38*2+38*k-0 for k in range(-2,8)]
def col(c,lo,hi):
    J=[y for y in (A if c==1 else B) if lo<y<hi and not(c!=1 and y==-33)];P=[lo]+J+[hi];return [link(c,p,q) for p,q in zip(P,P[1:])]
for c in(0,1,2):o+=col(c,-146,top)
for c in(0,1,2):o+=col(c,bot,146)
print('band 0 -',len(o)-1)
o.append(f'<rect x="78" y="42" width="44" height="196" rx="1" fill="{G1}" stroke="{K}" stroke-width="2"/>');print('case',len(o)-1)
n0=len(o)
for c in(0,1,2):o+=col(c,top,bot)
o.append(f'<path d="M78 42H122M78 238H122" fill="none" stroke="{K}" stroke-width="2.2"/>')
o.append(f'<rect x="78" y="42" width="44" height="196" rx="1" fill="none" stroke="{K}" stroke-width="2"/>')
print('links',n0,len(o)-1);n1=len(o)
cy=107
o.append(f'<rect x="81" y="{cy-19}" width="38" height="38" rx="1" fill="{G3}" stroke="{K}" stroke-width="1.5"/>')
o.append(f'<rect x="83.5" y="{cy-16.5}" width="33" height="33" fill="#efeee8" stroke="{K}" stroke-width="1"/>')
for i in range(12):
    a=radians(30*i);dx,dy=sin(a),-cos(a);R=14.6/max(abs(dx),abs(dy))
    if i%3==0:
        px,py=-dy,dx;o.append(f'<polygon points="{100+dx*R+px*1.9:.1f},{cy+dy*R+py*1.9:.1f} {100+dx*R-px*1.9:.1f},{cy+dy*R-py*1.9:.1f} {100+dx*(R-4.6):.1f},{cy+dy*(R-4.6):.1f}" fill="#23262c"/>')
    else:o.append(f'<path d="M{100+dx*R:.1f} {cy+dy*R:.1f}L{100+dx*(R-5):.1f} {cy+dy*(R-5):.1f}" fill="none" stroke="#23262c" stroke-width="1"/>')
def hand(a,L,w):o.append(f'<path d="M-1.2 0L{-w} {-L*.62:.1f}L0 {-L}L{w} {-L*.62:.1f}L1.2 0Z" transform="translate(100 {cy}) rotate({a})" fill="#2c549c" stroke="{K}" stroke-width=".5" stroke-linejoin="round"/>')
hand(-52,9,2);hand(50,13,1.9)
o.append(f'<circle cx="100" cy="{cy}" r="3.4" fill="#2c549c" stroke="{K}" stroke-width=".6"/>');o.append(f'<circle cx="100" cy="{cy}" r=".9" fill="#c6c9cb"/>')
print('dial',n1,len(o)-1)
H=os.path.dirname(os.path.abspath(__file__))
open(H+'/front.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" stroke-linejoin="round">'+'\n'.join(o)+'</svg>')
