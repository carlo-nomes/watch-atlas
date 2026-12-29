"""Publish gate. python3 tools/publish_gate.py [commit]   (default HEAD). Exit code 1 when that commit may not go live.
Tests the commit itself in a temporary copy, not the working folder: every watch, every brand text, and that docs/ is what build.py makes.
.githooks/pre-push runs it before a push to main, .github/workflows/publish.yml runs it again before the site goes live."""
import filecmp,os,shutil,subprocess,sys,tempfile
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def files(d):return {os.path.relpath(os.path.join(p,x),d) for p,_,f in os.walk(d) for x in f}
def main(commit):
    bad=[]
    with tempfile.TemporaryDirectory() as t:
        a=subprocess.Popen(['git','-C',R,'archive',commit],stdout=subprocess.PIPE)
        x=subprocess.run(['tar','-x','-C',t],stdin=a.stdout);a.stdout.close()
        if a.wait() or x.returncode:sys.exit(f'publish gate: cannot read commit {commit}')
        old,new=f'{t}/docs-committed',f'{t}/docs'
        if os.path.isdir(new):shutil.move(new,old)
        else:os.makedirs(old)
        for s in('check.py','check_brands.py','build.py'):
            r=subprocess.run([sys.executable,f'{t}/tools/{s}'],cwd=t,capture_output=True,text=True)
            if r.returncode:
                bad.append(f'tools/{s} fails')
                print('\n'.join(l for l in (r.stdout+r.stderr).splitlines() if not l.endswith(' ok')))
        if not any('build.py' in b for b in bad):
            A,B=files(old),files(new);D=sorted((A^B)|{f for f in A&B if not filecmp.cmp(f'{old}/{f}',f'{new}/{f}',shallow=False)})
            if D:bad.append(f'docs/ is not what build.py makes ({len(D)} files differ, such as docs/{D[0]}): run python3 tools/build.py and commit docs/')
    print('publish gate:','BLOCKED\n  '+'\n  '.join(bad) if bad else 'ok')
    return 1 if bad else 0
if __name__=='__main__':sys.exit(main(sys.argv[1] if len(sys.argv)>1 else 'HEAD'))
