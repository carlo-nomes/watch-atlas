"""python3 tools/builder/test_strict.py   The builder must refuse incomplete or unknown input, and say where."""
import os,sys,copy;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from build import load,build
from parts import SpecError
FULL=load(H+'/../../watches/119/spec.yaml');S={k:v for k,v in FULL.items() if k in('watch','mm','colours','ring','track','markers','hands')};S7=load(H+'/tests/107.yaml')
C4=load(H+'/tests/104full.yaml');OP=load(H+'/tests/options.yaml');O3=load(H+'/tests/options3.yaml')
def drop(p):
    def g(s):
        for k in p[:-1]:s=s[k]
        del s[p[-1]]
    return g
def put(p,v):
    def g(s):
        for k in p[:-1]:s=s[k]
        s[p[-1]]=v
    return g
CASES=[(S,drop(['hands','minute','length']),'hands.minute.length'),(S,drop(['hands','from']),'hands.from'),(S,drop(['hands','minute','tail']),'hands.minute.tail'),(S,drop(['ring','edge']),'ring.edge'),(S,drop(['ring','screws']),'ring.screws'),
 (S,drop(['markers','each','line']),'markers.1.line'),(S,put(['hands','minute','shape'],'feather'),'New shape'),(S,put(['hands','minute','widht'],3),'unknown key widht'),(S,put(['hands','minute','fill'],'gold'),"colour 'gold'"),
 (S,put(['hands','order'],['hour','minute']),'leaves out second'),(S7,put(['ring','screws','slot'],[1,2]),'one angle for each screw'),(S,put(['crown'],{}),'unknown part crown'),
 (FULL,put(['band','start'],89),'space of about'),(FULL,put(['band','half'],[[56,41],[150,31]]),'wider'),(FULL,put(['band','sheen'],1),'unknown key sheen'),(FULL,drop(['band','curve']),'band.curve'),(FULL,drop(['crowns',0,'z']),'crowns[0].z'),
 (FULL,drop(['heights']),'heights is missing'),(FULL,put(['case','sides'],[[0,73],[30,68],[20,71]]),'run outwards'),(FULL,put(['band','gap'],6),'but the drawing has'),
 (FULL,put(['lettering','lines',2,'text'],'TUDOR GENEVE'),'holds the name "tudor"'),(C4,put(['lettering','lines',3,'text'],'Speedmaster'),'holds the name "speedmaster"'),(C4,drop(['small_dials','list',0,'shows']),'list[0].shows'),
 (C4,drop(['hands','stopwatch','angle']),'stopwatch.angle'),(C4,put(['order'],['hands','nose']),'order'),(C4,put(['small_dials','from'],'TODO'),'name the photo'),(OP,put(['windows','list',0,'moon','x'],40),'outside its window'),
 (OP,put(['back','items',2,'a1'],200),'must run up'),
 (O3,put(['band','studs','slots'],[1,2]),'4 angles needed'),(O3,drop(['band','sections',0,'edge']),'sections[0].edge'),(O3,put(['custom',0,'z'],'moon'),'custom'),(FULL,put(['case','middle'],{'r':50,'low':4,'high':20}),'open from 12 and 6')]
bad=0
for s,g,want in CASES:
    s=copy.deepcopy(s);g(s)
    try:
        build(s)
        if 'back' in s:import watch;watch.back_art(s)
        msg='was accepted'
    except SpecError as e:msg=str(e)
    ok=want in msg;bad+=not ok;print('ok ' if ok else 'BAD',want,'->',msg)
s=copy.deepcopy(S);s['hands']['minute']['length']='13.342mm';a=build(s)['hands'];b=build(S)['hands'];ok=a==b;bad+=not ok;print('ok ' if ok else 'BAD','millimetres give the same drawing')
sys.exit(bool(bad))
