# Swatch GB001 (Gent, 1983): black plastic case and strap, white dial with black numerals, no date. Writes front.svg.
# Measured on the maker's own straight front picture: case 34 mm = 151 units. The case outline is the same Gent shell as watch 15 and was checked against the picture.
# Numerals, lettering, hands, hub, dial edge and crown were measured again by a second reader (938 px = 151 units).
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
o.append(f'<rect x="172" y="131.4" width="9.4" height="17.2" rx="1.5" fill="#9a9c9e" stroke="{INK}" stroke-width="1.5"/>')
o.append(f'<path d="M176.4 134.4H180.6M176.4 137.2H180.6M176.4 140H180.6M176.4 142.8H180.6M176.4 145.6H180.6" fill="none" stroke="{INK}" stroke-width=".9"/>')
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
o.append(f'<circle cx="100" cy="140" r="61.7" fill="{W}" stroke="{INK}" stroke-width=".8"/>')
# 9-10 minute dots, larger at the hours
o.append('<g fill="#1b1c1f">'+''.join(f'<circle cx="{f(P(58,6*i)[0])}" cy="{f(P(58,6*i)[1])}" r="{1.45 if i%5==0 else .6}"/>' for i in range(60))+'</g>')
# upright numerals 1 to 12: tall, narrow and round, 12 units high and 7.6 wide, one even stroke, the 1 is a plain stroke with a short flag
GL={'0':(7.6,'M-2.8-2.3A2.8 2.8 0 0 1 2.8-2.3V2.3A2.8 2.8 0 0 1-2.8 2.3Z'),
 '1':(4.2,'M-1.6-5H1V5.9'),
 '2':(7.6,'M-2.8-2.6A2.75 2.75 0 1 1 2.3-.8L-2.6 5H3.6'),
 '3':(7.6,'M-2.7-3.2A2.6 2.6 0 1 1 0-.5A2.8 2.8 0 1 1-2.9 2.6'),
 '4':(8,'M.6-5.9L-3 2.6H3.8M1.3-1V5.9'),
 '5':(7.4,'M2.8-5H-2V-.7A3 3 0 1 1-2.7 3.4'),
 '6':(7.6,'M1.2-5.9L-2.2.4M2.8 2.1A2.8 2.9 0 1 1-2.8 2.1A2.8 2.9 0 1 1 2.8 2.1Z'),
 '7':(7.6,'M-3.6-5H2.7L-1.4 5.9'),
 '8':(7.8,'M2.4-2.7A2.4 2.35 0 1 1-2.4-2.7A2.4 2.35 0 1 1 2.4-2.7ZM2.9 2.3A2.9 2.7 0 1 1-2.9 2.3A2.9 2.7 0 1 1 2.9 2.3Z'),
 '9':(7.6,'M-1.2 5.9L2.2-.4M2.8-2.1A2.8 2.9 0 1 1-2.8-2.1A2.8 2.9 0 1 1 2.8-2.1Z')}
AT={12:(0,-46.4),1:(23.8,-40.9),2:(41.5,-23.5),3:(48.6,0),4:(40.4,23.8),5:(23,40.7),6:(0,46.5),7:(-23.2,39.6),8:(-41.5,23.3),9:(-49.3,0),10:(-38,-22.5),11:(-22.5,-39.1)}
for n,(dx,dy) in AT.items():
    T=str(n);tot=sum(GL[c][0] for c in T)+1.5*(len(T)-1);x=-tot/2;g=''
    for c in T:
        w,d=GL[c];g+=f'<path d="{d}" transform="translate({f(x+w/2)} 0)"/>' if len(T)>1 else f'<path d="{d}"/>';x+=w+1.5
    o.append(f'<g transform="translate({f(100+dx)} {f(140+dy)})" fill="none" stroke="{B}" stroke-width="1.9" stroke-linejoin="round">{g}</g>')
# lettering: bar for the maker name, QUARTZ under it, SWISS above 6
o.append('<rect x="82.6" y="113.2" width="34.8" height="3.6" rx="1.8" fill="#3a3b3f"/>')
o.append(f'<text transform="translate(100 123.6) scale(1.5 1)" font-size="5.6" fill="{B}">QUARTZ</text>')
o.append(f'<text transform="translate(100 168.5) scale(1.5 1)" font-size="4.9" fill="#4a4b4f">SWISS</text>')
# hands: two thin black bars with short tails; no seconds hand
def hand(a,L,w,t):
    c,s_=cos(D(a)),sin(D(a));return pg([(100+x*c+r*s_,140+x*s_-r*c) for x,r in((-w,-t),(-w,L),(w,L),(w,-t))],B)
o.append(hand(304,36,1.1,11.3));o.append(hand(60,54,1.1,11.3))
o.append(f'<circle cx="100" cy="140" r="4.6" fill="{B}" stroke="#55575c" stroke-width=".6"/>')
o.append('<circle cx="100" cy="140" r="1" fill="#6a6c70"/>')
open(os.path.join(H,'front.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(o)+'</svg>')
print(len(o),'elements')
