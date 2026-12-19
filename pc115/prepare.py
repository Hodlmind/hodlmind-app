"""Reproduce and check the reviewed 115 app from two clean, pinned checkouts."""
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
shutil.copyfile(root/'NOTICE-HODLmind.txt',ours/'NOTICE-HODLmind.txt')
run(ours/'brand.py',source,ours)
for f in 'first_screen signin_words plan_words app_tidy mac_signin app_signin welcome_signin reconnect picker_landing vault_home home_ideas'.split():
    run(ours/(f+'.py'),source)
lf()
for f in ['reliability','startup','branding']:run(root/(f+'.py'),source)
run(root/'auth-fixture.py',d)
base=json.loads(cfg.read_bytes())
check(base['identifier']=='org.hodlmind.notes' and base['productName']=='HODLmind','app identity')
base['version']='0.1.113-hm.115'
cfg.write_bytes((json.dumps(base,indent=2)+'\n').encode())
f=d/'src-tauri/src/folder_safety.rs'
t=f.read_text()
before='        assert_eq!(nest_vaults_root(&h.join("Sync/baalda vaults"), None), h.join("Sync/baalda vaults"));'
check(t.count(before)==1 and t.index(before)>t.index('#[cfg(test)]'),'folder test')
f.write_bytes(t.replace(before,'        let lowercase = h.join("Sync").join(ROOT_DIR_NAME.to_ascii_lowercase());\n        assert_eq!(nest_vaults_root(&lowercase, None), lowercase);').encode())
lf()
patch=(root/'sync.patch').read_bytes().replace(b'\r\n',b'\n')
subprocess.run(['git','apply','--no-index','--directory=app/apps/desktop','-'],input=patch,cwd=source,check=True)
paths=[]
for sub in ('src','src-tauri/src','public','src-tauri/capabilities'):
    paths.extend(p for p in (d/sub).rglob('*') if p.is_file())
paths.extend(d/n for n in ('index.html','src-tauri/tauri.hodlmind.conf.json','src-tauri/tauri.conf.json','src-tauri/Cargo.toml','src-tauri/Cargo.lock','src-tauri/Info.plist','src-tauri/entitlements.plist','src-tauri/build.rs','package.json','vite.config.ts','tsconfig.json'))
check(len(paths)==1047 and all(f.is_file() and not f.is_symlink() for f in paths),'inventory')
data=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(d).as_posix()+'\n' for p in sorted(paths,key=lambda item:item.relative_to(d).parts))
check(hashlib.sha256(data.encode()).hexdigest()=='9500a8abef92a0778f11221b3da15aefcbd807bce3e325fe32e71ce21dd82c41','source differs from Mac 115')
print('All 1047 desktop inputs match the Mac 115 build.')
