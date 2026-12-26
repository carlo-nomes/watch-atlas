# Small drawing helpers for the draw.py files of watches 111 to 115. Each draw.py writes front.svg and idx.json (element numbers per group).
import os,json
from math import sin,cos,radians as D,hypot,atan2,degrees,pi
INK='#15171c'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.') if abs(v)>.04 else '0'
P=lambda r,a,cx=100,cy=140:(cx+r*sin(D(a)),cy-r*cos(D(a)))
class Sheet:
    """collects top-level elements and remembers which group each belongs to"""
    def __init__(s):s.o=[];s.g={}
    def add(s,group,*els):
        for e in els:s.g.setdefault(group,[]).append(len(s.o));s.o.append(e)
    def write(s,folder,attrs='font-family="Arial, Helvetica, sans-serif" text-anchor="middle"'):
        open(os.path.join(folder,'front.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" {attrs}>'+''.join(s.o)+'</svg>')
        json.dump(s.g,open(os.path.join(folder,'idx.json'),'w'));print(len(s.o),'elements',{k:(v[0],v[-1]) for k,v in s.g.items()})
def pg(pts,fill,s=0,c=INK,extra=''):
    return '<polygon points="'+' '.join(f'{f(x)},{f(y)}' for x,y in pts)+f'" fill="{fill}"'+(f' stroke="{c}" stroke-width="{s}" stroke-linejoin="round"' if s else '')+f'{extra}/>'
def pa(d,fill='none',s=0,c=INK,extra=''):
    return f'<path d="{d}" fill="{fill}"'+(f' stroke="{c}" stroke-width="{s}"' if s else '')+f'{extra}/>'
def ci(r,fill='none',s=0,c=INK,cx=100,cy=140,extra=''):
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}"'+(f' stroke="{c}" stroke-width="{s}"' if s else '')+f'{extra}/>'
def re(x,y,w,h,fill,s=0,c=INK,rx=0,extra=''):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"'+(f' rx="{f(rx)}"' if rx else '')+f' fill="{fill}"'+(f' stroke="{c}" stroke-width="{s}"' if s else '')+f'{extra}/>'
def quad(r0,r1,a,w0,w1=None,cx=100,cy=140):
    """bar along a ray: width w0 at r0 (inner) and w1 at r1 (outer)"""
    w1=w0 if w1 is None else w1;c,s_=cos(D(a)),sin(D(a));a0,a1=P(r0,a,cx,cy),P(r1,a,cx,cy)
    return [(a0[0]-c*w0/2,a0[1]-s_*w0/2),(a0[0]+c*w0/2,a0[1]+s_*w0/2),(a1[0]+c*w1/2,a1[1]+s_*w1/2),(a1[0]-c*w1/2,a1[1]-s_*w1/2)]
def ticks(r0,r1,angles,col,w,cx=100,cy=140):
    d=''
    for a in angles:
        (x0,y0),(x1,y1)=P(r0,a,cx,cy),P(r1,a,cx,cy);d+=f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}'
    return pa(d,'none',w,col,' stroke-linecap="butt"')
def hand(a,pts,fill,s=.7,c=INK,cx=100,cy=140):
    """pts = [(sideways, along)...] for a hand pointing to clock angle a"""
    co,si=cos(D(a)),sin(D(a));return pg([(cx+x*co+r*si,cy+x*si-r*co) for x,r in pts],fill,s,c)
def tx(x,y,t,size,fill,rot=None,extra=''):
    tr=f' transform="rotate({f(rot)} {f(x)} {f(y)})"' if rot else ''
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" fill="{fill}"{tr}{extra}>{t}</text>'
def rtx(r,a,t,size,fill,cx=100,cy=140,extra='',flip=False):
    """text on a ring, turned with the dial; flip=True keeps the lower half readable from outside"""
    x,y=P(r,a,cx,cy);rot=a+(180 if flip and 90<a%360<270 else 0)
    return f'<text x="{f(x)}" y="{f(y+.36*size)}" font-size="{size}" fill="{fill}" transform="rotate({f(rot)} {f(x)} {f(y)})"{extra}>{t}</text>'
def arc(r,a0,a1,cx=100,cy=140):
    (x0,y0),(x1,y1)=P(r,a0,cx,cy),P(r,a1,cx,cy);return f'M{f(x0)} {f(y0)}A{f(r)} {f(r)} 0 {1 if abs(a1-a0)>180 else 0} {1 if a1>a0 else 0} {f(x1)} {f(y1)}'
def bar(x,y,w,h,col):return re(x-w/2,y-h/2,w,h,col,rx=h/2)
def croc(x0,x1,y0,h,seed,fill,line,big=11,small=5.5):
    """alligator scales for a strap from x0 to x1: two columns of large uneven scales, a column of small ones at each side"""
    import random;R=random.Random(seed);w=x1-x0;c=[(x0,x0+w*.1),(x0+w*.12,x0+w*.49),(x0+w*.51,x0+w*.88),(x0+w*.9,x1)];d=''
    for col,(a0,b0) in enumerate(c):
        y=y0+2+(3 if col%2 else 0)
        while y<y0+h-3:
            hh=(small if col in(0,3) else big)+R.uniform(-1.2,1.6);hh=min(hh,y0+h-2-y);a=a0+R.uniform(0,.8);b=b0-R.uniform(0,.8)
            if hh>2.5:d+=f'M{f(a+1.5)} {f(y)}H{f(b-1.5)}Q{f(b)} {f(y)} {f(b)} {f(y+1.5)}V{f(y+hh-1.5)}Q{f(b)} {f(y+hh)} {f(b-1.5)} {f(y+hh)}H{f(a+1.5)}Q{f(a)} {f(y+hh)} {f(a)} {f(y+hh-1.5)}V{f(y+1.5)}Q{f(a)} {f(y)} {f(a+1.5)} {f(y)}Z'
            y+=hh+1.4
    return pa(d,fill,.6,line)
