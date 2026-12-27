"""python3 tools/builder/new_spec.py 126 107full   Starts watches/126/spec.yaml and model.py from the nearest example.
Examples: 119 (sides run into lugs, steel bracelet), 102full (round, separate lugs, leather), 104full (chronograph), 105full (rectangle, side bars),
107full (no lugs, angular ring, movement at the back), 125full (cushion, wire loops), options (every other option).
Every `from` is set to TODO: the builder refuses to draw a part until you have measured it and named the photo."""
import os,sys,re
H=os.path.dirname(os.path.abspath(__file__));W=os.path.join(H,'..','..','watches');n,ex=f'{int(sys.argv[1]):03d}',sys.argv[2]
src=f'{H}/tests/{ex}.yaml' if os.path.exists(f'{H}/tests/{ex}.yaml') else f'{W}/{ex}/spec.yaml';out=f'{W}/{n}/spec.yaml'
if os.path.exists(out):sys.exit(out+' exists already')
s=open(src).read();s=re.sub(r'(\bfrom: )(?!-?[\d.])[^\n,}]*',r'\1TODO',s);s=re.sub(r'^watch: .*$',f'watch: {int(n)}',s,flags=re.M);s=re.sub(r'^#.*\n','',s,flags=re.M)
os.makedirs(f'{W}/{n}',exist_ok=True);open(out,'w').write(f'# Started from {ex}. Replace every number by one measured on photos of this watch, and name the photo in `from`.\n'+s)
open(f'{W}/{n}/model.py','w').write("""# All numbers are in spec.yaml.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
parts=make(__file__)
if __name__=='__main__':finish(__file__,parts)
""")
print(out,'and model.py written')
