"""Small dials, windows (date, day, moon), magnifier and lettering."""
import os,re,csv,json
from parts import *
from parts import poly as pg
from parts import INK
from html import escape
HERE=os.path.dirname(os.path.abspath(__file__))
def rounded(w,h,r,steps=10):
    """rounded rectangle around 0,0 as (across, up) points"""
    if r<=0:return [(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]
    r=min(r,w/2,h/2);o=[]
    for x,y,a in((w/2-r,h/2-r,0),(w/2-r,-h/2+r,90),(-w/2+r,-h/2+r,180),(-w/2+r,h/2-r,270)):o+=[(x+r*sin(D(a+90*i/steps)),y+r*cos(D(a+90*i/steps))) for i in range(steps+1)]
    return o
def place(pts,x,y,turn):
    """(across, up) points to the page, turned clockwise around x,y"""
    c,s=cos(D(turn)),sin(D(turn));return [(100+x+a*c+b*s,140+y+a*s-b*c) for a,b in pts]

# ---------------- text ----------------
_F={}
def advance(t,style,bold):
    """width of each letter, as a share of the font size (Arial and Times have the same widths as Liberation)"""
    from PIL import ImageFont
    k=(style,bold)
    if k not in _F:_F[k]=ImageFont.truetype('/usr/share/fonts/truetype/liberation/Liberation%s-%s.ttf'%('Sans' if style=='sans' else 'Serif',('BoldItalic' if bold else 'Italic') if style=='italic' else 'Bold' if bold else 'Regular'),1000)
    return [_F[k].getlength(c)/1000 for c in t]
FAM={'italic':'Times New Roman, Liberation Serif, serif" font-style="italic','sans':'Arial, Helvetica, sans-serif','serif':'Times New Roman, Liberation Serif, serif'}
CAPS={'sans':.716,'serif':.662,'italic':.662}
def words(t,x,y,h,w,style,bold,fill,turn=0,stroke=0,more=''):
    """one line of text with its middle at x,y (from the centre of the watch). h = height of the capitals, w = width"""
    figure_width(t,w,h,'text');X,Y=place([(0,-h/2)],x,y,turn)[0]
    return f'<text x="{f(X)}" y="{f(Y)}" font-family="{FAM[style]}" font-size="{f(h/CAPS[style])}" font-weight="{"bold" if bold else "normal"}" text-anchor="middle" textLength="{f(w)}" lengthAdjust="spacingAndGlyphs" fill="{fill}"'+(f' stroke="{fill}" stroke-width="{f(stroke)}"' if stroke else '')+(f' transform="rotate({f(turn)} {f(X)} {f(Y)})"' if turn%360 else '')+more+f'>{escape(t)}</text>'
def names():
    """names that may not be spelled out: makers of all watches on the site and in the backlog"""
    W=os.path.join(HERE,'..','..');s=set()
    for d in os.listdir(W+'/watches'):
        p=f'{W}/watches/{d}/watch.json'
        if d.isdigit() and os.path.exists(p):s.add(json.load(open(p))['brand'])
    try:s|={r['maker'] for r in csv.DictReader(open(W+'/backlog/candidates.csv'))}
    except OSError:pass
    return {n.lower() for n in s if len(n)>2}
def own_model(watch):
    p=os.path.join(HERE,'..','..','watches',f'{int(watch):03d}','watch.json')
    if not os.path.exists(p):return set()
    plain={'automatic','chronograph','chronometer','classic','quartz','diver','date','moon','alarm','second','setting','first','digital','military','perpetual','calendar'}
    return {w.lower() for w in re.findall(r"[A-Za-zÀ-ÿ'-]{4,}",json.load(open(p))['model'])}-plain
_N=None
def lettering(n):
    """a list of lines. bar: a plain bar in place of a maker or model name. text: straight. around: text or bar along a circle"""
    global _N
    if _N is None:_N=names()
    n.raw('from');o=[];mine=own_model(n.ctx.watch)
    for q in n.subs('lines'):
        k=q.pick('kind','text','bar','around');fill=q.colour('fill')
        if k!='bar' and q.has('text'):
            t=str(q.raw('text'));low=t.lower()
            hit=[w for w in _N if re.search(r'(?<!\w)'+re.escape(w)+r'(?!\w)',low)]+[w for w in mine if re.search(r'(?<!\w)'+re.escape(w)+r'(?!\w)',low)]
            if hit:raise SpecError(f'{q.where}: "{t}" holds the name "{hit[0]}". Names and logos are drawn as a plain bar')
        if k=='bar':
            w,h=q.num('width'),q.num('height');o.append(('text',pg(place(rounded(w,h,h/2),q.num('x'),q.num('y'),q.num('turn') if q.has('turn') else 0),fill)))
        elif k=='text':
            o.append(('text',words(t,q.num('x'),q.num('y'),q.num('height'),q.num('width'),q.pick('style','sans','serif','italic'),q.pick('weight','normal','bold')=='bold',fill,q.num('turn') if q.has('turn') else 0,q.num('stroke') if q.has('stroke') else 0)))
        else:
            r,a0,a1=q.num('r'),q.num('a0'),q.num('a1')                # angles as you read it, from the first letter to the last
            c=tuple(q.nums('centre')) if q.has('centre') else (0,0)
            if not q.has('text'):
                h=q.num('height');p0,p1=P(r,a0,c),P(r,a1,c);o.append(('text',f'<path d="M{f(p0[0])} {f(p0[1])}A{f(r)} {f(r)} 0 {int(abs(a1-a0)>180)} {int(a1>a0)} {f(p1[0])} {f(p1[1])}" fill="none" stroke="{fill}" stroke-width="{f(h)}" stroke-linecap="round"/>'))
            else:
                h=q.num('height');st=q.pick('style','sans','serif','italic');b=q.pick('weight','normal','bold')=='bold';face=q.pick('facing','out','in');A=advance(t,st,b);tot=sum(A);x=0;s=''
                if (a1>a0)!=(face=='out'):raise SpecError(f'{q.where}: with facing {face} the angles must run {"up" if face=="out" else "down"} from the first letter to the last')
                for ch,w in zip(t,A):
                    a=a0+(a1-a0)*(x+w/2)/tot;x+=w
                    if ch!=' ':X,Y=P(r,a,c);s+=words(ch,X-100,Y-140,h,abs(a1-a0)/360*2*pi*r*w/tot*.94,st,b,fill,a if face=='out' else a+180)
                o.append(('text',f'<g>{s}</g>'))
        q.done()
    n.done();return o

# ---------------- small dials ----------------
def small_dials(n):
    """drawn in the order of the list, so a dial that lies over another comes later"""
    n.raw('from');o=[]
    for d in n.subs('list'):
        c=tuple(d.nums('centre'));d.raw('shows');s=''
        for q in d.subs('layers'):s+=disc(q.num('r'),q.colour('fill'),*q.line(),at=(100+c[0],140+c[1]));q.done()
        if d.raw('marks')!='none':
            for q in d.subs('marks'):s+=marks(q,c)
        o.append(('small-dial',f'<g>{s}</g>'))
        if d.raw('hands')!='none':
            s=''
            for q in d.subs('hands'):a=q.num('angle');q=Node({k:v for k,v in q.d.items() if k!='angle'},q.where,q.ctx);s+=one_hand(q,a,c)
            for q in d.subs('hub'):s+=disc(q.num('r'),q.colour('fill'),*q.line(),at=(100+c[0],140+c[1]));q.done()
            o.append(('small-hand',f'<g>{s}</g>'))
        d.done()
    n.done();return o

# ---------------- windows ----------------
def windows(n):
    """openings in the dial. Sizes are those you SEE: under a magnifier, the enlarged ones"""
    n.raw('from');o=[]
    for i,q in enumerate(n.subs('list')):
        q.raw('shows');x,y=q.nums('centre');turn=q.num('turn');sh=q.pick('shape','rectangle','round','points','moon');s=''
        if sh=='rectangle':w,h,r=q.num('width'),q.num('height'),q.num('corner');shape=lambda g:rounded(w+2*g,h+2*g,r+g if r else 0)
        if sh=='round':w=h=2*q.num('r');shape=lambda g:rounded(w+2*g,h+2*g,w,16)
        if sh=='points':
            pt=[(q.ctx.num(a,q.where),q.ctx.num(b,q.where)) for a,b in q.raw('points')]
            def shape(g):
                from shapely.geometry import Polygon
                return pt if not g else list(Polygon(pt).buffer(g,join_style='mitre').exterior.coords)[:-1]
        if sh=='moon':                                                   # half round opening with two humps in its lower edge
            R,hr,hx=q.num('r'),q.num('hump'),q.num('hump_x')
            def shape(g):
                from shapely.geometry import Point,box
                a=Point(0,0).buffer(R,32).intersection(box(-R,0,R,R))
                for k in(-1,1):a=a.difference(Point(k*hx,0).buffer(hr,24))
                a=a.buffer(g) if g else a;a=max(a.geoms,key=lambda t:t.area) if hasattr(a,'geoms') else a;return list(a.exterior.coords)[:-1]
        if q.raw('frame')!='none':
            F=[]
            for z in q.subs('frame'):                                     # outside first: grow = that much larger all round, or its own width and height
                p=shape(z.num('grow')) if z.has('grow') else rounded(z.num('width'),z.num('height'),z.num('corner'))
                if z.has('at'):a,b=z.nums('at');p=[(u+a,v-b) for u,v in p]
                s+=pg(place(p,x,y,turn),z.colour('fill'),*z.line());F.append(p)
                if z.has('corner_lines'):                                  # the corners of a sloping frame
                    if len(p)!=4 or sh!='rectangle' or r:raise SpecError(f'{z.where}.corner_lines needs square corners')
                    l=z.raw('corner_lines');s+=f'<path d="'+''.join('M%s %sL%s %s'%(*map(f,a),*map(f,b)) for a,b in zip(place(p,x,y,turn),place(shape(0),x,y,turn)))+f'" fill="none" stroke="{z.ctx.colour(l[0],z.where)}" stroke-width="{f(z.ctx.num(l[1],z.where))}"/>'
                z.done()
        base=pg(place(shape(0),x,y,turn),q.colour('fill'),*q.line());s+=base
        if sh=='moon' or q.has('moon'):
            m=q.sub('moon');mr,mx,my=m.num('r'),m.num('x'),m.num('y');cid=f'moon{n.ctx.watch}-{i}'
            from shapely.geometry import Polygon,Point
            g=Polygon(shape(0)).buffer(0).intersection(Point(mx,my).buffer(mr,32));g=max(g.geoms,key=lambda t:t.area) if hasattr(g,'geoms') else g
            if g.is_empty:raise SpecError(f'{m.where}: the moon lies outside its window')
            s+=pg(place(list(g.exterior.coords)[:-1],x,y,turn),m.colour('fill'),*m.line());m.done()
        if q.raw('text')!='none':
            for z in q.subs('text'):
                t=str(z.raw('value'));dx,dy=z.nums('at') if z.has('at') else (0,0);X,Y=place([(dx,-dy)],x,y,turn)[0]
                s+=words(t,X-100,Y-140,z.num('height'),z.num('width'),z.pick('style','sans','serif','italic'),z.pick('weight','normal','bold')=='bold',z.colour('fill'),turn+(z.num('turn') if z.has('turn') else 0));z.done()
        o.append(('window',f'<g>{s}</g>'));q.done()
    n.done();return o
def magnifier(n):
    """the raised lens on the glass, drawn over the hands"""
    n.raw('from');x,y=n.nums('centre');w,h,r=n.num('width'),n.num('height'),n.num('corner');t=n.num('turn') if n.has('turn') else 0;fill=n.colour('fill');op=n.num('opacity');l=n.line();n.done()
    p=place(rounded(w,h,r),x,y,t);return [('magnifier',pg(p,fill).replace('/>',f' fill-opacity="{f(op)}"/>')+pg(p,'none',*l))]
SEGMENTS={'0':'abcdef','1':'bc','2':'abdeg','3':'abcdg','4':'bcfg','5':'acdfg','6':'acdefg','7':'abc','8':'abcdefg','9':'abcdfg','-':'g',' ':'','A':'abcefg','P':'abefg','H':'bcefg','L':'def','F':'aefg','E':'adefg','C':'adef','U':'bcdef','S':'acdfg','b':'cdefg','d':'bcdeg','n':'ceg','r':'eg','t':'defg','o':'cdeg'}
def segments(ch,x,y,w,h,t,lean,which=None):
    """seven-segment figure. x,y = top left; lean = how far the top stands to the right of the foot, as a share of the height"""
    g=t*.12;m=h/2;k=t/2
    S={'a':[(g+k*.4,0),(w-g-k*.4,0),(w-g-t,t),(g+t,t)],'d':[(g+t,h-t),(w-g-t,h-t),(w-g-k*.4,h),(g+k*.4,h)],
     'f':[(0,g+k*.4),(t,g+t),(t,m-k-g),(k*.4,m-g),(0,m-g-k*.4)],'b':[(w,g+k*.4),(w,m-g-k*.4),(w-k*.4,m-g),(w-t,m-k-g),(w-t,g+t)],
     'e':[(0,h-g-k*.4),(0,m+g+k*.4),(k*.4,m+g),(t,m+k+g),(t,h-g-t)],'c':[(w,h-g-k*.4),(w-t,h-g-t),(w-t,m+k+g),(w-k*.4,m+g),(w,m+g+k*.4)],
     'g':[(k*.6+g,m),(t+g*.5,m-k),(w-t-g*.5,m-k),(w-k*.6-g,m),(w-t-g*.5,m+k),(t+g*.5,m+k)]}
    q=lambda p:(100+x+p[0]+lean*(h/2-p[1]),140+y+p[1])
    if ch not in SEGMENTS:raise SpecError(f'{ch!r} cannot be shown with seven segments: use a text line')
    return ''.join('M'+'L'.join(f'{f(a)} {f(b)}' for a,b in map(q,S[z]))+'Z' for z in(which or SEGMENTS[ch]))
def screen(n):
    """digital screen: layers from outside in, then rows of figures, words and signs"""
    n.raw('from');o=[]
    for q in n.subs('layers'):
        from backparts import moved
        o.append(('screen',moved(area(q),tuple(q.nums('centre')) if q.has('centre') else (0,0))));q.done()
    if n.raw('patterns')!='none':o+=[('screen-pattern',pattern(q)) for q in n.subs('patterns')]
    for q in n.subs('figures'):                                          # one entry per group. x = middle of the group, y = middle of the figures
        t=str(q.raw('show'));w,h,th,gap=q.num('width'),q.num('height'),q.num('stroke'),q.num('gap');lean=q.num('lean');c=q.colour('fill');cw=q.num('colon') if ':' in t or '.' in t else 0
        tot=sum(cw if ch in ':.' else w for ch in t)+gap*(len(t)-1);x=q.num('x')-tot/2;y=q.num('y')-h/2;d=u='';dots=''
        for ch in t:
            if ch in ':.':
                for k in((.27,.73) if ch==':' else (1-th/2/h,)):r=q.num('dot');dots+=disc(r,c,at=(100+x+cw/2+lean*h*(.5-k),140+y+h*k))
                x+=cw+gap;continue
            d+=segments(ch,x,y,w,h,th,lean);u+=segments(ch,x,y,w,h,th,lean,'abcdefg');x+=w+gap
        s=f'<path d="{u}" fill="{q.colour("unlit")}"/>' if q.has('unlit') else ''
        o.append(('screen-figures',f'<g>{s}<path d="{d}" fill="{c}"/>{dots}</g>'));q.done()
    if n.raw('words')!='none':
        o+=lettering(Node({'from':'screen','lines':n.raw('words')},n.where+'.words',n.ctx))
    if n.raw('signs')!='none':
        from backparts import drawing
        o.append(('screen-signs',drawing(n.subs('signs'))))
    n.done();return o
PARTS.update(screen=screen,small_dials=small_dials,windows=windows,lettering=lettering,magnifier=magnifier)
