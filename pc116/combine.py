"""Check the tested artifacts from this run before publishing either of them."""
import hashlib,json,os,datetime,shutil
from pathlib import Path
version='0.1.113-hm.116'
commit=os.environ['GITHUB_SHA']
out=Path('handover')
out.mkdir()
rows=[]
def check(ok):
    if not ok:raise SystemExit('Hold. Build handoff mismatch')
for osname,name in [('linux','HODLmind-linux.AppImage'),('windows','HODLmind-windows-setup.exe')]:
    folder=Path('artifacts')/osname
    meta=json.loads((folder/'info.json').read_bytes())
    check(meta['version']==version and meta['commit']==commit and len(meta['files'])==1)
    row=meta['files'][0]
    check(row['version']==version and row['file']==name)
    parts=row.get('parts',[name])
    check(parts==[name] or (osname=='linux' and 2<=len(parts)<=4 and parts==[name+'.part%02d'%(i+1) for i in range(len(parts))]))
    check(sorted(p.name for p in folder.iterdir())==sorted(parts+['info.json']))
    h=hashlib.sha256()
    size=0
    for part in parts:
        src=folder/part
        check(src.is_file() and not src.is_symlink() and 0<src.stat().st_size<95000000)
        shutil.copyfile(src,out/part)
        block=(out/part).read_bytes()
        h.update(block)
        size+=len(block)
    check(size==row['bytes'] and h.hexdigest()==row['sha256']==os.environ[osname.upper()+'_HASH'])
    rows.append({k:row[k] for k in ('version','file','sha256','bytes','parts') if k in row})
(out/'info.json').write_text(json.dumps(dict(version=version,commit=commit,built=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),files=rows),indent=1)+'\n')
print('Both installers match the tested builds.')
