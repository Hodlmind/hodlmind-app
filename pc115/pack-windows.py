"""Prepare the single Windows NSIS installer for the normal HODLmind updater."""
from pathlib import Path
import os,hashlib,datetime,json,re,sys
app=Path(sys.argv[1])
dst=Path(sys.argv[2])
sha=os.environ['GITHUB_SHA']
if not re.fullmatch('[a-f0-9]{40}',sha):raise SystemExit('Unknown source')
if not app.is_file() or app.is_symlink() or app.name!='HODLmind_0.1.113-hm.115_x64-setup.exe':raise SystemExit('Wrong Windows installer')
b=app.read_bytes()
if not (15000000<len(b)<95000000 and b[:2]==b'MZ'):raise SystemExit('Wrong installer or size')
pe=int.from_bytes(b[60:64],'little')
if b[pe:pe+4]!=b'PE\x00\x00':raise SystemExit('Missing PE header')
sha256=hashlib.sha256(b).hexdigest()
if sha256!=os.environ['TESTED_SHA256'].lower():raise SystemExit('File changed since installation test')
dst.mkdir()
name='HODLmind-windows-setup.exe'
entry={'file':name,'sha256':sha256,'bytes':len(b),'version':'0.1.113-hm.115'}
(dst/name).write_bytes(b)
if hashlib.sha256((dst/name).read_bytes()).hexdigest()!=sha256:raise SystemExit('Copy failed')
info={'built':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'version':entry['version'],'commit':sha,'files':[entry]}
(dst/'info.json').write_bytes((json.dumps(info,indent=1)+'\n').encode())
print('Windows only',sha256,entry['bytes'])
