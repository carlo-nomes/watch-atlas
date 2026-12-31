"""Turn views. python3 tools/turn.py 29 [30 ...]  (or the word all)
Runs watches/NNN/model.py, takes its 3D parts and writes watches/NNN/turn.svg:
one group per view (v_front, v_back, v_left, v_right, v_top, v_bottom, v_m75 ... v_p75), all centred, same scale."""
import sys,os,re,runpy,subprocess
R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'watches')
ANGLES=[-75,-60,-45,-30,-15,15,30,45,60,75]
def uniq(s,pre):
    for i in set(re.findall(r'\bid="([^"]+)"',s)):
        s=s.replace(f'id="{i}"',f'id="{pre}{i}"').replace(f'url(#{i})',f'url(#{pre}{i})').replace(f'href="#{i}"',f'href="#{pre}{i}"')
    return s
def stamp(d):
    """says from which files a turn.svg was made. check.py uses it to find a turn.svg that is out of date"""
    import hashlib
    return hashlib.md5(b''.join(open(f'{d}/{f}','rb').read() for f in('model.py','spec.yaml','front.svg','back.svg') if os.path.exists(f'{d}/{f}'))).hexdigest()[:12]
def one(n):
    d=f'{n:03d}';sys.path[:0]=[f'{R}/{d}',R];os.chdir(R);import kit
    cap={}
    def fake(n_,parts,label='Bottom'):cap['parts']=parts
    kit.sheet=fake;sys.argv=[f'{R}/{d}/model.py']
    runpy.run_path(f'{R}/{d}/model.py',run_name='__main__')
    if 'parts' not in cap:raise SystemExit(f'{d}: model.py did not call sheet()')
    P=cap['parts'];E=kit.END;o=[]
    cut=lambda b:f'<g clip-path="url(#cut)">{b}</g>'
    o.append(('front',cut('<use href="#front"/>')))
    for t in ANGLES:
        V=kit.turned(abs(t));k=V.pr
        if t<0:V=kit.View(V.name,(lambda x,y,z,c=kit.cos(kit.D(t)),s=kit.sin(kit.D(t)):(x*c-z*s,y)),(kit.sin(kit.D(t)),0,kit.cos(kit.D(t))),t)
        V.name='turned30' if abs(t)<40 else 'turned50'
        o.append((('m' if t<0 else 'p')+str(abs(t)),uniq(kit.render(P,V),f'a{t}_'.replace('-','m'))))
    for k in('left','right','top','bottom'):o.append((k,uniq(kit.render(P,kit.VIEWS[k]),k[0]+'_')))
    o.append(('back',cut(uniq(kit.inner_svg(f'{d}/back.svg'),'bk_'))))
    defs=f'<g id="front">{kit.inner_svg(f"{d}/front.svg")}</g>'+''.join(f'<g id="{k}">{v}</g>' for k,v in kit.DEFS.items())
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-100 -{E} 200 {2*E}" data-src="{stamp(f"{R}/{d}")}"><defs>{defs}<clipPath id="cut"><rect x="-100" y="-{E}" width="200" height="{2*E}"/></clipPath></defs>'+''.join(f'<g data-v="{k}" class="v">{b}</g>' for k,b in o)+'</svg>'
    open(f'{R}/{d}/turn.svg','w').write(svg);print(d,len(svg)//1024,'KB')
if __name__=='__main__':
    if len(sys.argv)<2:sys.exit('Give watch numbers, or the word all to rebuild every watch.')
    ns=[int(x) for x in sorted(os.listdir(R)) if x.isdigit()] if sys.argv[1:]==['all'] else [int(a) for a in sys.argv[1:]]
    if len(ns)==1:one(ns[0])
    else:
        bad=[n for n in ns if subprocess.run([sys.executable,__file__,str(n)]).returncode]
        print('failed:',bad)
