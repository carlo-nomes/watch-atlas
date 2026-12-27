"""python3 tools/builder/build.py spec.yaml [out.svg]   Draws the parts in a spec file."""
import os,sys,copy,yaml
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from parts import *
import dialparts
from backparts import drawing
def merge(a,b):
    """b over a: blocks are merged key by key, lists and values are replaced"""
    if isinstance(a,dict) and isinstance(b,dict) and not ('shape' in b and b.get('shape')!=a.get('shape')):
        o=copy.deepcopy(a)
        for k,v in b.items():o[k]=merge(a[k],v) if k in a else v
        return o
    return copy.deepcopy(b)
class Loader(yaml.SafeLoader):pass
Loader.yaml_implicit_resolvers={k:[r for r in v if r[0]!='tag:yaml.org,2002:int' or 0] for k,v in yaml.SafeLoader.yaml_implicit_resolvers.items()}
import re
Loader.add_implicit_resolver('tag:yaml.org,2002:int',re.compile(r'^[-+]?\d+$'),list('-+0123456789'))   # 10:08 stays a time, not a number in base 60
def load(file):
    s=yaml.load(open(file),Loader)
    if 'like' in s:                        # a file next to this one, or the spec of another watch
        k=str(s.pop('like'));a=os.path.join(os.path.dirname(file),k+'.yaml');b=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','watches',k,'spec.yaml')
        s=merge(load(a if os.path.exists(a) else b),s)
    return s
circle_=lambda r:[(r*sin(D(i*4)),-r*cos(D(i*4))) for i in range(90)]
ORDER=['band','guards','crowns','case','ring','dial','screen','track','small_dials','markers','windows','lettering','hands','magnifier']
def build(spec):
    """{part: [(name, svg)]} in drawing order. Case, crowns and band also leave their 3D parts in build.solid"""
    top={'watch','mm','colours','like','heights','custom','order','back',*ORDER};x=set(spec)-top
    if x:raise SpecError('unknown part '+', '.join(sorted(x)))
    spec={**spec,**{k:[] for k in('guards','custom','crowns') if spec.get(k)=='none'}}
    for k in('watch','mm','colours'):
        if k not in spec:raise SpecError(k+' is missing')
    c=Ctx(float(spec['mm']),spec['colours']);c.watch=spec['watch'];O={k:PARTS[k](Node(spec[k],k,c)) for k in PARTS if k in spec};build.solid={}
    if 'dial' in spec:
        n=Node(spec['dial'],'dial',c);n.raw('from');O['dial']=[]
        for q in n.subs('layers'):O['dial'].append(('dial',area(q)));q.done()
        if n.has('patterns'):O['dial']+=[('dial-pattern',pattern(q)) for q in n.subs('patterns')]
        n.done()
    if 'case' in spec:
        import body,chain
        for k in('band','crowns','heights'):
            if k not in spec:raise SpecError(k+' is missing (a case needs it for the side views)')
        C=body.Case(Node(spec['case'],'case',c));H=Node(spec['heights'],'heights',c);C.cover=(outline(H.sub('ring')) if not H.sub('ring').has('low') else circle_(70)) if H.raw('ring')!='none' else C.closed
        B=(chain.Chain if spec['band'].get('kind')=='chain' else body.Strap)(Node(spec['band'],'band',c),C);O['case']=C.front;O['band']=C.under+B.front;K=[body.knob(Node(q,f'crowns[{i}]',c)) for i,q in enumerate(spec['crowns'])];O['crowns']=[('crown',s) for _,s in K]
        G=[body.guards(Node(q,f'guards[{i}]',c)) for i,q in enumerate(spec.get('guards') or [])];O['guards']=[('guard',s) for _,s,_ in G]
        build.solid=dict(case=C,band=B,knobs=[p for q,_ in K for p in q]+[p for p,_,_ in G],heights=H)
    for i,q in enumerate(spec.get('custom') or []):
        n=Node(q,f'custom[{i}]',c);after=n.pick('after',*ORDER);z=n.pick('z','dial','ring','slope','band','case');n.raw('from');O.setdefault(after,[]).append(('custom" data-z="'+z,n.raw('svg') if n.has('svg') else drawing(n.subs('items'))));n.done()
    seq=ORDER
    if 'order' in spec:                                                  # dial parts in another order, for example markers under the small dials
        q=spec['order'];d=[k for k in ORDER if k in q]
        if sorted(q)!=sorted(d):raise SpecError('order: unknown or double part')
        it=iter(q);seq=[next(it) if k in q else k for k in ORDER]
    return {k:O[k] for k in seq if k in O}
def svg(groups):return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(f'<g data-part="{n}">{s}</g>' if n else s for n,s in groups)+'</svg>'
if __name__=='__main__':
    try:B=build(load(sys.argv[1]))
    except SpecError as e:sys.exit(f'{sys.argv[1]}: {e}')
    out=svg([g for k in B for g in B[k]])
    open(sys.argv[2],'w').write(out) if len(sys.argv)>2 else print(out)
