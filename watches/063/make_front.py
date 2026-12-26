"""Bulgari Octo Finissimo front, drawn again from the front photo of one watch"""
import os
from math import sin,cos,radians as D,sqrt
I='#15171c';G1,G2,G3,G4='#aeadaa','#bfbebb','#9b9a97','#8f8e8b';K='#1b1c1f'
f=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
o=[]
def poly(P,fill,w,extra=''):o.append(f'<path d="M'+'L'.join(f'{f(100+x)} {f(140+y)}' for x,y in P)+f'Z" fill="{fill}" stroke="{I}" stroke-width="{w}" stroke-linejoin="round" {extra}/>')
def band(v):
    h=lambda y:56 if y<80 else 56-(y-80)*.14
    s='<g>';Y=lambda y:f(140+v*y);b=lambda y:f'{f(100-h(y))} {Y(y)}L{f(100+h(y))} {Y(y)}'
    s+=f'<path d="M{b(64.6)}L{f(100+h(80))} {Y(80)}L{f(100+h(144))} {Y(144)}L{f(100-h(144))} {Y(144)}L{f(100-h(80))} {Y(80)}Z" fill="{G1}" stroke="{I}" stroke-width="2"/>'
    d='';r=''
    for y in(91,108.5,126,143.5):
        d+=f'M{b(y)}'
        k=h(y)-17.5;r+=f'M{f(100-k)} {Y(y-6)}H{f(100+k)}V{Y(y)}H{f(100-k)}Z'
    s+=f'<path d="{r}" fill="{G3}" stroke="{I}" stroke-width="1"/><path d="{d}" fill="none" stroke="{I}" stroke-width="1.3"/>'
    s+=f'<path d="M59.5 {Y(64.6)}V{Y(78)}M140.5 {Y(64.6)}V{Y(78)}M43.7 {Y(78)}H59.5M140.5 {Y(78)}H156.3" fill="none" stroke="{I}" stroke-width="1"/></g>'
    o.append(s)
band(-1);band(1)                                                                                                   # 0 1
o.append(f'<path d="M173 134H177V146H173Z" fill="{K}" stroke="{I}" stroke-width="1"/>')                             # 2
o.append(f'<rect x="176" y="130.4" width="7.4" height="19.2" rx="2" fill="{G2}" stroke="{I}" stroke-width="1.5"/>') # 3
o.append(f'<path d="M176.5 134.3H183M176.5 138.1H183M176.5 141.9H183M176.5 145.7H183" fill="none" stroke="{I}" stroke-width=".8"/>') # 4
o.append(f'<rect x="183" y="133" width="2.2" height="14" rx="1" fill="#4a4d57" stroke="{I}" stroke-width=".9"/>')    # 5
for h in(1,-1):
    for v in(-1,1):                                                                                                 # 6-9 lugs
        poly([(h*56.5,v*44),(h*74.9,v*44),(h*70.9,v*48),(h*70.9,v*74),(h*56.5,v*87)],G1,1.8)
C=[(56.5,64.6),(74.9,44.6)]
body=[(-56.5,-64.6),(-40.5,-64.6),(-40.5,-74.4),(40.5,-74.4),(40.5,-64.6),(56.5,-64.6),(74.9,-44.6),(74.9,44.6),(56.5,64.6),(40.5,64.6),(40.5,74.4),(-40.5,74.4),(-40.5,64.6),(-56.5,64.6),(-74.9,44.6),(-74.9,-44.6)]
poly(body,G1,1.8)                                                                                                   # 10
R=74.6;t=R*(sqrt(2)-1);oc=[(t,-R),(R,-t),(R,t),(t,R),(-t,R),(-R,t),(-R,-t),(-t,-R)]
poly(oc,G2,1.2)                                                                                                     # 11
o.append(f'<circle cx="100" cy="140" r="73.6" fill="{G1}" stroke="{I}" stroke-width="1.3"/>')                       # 12
o.append(f'<circle cx="100" cy="140" r="59.6" fill="{G2}" stroke="{I}" stroke-width="1.2"/>')                       # 13
o.append(f'<circle cx="100" cy="140" r="58" fill="none" stroke="#e2e1de" stroke-width="1.4"/>')                     # 14
poly([(20,-56.8),(56.8,-20),(56.8,20),(20,56.8),(-20,56.8),(-56.8,20),(-56.8,-20),(-20,-56.8)],G3,1)                # 15
bars=[(28.5,-49,19.2,-32.8),(49.3,-28.2,33.7,-19.2),(55,0,36.6,0),(49.5,28.3,33,18.9),(28.5,48.8,19.2,32.6),(-55,0,-36.6,0),(-49.3,-28.2,-33.7,-19.2),(-28.5,-49,-19.2,-32.8)]
o.append('<path d="'+''.join(f'M{f(100+a)} {f(140+b)}L{f(100+c)} {f(140+d)}' for a,b,c,d in bars)+f'" fill="none" stroke="{K}" stroke-width="2"/>')
o.append(f'<path d="M96.4 85.3V108M99.9 91.4V89.4Q99.9 86.3 102.9 86.3Q105.9 86.3 105.9 89.4V92.5Q105.9 95.2 104.3 97.6L101 103.6Q100 105.4 100 107H106.4" fill="none" stroke="{K}" stroke-width="2"/>')
o.append(f'<path d="M103.4 177.4V174.9Q103.4 172.6 100 172.6Q96.6 172.6 96.6 175.6V190.4Q96.6 193.8 100 193.8Q103.4 193.8 103.4 190.4V184.6Q103.4 181.4 100 181.4Q97.4 181.4 96.6 183.6" fill="none" stroke="{K}" stroke-width="2"/>')
o.append(f'<rect x="79.5" y="118.7" width="41" height="3" rx="1.5" fill="#484849"/>')
x0,y0=76.1,163.6;d=''
for i in range(12):
    a=D(30*i);r0=11.8 if i%3==0 else 13.6;d+=f'M{f(x0+r0*sin(a))} {f(y0-r0*cos(a))}L{f(x0+18.2*sin(a))} {f(y0-18.2*cos(a))}'
o.append(f'<path d="{d}" fill="none" stroke="{K}" stroke-width="1"/>')
o.append(f'<g transform="translate({x0} {y0}) rotate(8)"><path d="M0 -16.5L1.7 0L.6 5H-.6L-1.7 0Z" fill="{K}"/></g>')
def hand(a,L,w,c):o.append(f'<g transform="translate(100 140) rotate({a})"><path d="M0 {-L}L{w} -8L4.4 5.5H-4.4L{-w} -8ZM0 {-L+c}L{-w*.55} -13H{w*.55}Z" fill="{K}" fill-rule="evenodd"/></g>')
hand(304.5,32,3.5,7);hand(54,49,3.2,9)
o.append(f'<circle cx="100" cy="140" r="1.4" fill="#d8d7d4"/>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280">'+'\n'.join(o)+'</svg>')
