"""Lays a front drawing over a straight photo and lists what differs.

python3 tools/builder/overlay.py watches/004/front.svg photo.jpg [--out over.jpg] [--hands 54-57] [--skip 0-3] [--anchor 7]
  It finds the watch in the photo by itself. If that fails:
  --circle  a circle you can see in both: its radius in the drawing = its radius in the photo, in pixels (within 5 percent)
  --centre  centre of the dial in the photo, in pixels
  --hands   elements that are hands; each is turned to the time on the photo first. Builder drawings know their own hands
  --skip    elements to leave out     --anchor  fit the photo on these elements only
Then it fits size, place, turn and height/width itself, and measures from every drawn edge to the nearest edge in the photo.
It only works on photos taken straight from the front. It cannot judge colour, lettering or anything the photo hides."""
import sys,os,re,io,argparse
from math import sin,cos,pi,atan2,degrees,hypot
import numpy as np,cv2
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','watches'))
import xml.etree.ElementTree as ET
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree
PX=6.                       # working size: pixels per drawing unit
NS='{http://www.w3.org/2000/svg}'
def ids(t):
    o=[]
    for p in (t or '').split(','):
        if p:a,_,b=p.partition('-');o+=range(int(a),int(b or a)+1)
    return set(o)
def flatten(root,kid):
    """one element as fine outlines, centred: [(points, closed, filled, stroke width)]"""
    import svgelements as E
    at=' '.join(f'{k}="{v}"' for k,v in root.attrib.items() if k in('fill','stroke','stroke-width'))
    T=E.SVG.parse(io.StringIO(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" width="200" height="280" {at}>{ET.tostring(kid,encoding="unicode")}</svg>'));o=[]
    for e in T.elements():
        if isinstance(e,(E.Text,E.SVG,E.Group)) or not isinstance(e,E.Shape):continue
        fill=e.fill is not None and e.fill.value is not None;line=e.stroke is not None and e.stroke.value is not None
        for sp in abs(E.Path(e)).as_subpaths():
            pts=[]
            for g in E.Path(sp):
                if isinstance(g,E.Move):
                    if g.end is not None:pts.append((g.end.x,g.end.y))
                    continue
                n=1 if isinstance(g,(E.Line,E.Close)) else max(6,min(240,int(g.length(error=1e-2)/.8)+1))
                for k in range(1,n+1):q=g.point(k/n);pts.append((q.x,q.y))
            if len(pts)>1:
                closed=hypot(pts[0][0]-pts[-1][0],pts[0][1]-pts[-1][1])<.01
                o.append(([(x-100,y-140) for x,y in pts],closed,fill,float(e.stroke_width or 0) if line else 0))
    return o
def visible(root,skip):
    """{element: painted edges that no later element covers}"""
    L=[];P=[]
    for i,k in enumerate(root):
        a=[];f=[]
        if k.tag not in(NS+'defs',NS+'title'):
            for p,c,fill,w in flatten(root,k):
                if c or (fill and len(p)>2):
                    a.append(LineString(p if c else p+[p[0]]))
                    if fill:
                        g=Polygon(p).buffer(0)
                        if g.area>0:f.append(g)
                else:
                    b=LineString(p).buffer(w/2,cap_style='flat')
                    a+=[LineString(g.exterior.coords) for g in getattr(b,'geoms',[b]) if g.area>0]
        L.append(a);P.append(unary_union(f) if f else None)
    out={};cover=None
    for i in range(len(L)-1,-1,-1):
        if L[i] and i not in skip:
            g=unary_union(L[i]);g=g if cover is None else g.difference(cover.buffer(.35))
            S=[s for s in getattr(g,'geoms',[g]) if s.length>1.2 and s.geom_type=='LineString']
            if S:out[i]=S
        if P[i] is not None:cover=P[i] if cover is None else cover.union(P[i])
    return out
def sample(lines,step=.5):
    """points and normals along the lines: x,y,nx,ny,line number"""
    o=[]
    for j,s in enumerate(lines):
        n=max(2,int(s.length/step));d=np.linspace(0,s.length,n+1);d=(d[1:]+d[:-1])/2
        P=np.array([s.interpolate(v).coords[0] for v in d]);A=np.array([s.interpolate(max(0,v-.25)).coords[0] for v in d]);B=np.array([s.interpolate(min(s.length,v+.25)).coords[0] for v in d])
        t=B-A;l=np.hypot(t[:,0],t[:,1])+1e-9;o.append(np.c_[P,-t[:,1]/l,t[:,0]/l,np.full(n,j)])
    return np.concatenate(o)
def find(file,S):
    """rough place of the watch in the photo: centre and pixels per unit, by trying sizes and places on a small copy"""
    im=cv2.imread(file)
    if im is None:sys.exit(f'cannot read {file}')
    h,w=im.shape[:2];q=420/max(h,w);sm=cv2.resize(im,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)
    lab=cv2.GaussianBlur(cv2.cvtColor(sm,cv2.COLOR_BGR2LAB).astype(np.float32),(0,0),1.1);gx=cv2.Scharr(lab,cv2.CV_32F,1,0);gy=cv2.Scharr(lab,cv2.CV_32F,0,1)
    m=np.argmax(gx**2+gy**2,2)[...,None];gx=np.take_along_axis(gx,m,2)[...,0];gy=np.take_along_axis(gy,m,2)[...,0];g=np.hypot(gx,gy)
    a=np.minimum(1,g/np.percentile(g,92))/(g+1e-6);c2,s2=a*(gx**2-gy**2)/(g+1e-6),a*2*gx*gy/(g+1e-6)       # direction without sign
    S=S[np.random.default_rng(1).choice(len(S),min(1400,len(S)),False)];n2,m2=S[:,2]**2-S[:,3]**2,2*S[:,2]*S[:,3];H_,W_=g.shape
    def score(k,cx,cy):
        x=np.int32(S[:,0]*k+cx+.5);y=np.int32(S[:,1]*k+cy+.5);i=(x>=0)&(y>=0)&(x<W_)&(y<H_);return ((c2[y[i],x[i]]*n2[i]+s2[y[i],x[i]]*m2[i])).sum()/len(S)*(1 if i.mean()>.55 else 0)
    best=[]
    b=lambda v,q_:cv2.GaussianBlur(v,(0,0),q_)
    C0,S0=c2,s2;c2,s2=b(C0,1.6),b(S0,1.6)
    for k in np.geomspace(.45,2.6,60):                                # pixels of the small copy per unit
        for cx in np.arange(W_*.2,W_*.8,4):
            for cy in np.arange(H_*.2,H_*.8,4):best.append((score(k,cx,cy),k,cx,cy))
    best=sorted(best,reverse=True)[:12];c2,s2=b(C0,.8),b(S0,.8)
    for _ in range(3):
        best=sorted({(score(k*f,cx+dx,cy+dy),k*f,cx+dx,cy+dy) for v,k,cx,cy in best[:6] for f in(.98,.99,1,1.01,1.02) for dx in(-2,-1,0,1,2) for dy in(-2,-1,0,1,2)},reverse=True)
    v,k,cx,cy=best[0];return (cx/q,cy/q),k/q
class Photo:
    def __init__(s,file,centre,px):
        im=cv2.imread(file)
        if im is None:sys.exit(f'cannot read {file}')
        c=centre or (im.shape[1]/2,im.shape[0]/2);k=PX/px;s.native=px
        w,h=int(200*PX),int(280*PX);M=np.float32([[k,0,w/2-k*c[0]],[0,k,h/2-k*c[1]]])
        if k<1:im=cv2.GaussianBlur(im,(0,0),.45/k)
        s.im=cv2.warpAffine(im,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);s.inside=cv2.warpAffine(np.full(im.shape[:2],255,np.uint8),M,(w,h))
        lab=cv2.GaussianBlur(cv2.cvtColor(s.im,cv2.COLOR_BGR2LAB).astype(np.float32),(0,0),max(1.3,.6*k));gx=cv2.Scharr(lab,cv2.CV_32F,1,0)/32;gy=cv2.Scharr(lab,cv2.CV_32F,0,1)/32
        m=np.argmax(gx**2+gy**2,2)[...,None];s.gx=np.take_along_axis(gx,m,2)[...,0];s.gy=np.take_along_axis(gy,m,2)[...,0]
        s.mag=np.hypot(s.gx,s.gy);s.floor=max(1.2,.10*float(np.percentile(s.mag[s.inside>0],99)))
    def look(s,p,n,W,others=None):
        if len(p)>30000:
            q=[s.look(p[i:i+30000],n[i:i+30000],W,others) for i in range(0,len(p),30000)];return np.concatenate([x[0] for x in q]),np.concatenate([x[1] for x in q])
        """for every point the signed distance (px) along its normal to the photo edge that fits best, and how strong it is"""
        T=np.arange(-W,W+.25,.5);X=(p[:,0:1]+n[:,0:1]*T).astype(np.float32);Y=(p[:,1:2]+n[:,1:2]*T).astype(np.float32)
        g=np.abs(cv2.remap(s.gx,X,Y,cv2.INTER_LINEAR)*n[:,0:1]+cv2.remap(s.gy,X,Y,cv2.INTER_LINEAR)*n[:,1:2])
        peak=np.zeros_like(g,bool);peak[:,1:-1]=(g[:,1:-1]>=g[:,:-2])&(g[:,1:-1]>g[:,2:])&(g[:,1:-1]>s.floor)
        if others is not None:                                 # an edge that lies closer to another drawn line belongs to that line
            near=cv2.remap(others,X,Y,cv2.INTER_LINEAR);peak&=~((np.abs(T)>.5*PX)&(near<.6*np.abs(T)))
        v=np.where(peak,g*np.exp(-.5*(T/(W*.55))**2),0);j=v.argmax(1);r=np.arange(len(p));return T[j],np.where(v[r,j]>0,g[r,j],0)
def place(S,t):
    """drawing points and normals to photo pixels. t: x, y, log size, turn, log stretch"""
    kx,ky=np.exp(t[2]+t[4]),np.exp(t[2]-t[4]);c,s=np.cos(t[3]),np.sin(t[3]);x,y=S[:,0]*kx,S[:,1]*ky
    p=np.c_[(x*c-y*s+t[0]+100)*PX,(x*s+y*c+t[1]+140)*PX];nx,ny=S[:,2]/kx,S[:,3]/ky;n=np.c_[nx*c-ny*s,nx*s+ny*c];return p,n/np.hypot(n[:,0],n[:,1])[:,None]
def fit(ph,S):
    t=np.zeros(5)
    for W in(5,5,4,4,3,3,2,2,1.5,1.5,1.5):
        p,n=place(S,t);d,g=ph.look(p,n,W*PX);ok=g>0
        if ok.sum()<40:sys.exit('almost no edges found: check --centre and --circle, or use a straighter photo')
        q=(p/PX-[100,140]);J=np.c_[n[:,0],n[:,1],n[:,0]*q[:,0]+n[:,1]*q[:,1],-n[:,0]*q[:,1]+n[:,1]*q[:,0],n[:,0]*q[:,0]-n[:,1]*q[:,1]][ok];r=d[ok]/PX;w=np.ones(len(r))
        use=5 if W<=3 else 4
        for _ in range(8):
            a=J[:,:use]*w[:,None];u=np.linalg.solve(a.T@J[:,:use]+1e-3*np.eye(use),a.T@r);e=r-J[:,:use]@u;w=1/(1+(e/.35)**2)
        t[:use]+=u
    return t
def turn(S,a):
    c,s=cos(a),sin(a);R=np.array([[c,s],[-s,c]]);o=S.copy();o[:,:2]=S[:,:2]@R;o[:,2:4]=S[:,2:4]@R;return o
def set_hand(ph,S,t):
    """angle (radians) that brings a hand to where the photo has it"""
    best=(-1,0)
    for a in np.radians(np.arange(0,360,.75)):
        p,n=place(turn(S,a),t);d,g=ph.look(p,n,1.1*PX);v=np.mean((g>0)*np.minimum(g,6*ph.floor)*np.exp(-(d/PX)**2));best=max(best,(v,a))
    for w in(.3,.1):
        for a in best[1]+np.radians(np.arange(-4,5)*w):
            p,n=place(turn(S,a),t);d,g=ph.look(p,n,1.1*PX);v=np.mean((g>0)*np.minimum(g,6*ph.floor)*np.exp(-(d/PX*1.5)**2));best=max(best,(v,a))
    return best[1]
def where(x,y):
    h=degrees(atan2(x,-y))%360/30;r=hypot(x,y);h=round(h*2)/2%12 or 12;return f"{r:.0f} from the centre towards {int(h)}{'.30' if h%1 else ''}"
def main():
    A=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    A.add_argument('svg');A.add_argument('photo')
    for k in('circle','centre','out','hands','skip','anchor'):A.add_argument('--'+k)
    A.add_argument('--limit',type=float,default=1.);a=A.parse_args()
    root=ET.parse(a.svg).getroot();kids=list(root);skip=ids(a.skip)
    name=lambda i:kids[i].get('data-part') or f"{i} {kids[i].tag.split('}')[1]}"
    hand={i for i,k in enumerate(kids) if (k.get('data-part') or '').startswith('hand-')}|ids(a.hands)
    tex=set()                          # patterns and fine teeth: too many small lines to match one by one
    for i,k in enumerate(kids):
        x=ET.tostring(k,encoding='unicode')
        if 'clip-path=' in x or 'url(#' in x or x.count('M')>90:tex.add(i)
    if tex-skip:print('left out as pattern:',', '.join(name(i) for i in sorted(tex-skip)))
    skip|=tex;V=visible(root,skip);full=visible(root,set(range(len(kids)))-hand) if hand else {}
    still={i:sample(v) for i,v in V.items() if i not in hand};anchor=ids(a.anchor)
    if not still:sys.exit('the drawing is empty: run model.py first')
    start=np.concatenate(list(still.values()))
    if a.circle:u,px=map(float,a.circle.split('='));px/=u;centre=tuple(map(float,a.centre.split(','))) if a.centre else None
    else:centre,px=find(a.photo,start)
    ph=Photo(a.photo,centre,px)
    t=fit(ph,np.concatenate([S for i,S in still.items() if not anchor or i in anchor]))
    def hit(u):
        p,n=place(start,u);i=(p[:,0]>0)&(p[:,0]<200*PX)&(p[:,1]>0)&(p[:,1]<280*PX);d,g=ph.look(p[i],n[i],4*PX);return float(((g>0)&(np.abs(d)<=.75*PX)).mean())
    good=hit(t);luck=float(np.mean([hit(t+np.array([9*cos(q),9*sin(q),0,0,0])) for q in np.arange(8)*pi/4]))      # the same drawing, moved aside
    print(f'{good*100:.0f}% of the drawn edges lie on an edge in the photo; by chance it would be {luck*100:.0f}%')
    if good<1.35*luck and not os.environ.get('OVERLAY_FORCE'):
        sys.exit('CANNOT MEASURE: this photo has lines everywhere (a pattern, or strong texture), so any drawing would seem to fit. Compare by eye' if luck>.4 else 'NO FIT: the drawing was not found in this photo. Give --circle and --centre, or use a straighter photo')
    if good<2*luck:print('WEAK FIT: the drawing is far off, or this is another watch, or it was placed wrongly. Look at the picture before you use any number')
    print(f'one drawing unit = {ph.native*np.exp(t[2]):.2f} photo pixels; turned {degrees(t[3]):.1f} degrees; height/width {np.exp(-2*t[4]):.3f}')
    if ph.native<2.5:print('NOTE: small photo, differences under 1 unit mean little')
    if abs(t[4])>.012:print('NOTE: the photo is stretched or taken at an angle, or the drawing has the wrong proportions. Compare height and width by hand')
    rows=[];P=[]
    lines=np.full((int(280*PX),int(200*PX)),255,np.uint8)
    for S in still.values():p,_=place(S,t);q=np.int32(p+.5);q=q[(q>=0).all(1)&(q[:,0]<lines.shape[1])&(q[:,1]<lines.shape[0])];lines[q[:,1],q[:,0]]=0
    lines=cv2.erode(lines,np.ones((3,3),np.uint8));others=cv2.distanceTransform(lines,cv2.DIST_L2,5)+1
    for i,S in list(still.items())+[(i,sample(v)) for i,v in full.items()]:
        ang=None
        if i in hand:ang=set_hand(ph,S,t);S=turn(S,ang)
        p,n=place(S,t);d,g=ph.look(p,n,4*PX,None if i in hand else others);d=d/PX;seen=g>0;P.append((p,d,seen))
        # a difference counts when at least 2.5 units of the edge agree on it
        k=5;same=np.zeros(len(S),bool)
        for j in range(len(S)-k+1):
            q=slice(j,j+k)
            if S[j,4]==S[j+k-1,4] and seen[q].all() and np.ptp(d[q])<1.2 and np.abs(d[q]).min()>a.limit:same[q]=True
        need=min(16,max(5,int(len(S)*.12)))                    # ignore short stretches: 8 units, or 12 percent of a small part
        j=0
        while j<len(S):
            e=j
            while e<len(S) and same[e]==same[j] and S[e,4]==S[j,4]:e+=1
            if same[j] and e-j<need:same[j:e]=False
            j=e
        out=(p/PX-[100,140]);sign=np.sign(n[:,0]*out[:,0]+n[:,1]*out[:,1]);rad=d*np.where(sign==0,1,sign)     # + = photo edge further from the centre
        bad=np.abs(np.where(same,d,0));r=dict(i=i,name=name(i),size=f'{np.ptp(S[:,0]):.0f} x {np.ptp(S[:,1]):.0f}',weight=float(np.abs(d[same]).sum()*.5),n=len(S),seen=seen.mean(),med=float(np.median(np.abs(d[seen]))) if seen.any() else 0,share=same.mean(),out=float(np.median(rad[seen])) if seen.any() else 0,turned=ang)
        if same.any():
            j=int(bad.argmax());m=same&(np.hypot(S[:,0]-S[j,0],S[:,1]-S[j,1])<12)&(np.sign(rad)==np.sign(rad[j]));r['worst']=(float(np.median(rad[m])),where(S[j,0],S[j,1]),float(m.sum()*.5))
        rows.append(r)
    print('\nDRAWN EDGES (units; + means the photo edge lies further from the centre)');fine=shown=0;none=[]
    for r in sorted(rows,key=lambda r:-r['weight']):
        if not r['weight'] and r['seen']>=.5:fine+=1;continue
        if not r['weight']:none.append(r['name']);continue
        shown+=1
        if shown>12:continue
        s=f"  {r['name']:<12} ({r['size']}) {r['share']*100:3.0f}% off"
        if 'worst' in r:s+=f"; most: {r['worst'][0]:+.1f} at {r['worst'][1]}, over {r['worst'][2]:.0f} units"
        if r['seen']<.5:s+=f"; {100-r['seen']*100:.0f}% has no edge in the photo"
        print(s)
    if shown>12:print(f'  and {shown-12} smaller ones')
    if none:print('  mostly without an edge in the photo, look yourself:',', '.join(none))
    print(f'  {fine} other parts show no difference over {a.limit:g} unit')
    # the other way round: strong photo edges where nothing is drawn
    import cairosvg
    raw=cv2.imdecode(np.frombuffer(cairosvg.svg2png(url=a.svg,output_width=int(200*PX),background_color='white'),np.uint8),1)
    c_,s_=cos(t[3]),sin(t[3]);kx,ky=np.exp(t[2]+t[4]),np.exp(t[2]-t[4]);ox,oy=(100+t[0])*PX,(140+t[1])*PX
    M=np.float32([[kx*c_,-ky*s_,ox-kx*c_*100*PX+ky*s_*140*PX],[kx*s_,ky*c_,oy-kx*s_*100*PX-ky*c_*140*PX]]);draw=cv2.warpAffine(raw,M,(raw.shape[1],raw.shape[0]),borderValue=(255,255,255))
    ed=cv2.Canny(draw,30,80);near=cv2.distanceTransform(255-ed,cv2.DIST_L2,5)/PX
    body=cv2.warpAffine((cv2.cvtColor(raw,cv2.COLOR_BGR2GRAY)<250).astype(np.uint8)*255,M,(raw.shape[1],raw.shape[0]));body=cv2.morphologyEx(body,cv2.MORPH_CLOSE,np.ones((61,61),np.uint8))
    hi=max(5*ph.floor,1);pe=cv2.Canny(np.clip(ph.gx*8,-32767,32767).astype(np.int16),np.clip(ph.gy*8,-32767,32767).astype(np.int16),hi*8*.5,hi*8,L2gradient=True)
    for (p,d,seen),i in zip(P,list(still)+list(full)):
        if i in hand:cv2.polylines(near.view(),[np.int32(p)],False,0.,int(3*PX))
    miss=((pe>0)&(near>1.6)&(body>0)&(ph.inside>0)).astype(np.uint8);n_,lab,st,_=cv2.connectedComponentsWithStats(miss,connectivity=8);L=[]
    for j in range(1,n_):
        l=max(st[j,2],st[j,3])/PX
        if l>=7:
            ys,xs=np.nonzero(lab==j);m=len(xs)//2;o=np.argsort(xs+ys*1e-3)[m];L.append((l,near[ys,xs].mean(),xs[o]/PX-100-t[0],ys[o]/PX-140-t[1],j))
    L.sort(reverse=True);K=[]
    for q in L:
        if not any(hypot(q[2]-k[2],q[3]-k[3])<5 for k in K):K.append(q)
    L=K;print('\nPHOTO EDGES WITH NOTHING DRAWN NEAR THEM (longest first; can also be reflections, shadow or lettering)')
    for l,q,x,y,j in L[:10]:print(f'  {l:3.0f} units long, {where(x,y)}')
    if not L:print('  none')
    if a.out:
        big=cv2.addWeighted(ph.im,.62,np.full_like(ph.im,255),.10,0)
        for l,q,x,y,j in L:big[cv2.dilate((lab==j).astype(np.uint8),np.ones((3,3),np.uint8))>0]=(255,60,255)
        for p,d,seen in P:
            for (x,y),e,k in zip(p,np.abs(d),seen):
                cv2.circle(big,(int(x*8),int(y*8)),int(1.7*8),(170,170,170) if not k else (90,220,60) if e<=.5*a.limit else (40,210,255) if e<=a.limit else (40,40,255),-1,cv2.LINE_AA,3)
        both=np.hstack([big,draw]);hh=int(PX*104);cy=int(PX*140);cv2.imwrite(a.out,both[cy-hh:cy+hh])
        print(f'\npicture: {a.out}  green within {a.limit/2:g}, yellow within {a.limit:g}, red more, grey no edge found, pink photo edge with nothing drawn')
if __name__=='__main__':main()
