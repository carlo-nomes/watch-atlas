"""Vianney Halter Antiqua front, drawn again: places and sizes measured on a straight front photo, colours from photos of a pink gold one"""
import os,re
from math import sin,cos,radians as D
H=os.path.dirname(os.path.abspath(__file__));old=open(H+'/front.orig.svg').read();I='#15171c'
G1,G2,G3='#d79f7c','#ecc3a5','#ab7552';RV='#f1f2f3';K='#1c1d22';B='#2d57b4'
defs=old[old.index('<defs>'):old.index('</defs>')+7]
f=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
o=[defs]
def rv(x,y,r=1.7):return f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{RV}" stroke="{I}" stroke-width=".7"/>'
for v in(1,-1):                                     # 1 2 strap
    t='' if v==1 else ' transform="rotate(180 100 140)"'
    o.append(f'<g{t}><path d="M64.5 -4H135.5V64Q135.5 67 132 67H68Q64.5 67 64.5 64Z" fill="#5a3524" stroke="{I}" stroke-width="2"/><path d="M64.5 -4H68.5V66L66 66Q64.5 66 64.5 64ZM135.5 -4H131.5V66L134 66Q135.5 66 135.5 64Z" fill="#432516"/><path d="M78 -4V44M122 -4V44M78 8Q100 11 122 8M78 26Q100 23 122 26M78 44Q100 47 122 44M99 8V26M101 44V52M68.5 16H78M68.5 35H78M122 18H131.5M122 37H131.5M66 52H134" fill="none" stroke="#432516" stroke-width="1.3"/></g>')
for v in(-1,1):                                     # 3 4 plates at the ends of the strap pin
    s='<g>'
    for h in(1,-1):
        a=100+h*37;b=100+h*43;x=min(a,b);s+=rv(100+h*44,140+v*77.5,1.9)+f'<rect x="{x}" y="{f(140+(v*77.5)-8.5)}" width="6" height="17" rx="1" fill="{G1}" stroke="{I}" stroke-width="1.6"/>'
    o.append(s+'</g>')
for v in(-1,1):o.append(f'<circle cx="100" cy="{f(140+v*70)}" r="15.3" fill="{G2}" stroke="{I}" stroke-width="1.8"/>')  # 5 6 lobes
s=f'<g><rect x="164" y="134" width="6" height="12" fill="{G3}" stroke="{I}" stroke-width="1.2"/><rect x="168.5" y="131.5" width="3" height="17" rx="1" fill="{G1}" stroke="{I}" stroke-width="1.4"/><rect x="171.5" y="133.6" width="7.4" height="12.8" rx="1" fill="{G1}" stroke="{I}" stroke-width="1.6"/>'
for x in(173.2,177):
    for y in(134.6,138.2,141.8,145.4):s+=f'<circle cx="{x}" cy="{y}" r="1.1" fill="{RV}" stroke="{I}" stroke-width=".4"/>'
o.append(s+'</g>')                                   # 7 crown
o.append(f'<circle cx="100" cy="140" r="67" fill="{G2}" stroke="{I}" stroke-width="2"/>')  # 8 plate
o.append('<g>'+''.join(rv(100+x,140+y,2.3) for x,y in((-22.3,-54),(-57.2,11.3),(55,17.5),(18.5,55)))+'</g>') # 9
def port(cx,cy,R,r,q,n,dial):
    s=f'<g><circle cx="{cx}" cy="{cy}" r="{R}" fill="{G1}" stroke="{I}" stroke-width="1.8"/>'
    rr=(R+r)/2;s+=''.join(rv(cx+rr*sin(D(360*i/n)),cy-rr*cos(D(360*i/n)),1.6) for i in range(n))
    s+=f'</g>\n<g><circle cx="{cx}" cy="{cy}" r="{r}" fill="{G2}" stroke="{I}" stroke-width="1.2"/><circle cx="{cx}" cy="{cy}" r="{q}" fill="{dial}" stroke="{I}" stroke-width="1.1"/></g>'
    o.append(s)
