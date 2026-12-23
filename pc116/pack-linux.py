"""Prepare only the 116 Linux AppImage for HODLmind's existing GitHub pickup."""
from pathlib import Path
import os,hashlib,datetime,json,re,sys
app=Path(sys.argv[1])
dst=Path(sys.argv[2])
sha=os.environ['GITHUB_SHA']
if not re.fullmatch('[a-f0-9]{40}',sha):raise SystemExit('Unknown source')
if not app.is_file() or app.is_symlink():raise SystemExit('Missing AppImage')
b=app.read_bytes()
if not (50000000<len(b)<300000000 and b[:5]==b'\x7fELF\x02' and b[18:20]==b'\x3e\x00'):raise SystemExit('Wrong architecture or size')
dst.mkdir()
name='HODLmind-linux.AppImage'
entry={'file':name,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'version':'0.1.113-hm.116'}
size=80*1024**2
if len(b)>size:
    entry['parts']=[]
    for i in range(0,len(b),size):
        part=name+'.part%02d'%(1+i//size)
        (dst/part).write_bytes(b[i:i+size])
        entry['parts'].append(part)
else:
    (dst/name).write_bytes(b)
h=hashlib.sha256()
for p in entry.get('parts',[name]):h.update((dst/p).read_bytes())
if h.hexdigest()!=entry['sha256']:raise SystemExit('Piece mismatch')
info={'built':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'version':entry['version'],'commit':sha,'files':[entry]}
(dst/'info.json').write_text(json.dumps(info,indent=1)+'\n')
print('Linux only',entry['sha256'],entry['bytes'])
