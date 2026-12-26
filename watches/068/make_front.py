"""Freak Vision: strap, lugs and tab drawn again from an official front photo; ring and dial stay as they were"""
import os,re
H=os.path.dirname(os.path.abspath(__file__));s=open(H+'/front.orig.svg').read();I='#15171c'
o=[]
for v in(1,-1):
    t='' if v==1 else ' transform="rotate(180 100 140)"'
    o.append(f'<g{t}><path d="M62 -4H138V76H62Z" fill="#22365c" stroke="{I}" stroke-width="2"/><path d="M62 -4H66V76H62ZM138 -4H134V76H138Z" fill="#192846"/><path d="M75 -4V36M125 -4V36M75 2Q100 5 125 2M75 19Q100 16 125 19M75 36Q100 38 125 36M100 19V56M66 8H75M66 27H75M125 10H134M125 29H134" fill="none" stroke="#192846" stroke-width="1.3"/><path d="M62 43Q66 47 71 44.5M138 43Q134 47 129 44.5" fill="none" stroke="#e8ebee" stroke-width="2.4"/></g>')
o.append(f'<circle cx="100" cy="140" r="77.3" fill="#b3b7bc" stroke="{I}" stroke-width="2"/>')
for h in(1,-1):
    if 1:
        X=lambda x:f'{100+h*x:g}'
        o.append(f'<path d="M{X(38)} 84V52H{X(46)}Q{X(56.5)} 72 {X(64)} 88Q{X(77)} 114 {X(77.3)} 140Q{X(77)} 166 {X(64)} 192Q{X(56.5)} 208 {X(46)} 228H{X(38)}V196L{X(66)} 140Z" fill="#b3b7bc" stroke="{I}" stroke-width="2" stroke-linejoin="round"/>')
o.append('<path d="M41.5 58V86M158.5 58V86M41.5 222V194M158.5 222V194" fill="none" stroke="#d3d6d9" stroke-width="2"/>'.replace('41.5','143').replace('158.5','57') )
k=s.index('<circle cx="100" cy="140" r="73"')
r=s[k:]
r=re.sub(r'<rect x="81" y="207.5"[^>]*/>\s*<path d="M82 211H118"[^>]*/>',f'<path d="M79 209Q100 214 121 209V222Q100 226 79 222Z" fill="#b3b7bc" stroke="{I}" stroke-width="1.5"/>\n<path d="M81 213Q100 217.5 119 213" fill="none" stroke="#d3d6d9" stroke-width="1.6"/>',r)
r=re.sub(r'<path (d="M92\.1 150\.9)',r'<path transform="translate(-100 -140)" \1',r)  # these small teeth lay outside the picture
open(H+'/front.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280">'+'\n'.join(o)+'\n'+r)
