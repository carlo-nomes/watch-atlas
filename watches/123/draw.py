# Swatch GB001 (Gent, 1983): black plastic case and strap, white dial with black numerals, no date. Writes front.svg.
# Measured on the maker's own straight front picture: case 34 mm = 151 units. The case outline is the same Gent shell as watch 15 and was checked against the picture.
import os,re
from math import sin,cos,radians as D
H=os.path.dirname(os.path.abspath(__file__))
INK='#15171c';K,KS,KE='#2a2b2e','#242528','#4a4c51';W='#f7f7f4';B='#1b1c1f'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda r,a:(100+r*sin(D(a)),140-r*cos(D(a)))
pg=lambda pts,fill,extra='':'<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"{extra}/>'
shell=re.search(r'<path d="(M56 54C[^"]+)"',open(os.path.join(H,'..','015','front.svg')).read()).group(1)
o=[]
# 0-1 crown: small, grey, ridged
o.append(f'<rect x="172" y="132.5" width="7.6" height="15" rx="1.5" fill="#9a9c9e" stroke="{INK}" stroke-width="1.5"/>')
o.append(f'<path d="M174 135.6H179M174 138.5H179M174 141.5H179M174 144.4H179" fill="none" stroke="{INK}" stroke-width=".9"/>')
# 2-3 strap: plain black plastic, narrowing a little, hinged to the case
o.append(f'<path d="M57.5 219l85 0 0 7-4.5 18-1.5 37-73 0-1.5-37-4.5-18z" fill="{KS}" stroke="{INK}" stroke-width="2"/>')
o.append(f'<path d="M57.5 61l85 0 0-7-4.5-18-1.5-37-73 0-1.5 37-4.5 18z" fill="{KS}" stroke="{INK}" stroke-width="2"/>')
# 4 case: round, flowing into the strap without lugs; two tabs at each end hold the strap pin
o.append(f'<path d="{shell}" fill="{K}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
# 5 soft line where the strap meets the case
o.append(f'<path d="M58 226.6H73M85 226.6H115M127 226.6H142M58 53.4H73M85 53.4H115M127 53.4H142" fill="none" stroke="{KE}" stroke-width=".9"/>')
# 6-8 glass: black edge, a thin white line under the glass with a small gap at 6, black inner wall
o.append(f'<circle cx="100" cy="140" r="72" fill="{B}" stroke="{INK}" stroke-width="1.4"/>')
a,b=P(69.6,183.2),P(69.6,176.8)
o.append(f'<path d="M{f(a[0])} {f(a[1])}A69.6 69.6 0 1 1 {f(b[0])} {f(b[1])}" fill="none" stroke="#e9e9e6" stroke-width="1.2" stroke-linecap="butt"/>')
o.append(f'<circle cx="100" cy="140" r="64.6" fill="{W}" stroke="{INK}" stroke-width=".8"/>')
# 9-10 minute dots, larger at the hours
o.append('<g fill="#1b1c1f">'+''.join(f'<circle cx="{f(P(58,6*i)[0])}" cy="{f(P(58,6*i)[1])}" r="{1.15 if i%5==0 else .55}"/>' for i in range(60))+'</g>')
# upright numerals 1 to 12 in a plain round type
for n in range(1,13):
    x,y=P(47.6,30*n);o.append(f'<text x="{f(x)}" y="{f(y+5.1)}" font-size="14.2" fill="{B}" stroke="{B}" stroke-width=".25">{n}</text>')
# lettering: bar for the maker name, QUARTZ under it, SWISS above 6
o.append('<rect x="82.6" y="113.2" width="34.8" height="3.6" rx="1.8" fill="#3a3b3f"/>')
o.append(f'<text x="100" y="123.4" font-size="5" letter-spacing=".5" fill="{B}">QUARTZ</text>')
o.append(f'<text x="100" y="167.6" font-size="3.9" letter-spacing=".4" fill="#4a4b4f">SWISS</text>')
# hands: two thin black bars with short tails; no seconds hand
def hand(a,L,w,t):
    c,s_=cos(D(a)),sin(D(a));return pg([(100+x*c+r*s_,140+x*s_-r*c) for x,r in((-w,-t),(-w,L),(w,L),(w,-t))],B)
o.append(hand(304,36,1,8.5));o.append(hand(60,53.5,1,8.5))
o.append(f'<circle cx="100" cy="140" r="3.3" fill="{B}" stroke="#55575c" stroke-width=".6"/>')
o.append('<circle cx="100" cy="140" r="1" fill="#6a6c70"/>')
open(os.path.join(H,'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements')
