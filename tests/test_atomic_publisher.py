import os, pathlib, subprocess, tempfile

publisher = pathlib.Path('scripts/publish_article_atomic.sh').resolve()
root = pathlib.Path(tempfile.mkdtemp(prefix='atomic-publish-'))
def run(*args, cwd=None, check=True):
    return subprocess.run(args, cwd=cwd, check=check, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)

remote=root/'remote.git'; work=root/'work'; other=root/'other'
run('git','init','--bare','--initial-branch=main',str(remote))
run('git','clone',str(remote),str(work))
run('git','config','user.email','test@example.invalid',cwd=work)
run('git','config','user.name','Test',cwd=work)
(work/'scripts').mkdir()
(work/'scripts/check_site.py').write_text('from pathlib import Path\nassert Path("article/index.html").exists() == Path("assets/social/preview.jpg").exists(), "article and preview must be paired"\n')
run('git','add','.',cwd=work); run('git','commit','-m','base',cwd=work); run('git','push','-u','origin','main',cwd=work)
base=run('git','rev-parse','HEAD',cwd=work).stdout.strip()
run('git','checkout','-b','publish-ready/demo',cwd=work)
(work/'article').mkdir(); (work/'article/index.html').write_text('article')
run('git','add','.',cwd=work); run('git','commit','-m','article only',cwd=work)
r=run('bash',str(publisher),cwd=work,check=False)
assert r.returncode != 0, r.stdout
assert run('git','--git-dir',str(remote),'rev-parse','main').stdout.strip()==base
print('PASS: missing preview blocks publication')
(work/'assets/social').mkdir(parents=True); (work/'assets/social/preview.jpg').write_text('preview')
run('git','add','.',cwd=work); run('git','commit','-m','preview',cwd=work)
r=run('bash',str(publisher),cwd=work); tip=run('git','--git-dir',str(remote),'rev-parse','main').stdout.strip()
assert run('git','--git-dir',str(remote),'rev-parse',tip+'^').stdout.strip()==base
files=run('git','--git-dir',str(remote),'diff-tree','--no-commit-id','--name-only','-r',tip).stdout
assert 'article/index.html' in files and 'assets/social/preview.jpg' in files
print('PASS: article and preview published together in one commit')
run('git','clone',str(remote),str(other)); run('git','config','user.email','test@example.invalid',cwd=other); run('git','config','user.name','Test',cwd=other)
run('git','checkout','-b','publish-ready/stale',cwd=other)
(other/'change').write_text('pending'); run('git','add','.',cwd=other); run('git','commit','-m','pending',cwd=other)
run('git','checkout','main',cwd=work); run('git','pull','--ff-only',cwd=work)
(work/'parallel').write_text('concurrent'); run('git','add','.',cwd=work); run('git','commit','-m','concurrent',cwd=work); run('git','push','origin','main',cwd=work)
newbase=run('git','--git-dir',str(remote),'rev-parse','main').stdout.strip()
r=run('bash',str(publisher),cwd=other,check=False)
assert r.returncode != 0 and 'must include the current main' in r.stdout, r.stdout
assert run('git','--git-dir',str(remote),'rev-parse','main').stdout.strip()==newbase
print('PASS: stale branch cannot overwrite a concurrent main update')
