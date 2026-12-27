"""Low-resolution stand-in for a watch that has a page but no drawing yet. build.py calls it.
Only case shape, crown place and colours, from `traits`. No dial details: those are not known to be right before the watch is drawn.
python3 tools/placeholder.py out.png   one of every case shape, to look at"""
import sys
CELL=8;NX,NY=25,35                                                      # 25 x 35 blocks on the usual 200 x 280 picture; the middle block is the dial centre
CASE={'steel':'#c3c8cb','yellow-gold':'#dcb563','rose-gold':'#d9a184','two-tone':'#c3c8cb','black':'#2b2e32','white':'#eceeee','bronze':'#a9793f','coloured':'#7f97ad'}
DIAL={'black':'#1b1d20','white':'#f4f4f0','silver':'#dfe2e3','cream':'#efe6cd','grey':'#8b9196','blue':'#24497a','green':'#2f5a41','brown':'#5b3b26','red':'#a8322b','orange':'#dd7a2a','yellow':'#e6c23c','gold':'#d8b469','salmon':'#e2a78c','multicolour':'#8b9196','open':'#8b9196','screen':'#aab39c'}
BAND={'steel':'#aeb4b8','gold':'#cfa553','two-tone':'#aeb4b8','black':'#25272a','brown':'#5f3d28','tan':'#b98a58','blue':'#2c4a73','green':'#40583f','red':'#8f2f2a','white':'#e6e8e8','grey':'#7d8388','other':'#7d8388','none':None}
def dark(c,k=.8):return '#'+''.join(f'{int(int(c[i:i+2],16)*k):02x}' for i in(1,3,5))
sup=lambda a,b,n:lambda x,y:abs(x/a)**n+abs(y/b)**n<=1
def octagon(a,b,c):return lambda x,y:abs(x)<=a and abs(y)<=b and abs(x)/a+abs(y)/b<=c
SHAPE={'round':(sup(76,76,2),sup(60,60,2)),'cushion':(sup(76,76,3.6),sup(59,59,2)),'tonneau':(lambda x,y:abs(y)<=92 and abs(x)<=70-(y/92)**2*18,lambda x,y:abs(y)<=70 and abs(x)<=52-(y/70)**2*12),
 'square':(sup(70,70,12),sup(54,54,12)),'rectangle':(sup(60,84,14),sup(44,66,14)),'octagon':(octagon(76,76,1.45),octagon(58,58,1.45)),'oval':(sup(77,63,2.1),sup(60,45,2.1)),
 'asymmetric':(lambda x,y:(x/76)**2+(y/76)**2<=1 or (0<x<=76 and -72<=y<=-20),sup(59,59,2)),'other':(sup(78,70,2.8),sup(62,52,2.8))}
def placeholder(t):
    outer,inner=SHAPE.get(t.get('case_shape'),SHAPE['round']);case=CASE.get(t.get('case_colour'),CASE['steel']);dial=DIAL.get(t.get('dial_colour'),DIAL['silver']);band=BAND.get(t.get('band_colour'));feats=t.get('features') or []
    two=t.get('case_colour')=='two-tone';ring=t.get('ring') not in('plain','none',None);g=[[None]*NX for _ in range(NY)]
    crown=set()                                                         # three blocks against the edge of the case
    for a in(-1,0,1):
        dx,dy=(0,-1) if 'crown-at-12' in feats else (-1,0) if 'crown-left' in feats else (1,0);b=a+(4 if 'crown-at-4' in feats and dx else 0);x,y=(a,0) if dy else (0,b)
        while outer(x*CELL,y*CELL):x+=dx;y+=dy
        crown.add((x,y))
    m=max(x*dx+y*dy for x,y in crown);crown=crown if 'crown-at-4' in feats else {(x,y) if dy else (m*dx,y) for x,y in crown}
    for j in range(NY):
        for i in range(NX):
            x,y=(i-NX//2)*CELL,(j-NY//2)*CELL;c=None
            if band and abs(x)<=(36 if abs(y)<104 else 32):c=band if (i+j)%2 or t.get('band_colour') in('steel','gold','two-tone') and j%2 else dark(band,.88)
            if two and abs(x)<=12 and c:c='#dcb563'
            if (i-NX//2,j-NY//2) in crown:c=dark(case,.75)
            if outer(x,y):
                c=case
                if not(outer(x+CELL,y) and outer(x-CELL,y) and outer(x,y+CELL) and outer(x,y-CELL)):c=dark(case,.72)
                elif ring:c='#dcb563' if two else dark(case,.88)
            if inner(x,y):
                c=dial
                if t.get('dial_colour') in('open','multicolour'):c=dial if (i+j)%2 else dark(dial,.75)
            g[j][i]=c
    o=''
    for j,row in enumerate(g):
        i=0
        while i<NX:
            k=i
            while k<NX and row[k]==row[i]:k+=1
            if row[i]:o+=f'<path fill="{row[i]}" d="M{i*CELL} {j*CELL}h{(k-i)*CELL}v{CELL}h-{(k-i)*CELL}z"/>'
            i=k
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" shape-rendering="crispEdges">{o}</svg>'
if __name__=='__main__':
    import cairosvg,io
    from PIL import Image
    S=[dict(case_shape=s,case_colour=c,dial_colour=d,band_colour=b,ring=r,features=f) for s,c,d,b,r,f in(('round','steel','cream','brown','plain',[]),('cushion','rose-gold','black','black','plain',[]),('tonneau','black','open','black','screws',[]),('square','steel','blue','steel','plain',[]),('rectangle','yellow-gold','white','black','plain',[]),('octagon','steel','blue','steel','screws',[]),('oval','yellow-gold','green','gold','plain',[]),('asymmetric','steel','black','black','plain',['crown-left']),('other','white','open','black','plain',['crown-at-12']),('round','two-tone','black','two-tone','dive-scale',['crown-at-4']))]
    im=Image.new('RGB',(1500,840),'white')
    for i,t in enumerate(S):im.paste(Image.open(io.BytesIO(cairosvg.svg2png(placeholder(t).encode(),output_width=290,background_color='white'))).convert('RGB'),(i%5*300,i//5*420))
    im.save(sys.argv[1])