L=lambda cx,cy,r0,r1,n,w,sk=0,c=K:'<path d="'+''.join(f'M{f(cx+r0*sin(D(360*i/n+sk)))} {f(cy-r0*cos(D(360*i/n+sk)))}L{f(cx+r1*sin(D(360*i/n+sk)))} {f(cy-r1*cos(D(360*i/n+sk)))}' for i in range(n))+f'" fill="none" stroke="{c}" stroke-width="{w}"/>'
def T(cx,cy,r,t,a,fs):return f'<text transform="translate({f(cx+r*sin(D(a)))} {f(cy-r*cos(D(a)))}) rotate({f(a if a<=90 or a>=270 else a-180)})" y="{f(fs*.35)}" font-family="Georgia, Times New Roman, serif" font-size="{fs}" font-weight="bold" text-anchor="middle" fill="{K}">{t}</text>'
def hand(cx,cy,a,l,w):return f'<g transform="translate({cx} {cy}) rotate({a})"><path d="M0 {-l}L{f(w*.35)} {f(-l*.62)}Q{w} {f(-l*.42)} {f(w*.4)} {f(-l*.25)}L{f(w*.45)} 0H{f(-w*.45)}L{f(-w*.4)} {f(-l*.25)}Q{-w} {f(-l*.42)} {f(-w*.35)} {f(-l*.62)}Z" fill="{B}" stroke="{I}" stroke-width=".4"/></g>'
# 10 11 month
mx,my=76.8,177.1;port(mx,my,34.4,28,24.2,9,'#dfe1e3')
s='<g>'+f'<circle cx="{mx}" cy="{my}" r="15" fill="#cfd2d5" stroke="{K}" stroke-width=".7"/>'+L(mx,my,15,24,12,.6)+L(mx,my,7,15,4,.6)
for i,t in enumerate('JFMAMJJASOND'):s+=T(mx,my,19.4,t,15+30*i,6.6)
for t,a in(('1',45),('2',135),('3',225),('IV',315)):s+=T(mx,my,11,t,a,5.6)
o.append(s+f'<circle cx="{mx}" cy="{my}" r="7" fill="#c2c5c9" stroke="{K}" stroke-width=".6"/>'+hand(mx,my,315,12,2.6)+hand(mx,my,345,21,3)+f'<circle cx="{mx}" cy="{my}" r="2.4" fill="{B}" stroke="{I}" stroke-width=".5"/><circle cx="{mx}" cy="{my}" r=".9" fill="#dfe1e3"/></g>')
# 12 13 weekday
wx,wy=49.8,114.8;port(wx,wy,27.9,21,17.6,7,'#dfe1e3')
s='<g>'+L(wx,wy,8.6,17.4,7,.6)
for i,t in enumerate('MTWTFSS'):s+=T(wx,wy,13,t,360/14+360/7*i,6.6)
o.append(s+f'<circle cx="{wx}" cy="{wy}" r="8.6" fill="#c2c5c9" stroke="{K}" stroke-width=".7"/>'+hand(wx,wy,360/14+360/7*4,15,2.6)+f'<circle cx="{wx}" cy="{wy}" r="2.2" fill="{B}" stroke="{I}" stroke-width=".5"/><circle cx="{wx}" cy="{wy}" r=".8" fill="#dfe1e3"/></g>')
# 14 15 date
dx,dy=132.2,174.2;port(dx,dy,16.6,11,8.4,5,'#dfe1e3')
o.append(f'<text x="{dx}" y="{f(dy+3.7)}" font-family="Georgia, Times New Roman, serif" font-size="10.4" font-weight="bold" text-anchor="middle" fill="{K}">25</text>')
# 16 17 time
tx,ty=127.2,109;port(tx,ty,45.5,39.3,34,12,'#dfe1e3')
s='<g>'+f'<circle cx="{tx}" cy="{ty}" r="31.6" fill="none" stroke="{K}" stroke-width=".6"/><circle cx="{tx}" cy="{ty}" r="28.6" fill="none" stroke="{K}" stroke-width=".6"/>'+L(tx,ty,28.6,31.6,60,.55)+L(tx,ty,28.6,34,12,.8)+f'<circle cx="{tx}" cy="{ty}" r="18.4" fill="#c2c5c9" stroke="{K}" stroke-width=".7"/>'
g=lambda n,x,y,a,k:f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)}) scale({k})" fill="{K}">'+''.join(f'<use href="#w70-{c}" x="{f((i-(len(n)-1)/2)*6.4)}"/>' for i,c in enumerate(n))+'</g>'
for i in range(1,13):
    a=30*i;r=23.6;s+=g(str(i),tx+r*sin(D(a)),ty-r*cos(D(a)),(a if a<=90 or a>=270 else a-180),.82)
s+=f'<rect x="{f(tx-9)}" y="{f(ty+9.6)}" width="18" height="2.2" rx="1.1" fill="#77797e"/>'
o.append(s+hand(tx,ty,304.5,18.5,4.2)+hand(tx,ty,54,29.5,3.6)+f'<circle cx="{tx}" cy="{ty}" r="3.4" fill="{B}" stroke="{I}" stroke-width=".6"/><circle cx="{tx}" cy="{ty}" r="1.3" fill="#dfe1e3"/></g>')
open(H+'/front.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280">'+'\n'.join(o)+'</svg>')
