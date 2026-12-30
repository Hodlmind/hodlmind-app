"""Reproduce and check the reviewed 118 app from two clean, pinned checkouts."""
import hashlib,json,shutil,sys,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
ours=root.parent/'app'
source=Path('source').resolve()
d=source/'app/apps/desktop'
cfg=d/'src-tauri/tauri.hodlmind.conf.json'
def check(ok,msg):
    if not ok:raise SystemExit('Hold: '+msg)
def lf():
    if sys.platform!='win32':return
    for base in ('src','src-tauri/src','src-tauri/capabilities','public'):
        for p in (d/base).rglob('*'):
            if p.is_file() and p.suffix in {'.tsx','.ts','.css','.html','.rs','.js','.json','.svg','.md'}:
                b=p.read_bytes()
                if b'\r\n' in b:p.write_bytes(b.replace(b'\r\n',b'\n'))
    for name in ('index.html','src-tauri/Cargo.toml','src-tauri/tauri.hodlmind.conf.json','src-tauri/Info.plist','src-tauri/tauri.conf.json','vite.config.ts','package.json'):
        p=d/name
        if p.exists():p.write_bytes(p.read_bytes().replace(b'\r\n',b'\n'))
def run(script,*args):
    subprocess.run([sys.executable,'-I','-X','utf8',str(script),*map(str,args)],check=True)
if len(sys.argv)==1:run(root.parent/'pc117/prepare.py')
else:check(sys.argv[1:]==['--prepared-117'],'unexpected arguments')
patch=(root/'desktop.patch').read_bytes().replace(b'\r\n',b'\n')
check(hashlib.sha256(patch).hexdigest()=='a6900a992e847ba052f8a83cd2bb9e7fc0770487a6e0edc33e3c2835eeac750a','unverified desktop patch')
subprocess.run(['git','apply','--no-index','--directory=app/apps/desktop','-'],input=patch,cwd=source,check=True)
paths=[]
for sub in ('src','src-tauri/src','public','src-tauri/capabilities'):
    paths.extend(p for p in (d/sub).rglob('*') if p.is_file())
paths.extend(d/n for n in ('index.html','src-tauri/tauri.hodlmind.conf.json','src-tauri/tauri.conf.json','src-tauri/Cargo.toml','src-tauri/Cargo.lock','src-tauri/Info.plist','src-tauri/entitlements.plist','src-tauri/build.rs','package.json','vite.config.ts','tsconfig.json'))
check(len(paths)==1055 and all(f.is_file() and not f.is_symlink() for f in paths),'inventory')
data=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(d).as_posix()+'\n' for p in sorted(paths,key=lambda item:item.relative_to(d).parts))
check(hashlib.sha256(data.encode()).hexdigest()=='b3a340469a41eb2a00d678e51d93d1260dfebd13accdfe0ab6430e4333b4173d','source differs from Mac 118')
print('All 1055 desktop inputs match the Mac 118 build.')
