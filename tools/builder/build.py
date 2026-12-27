"""python3 tools/builder/build.py spec.yaml [out.svg]   Draws the parts in a spec file."""
import os,sys,copy,yaml
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from parts import *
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
    if 'like' in s:s=merge(load(os.path.join(os.path.dirname(file),str(s.pop('like'))+'.yaml')),s)
    return s
def build(spec):
    """[(name, svg)] in drawing order"""
    top={'watch','mm','colours','ring','track','markers','hands','like'};x=set(spec)-top
    if x:raise SpecError('unknown part '+', '.join(sorted(x)))
    for k in('watch','mm','colours'):
        if k not in spec:raise SpecError(k+' is missing')
    c=Ctx(float(spec['mm']),spec['colours']);return {k:PARTS[k](Node(spec[k],k,c)) for k in PARTS if k in spec}
def svg(groups):return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 280" font-family="Arial, Helvetica, sans-serif" text-anchor="middle">'+''.join(f'<g data-part="{n}">{s}</g>' if n else s for n,s in groups)+'</svg>'
if __name__=='__main__':
    try:B=build(load(sys.argv[1]))
    except SpecError as e:sys.exit(f'{sys.argv[1]}: {e}')
    out=svg([g for k in B for g in B[k]])
    open(sys.argv[2],'w').write(out) if len(sys.argv)>2 else print(out)
