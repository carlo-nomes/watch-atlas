"""Hermes Cape Cod CC1.710 front, drawn again from the front photo of one watch"""
import os
from math import sin,cos,radians as D
I='#15171c';S1,S2,S3='#c9ccd0','#e2e4e6','#a4a8ad';K='#26272c'
f=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
o=[]
for v in(1,-1):
    t='' if v==1 else ' transform="rotate(180 100 140)"'
    o.append(f'<g{t}><path d="M63 -4H137V73Q137 75 135 75H65Q63 75 63 73Z" fill="#7b4a2c" stroke="{I}" stroke-width="2"/><path d="M63 -4H67V74.5H65Q63 74.5 63 73ZM137 -4H133V74.5H135Q137 74.5 137 73Z" fill="#64391f"/><path d="{''.join(f'M{x} {f(-3+5.4*i)}v3.4' for x in(69,131) for i in range(12))}" fill="none" stroke="#e6d9c4" stroke-width="1.2"/><path d="M64 65H136" fill="none" stroke="#64391f" stroke-width="1"/></g>')
o.append(f'<path d="M154 136H158V144H154Z" fill="{S3}" stroke="{I}" stroke-width="1"/>')
o.append(f'<rect x="157" y="132.6" width="6.4" height="14.8" rx="2" fill="{S1}" stroke="{I}" stroke-width="1.5"/>')
o.append(f'<path d="M157.5 135.6H163M157.5 138.5H163M157.5 141.5H163M157.5 144.4H163" fill="none" stroke="{I}" stroke-width=".8"/>')
for v in(1,-1):  # tab in the middle that holds the strap pin
    y=lambda d:f(140-v*d)
    o.append(f'<path d="M93.4 {y(54)}V{y(63)}Q93.4 {y(65)} 95.4 {y(65)}H104.6Q106.6 {y(65)} 106.6 {y(63)}V{y(54)}Z" fill="{S1}" stroke="{I}" stroke-width="1.5"/>')
o.append(f'<path d="M56 84H144V196H56Z" fill="{S2}" stroke="{I}" stroke-width="1.8" stroke-linejoin="round"/>')  # square body between the two bars
o.append(f'<path d="M57 90H143M57 190H143" fill="none" stroke="{S3}" stroke-width="1.2"/>')
for h in(1,-1):  # the two bars: half chain links
    X=lambda x:f(100+h*x)
    o.append(f'<path d="M{X(43)} 88Q{X(43)} 79 {X(39.5)} 74Q{X(36.6)} 69 {X(37)} 66Q{X(37.4)} 62.3 {X(41)} 62.6Q{X(56)} 66 {X(56)} 87V193Q{X(56)} 214 {X(41)} 217.4Q{X(37.4)} 217.7 {X(37)} 214Q{X(36.6)} 211 {X(39.5)} 206Q{X(43)} 201 {X(43)} 192Z" fill="{S1}" stroke="{I}" stroke-width="2"/>')
    o.append(f'<path d="M{X(51.5)} 86Q{X(51.5)} 72 {X(44)} 67M{X(51.5)} 194Q{X(51.5)} 208 {X(44)} 213" fill="none" stroke="{S2}" stroke-width="2.4"/>')
o.append(f'<rect x="56.8" y="97" width="86.4" height="86" rx="3" fill="#3a3c42" stroke="{I}" stroke-width="1.4"/>')
o.append(f'<rect x="58.8" y="99" width="82.4" height="82" rx="1.5" fill="#eceae4" stroke="{I}" stroke-width=".7"/>')
o.append(f'<rect x="75.3" y="115.3" width="49.4" height="49.4" rx="9" fill="none" stroke="#d9d6cf" stroke-width=".7"/>')
d='';e=''
for i in range(60):
    a=D(6*i);p=lambda r:f'{f(100+r*sin(a))} {f(140-r*cos(a))}'
    if i%5:d+=f'M{p(22.4)}L{p(23.8)}'
    elif i!=15:e+=f'M{p(21.4)}L{p(24.2)}'
o.append(f'<path d="{d}" fill="none" stroke="#55565c" stroke-width=".7"/>');o.append(f'<path d="{e}" fill="none" stroke="{K}" stroke-width="1.3"/>')
o.append('<rect x="90" y="121" width="20" height="2.2" rx="1.1" fill="#6b6b6c"/>');o.append('<rect x="93.5" y="124.9" width="13" height="1.5" rx=".75" fill="#6b6b6c"/>')
o.append(f'<text x="100" y="156.6" font-family="Arial, Helvetica, sans-serif" font-size="4.6" font-style="italic" text-anchor="middle" fill="{K}">Automatic</text>')
for n,x,y in((12,-1,-31.5),(1,19.7,-31.5),(2,33.5,-19.7),(4,33.6,19.7),(5,20.5,31.8),(6,0,31.8),(7,-19,31.8),(8,-33.6,19.7),(9,-33.6,0),(10,-31.4,-19.7),(11,-18.6,-31.5)):
    o.append(f'<text transform="translate({f(100+x)} {f(140+y)}) scale(.82 1)" y="5.4" font-family="Arial, Helvetica, sans-serif" font-size="15" font-weight="bold" text-anchor="middle" fill="#eceae4" stroke="{K}" stroke-width=".9">{n}</text>')
o.append(f'<rect x="122.8" y="134.6" width="13.2" height="10.8" rx="2.4" fill="#fff" stroke="{K}" stroke-width=".9"/>')
o.append(f'<text x="129.4" y="142.7" font-family="Arial, Helvetica, sans-serif" font-size="7.6" font-weight="bold" text-anchor="middle" fill="{K}">25</text>')
for a,L in((304.5,24.5),(54,37)):
    o.append(f'<g transform="translate(100 140) rotate({a})"><path d="M-1.3 0V{-L+1}Q0 {-L-1} 1.3 {-L+1}V0Z" fill="{S3}" stroke="{K}" stroke-width=".9"/></g>')
o.append(f'<path d="M106.4 132.9L79.9 162.3" fill="none" stroke="#6f7379" stroke-width="1.1"/>')
o.append(f'<circle cx="100" cy="140" r="3" fill="{S3}" stroke="{K}" stroke-width=".8"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280">'+'\n'.join(o)+'</svg>')
