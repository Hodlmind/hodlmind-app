"""Check compiled web content and local identity without reading any real vault."""
from pathlib import Path
import re, sys, json
source=Path(sys.argv[1])
dist=source/'dist'
config=json.loads((source/'src-tauri/tauri.hodlmind.conf.json').read_text())
def require(ok,msg):
    if not ok: raise SystemExit('HODLmind branding check failed. '+str(msg))
require(config['plugins']['updater']['endpoints']==['https://door.hodlmind.org/app/latest.json?target={{target}}&arch={{arch}}&current={{current_version}}'],'Expected HODLmind update feed')
require(config['plugins']['deep-link']['desktop']['schemes']==['hodlmind'],'Unexpected URL handler')
require(config['identifier']=='org.hodlmind.notes','Unexpected identity')
require('<title>HODLmind</title>' in (dist/'index.html').read_text(),'Wrong page title')
require(b'HODLmind / Orbit V.01' in (dist/'dashboard-templates/orbit-agentic-os.html').read_bytes(),'Unexpected Orbit template')
bad=re.compile(rb'(?i)(?:\bba+lda\.com\b|claude\.ai/directory/ba+lda|github\.com/naveedharri/ba+lda|ba+lda original|optional ba+lda api|(?:https?|wss?)://[^\s/"<>]*ba+lda\.)')
scripts=[]
count=0
for f in dist.rglob('*'):
    if not f.is_file() or f.suffix not in ('.html','.js','.mjs','.css','.json'):continue
    data=f.read_bytes()
    count+=1
    require(not bad.search(data),f.relative_to(dist))
    if f.suffix=='.js':scripts.append(data)
js=b'\n'.join(scripts)
require(b'hodlmind-localtest' not in js, 'local identity in release')
for needle in (b'https://notes.hodlmind.org',b'https://door.hodlmind.org',b'hodlmind',b'baalda.dashboard.v1',b'x-baalda-origin',b'My Vault', b'Getting Started'):
    require(needle in js,needle)
assets=source.parents[3]/'ours/app/assets'
for file,orig in [('src/assets/baalda-wordmark-ink.png','wordmark-ink.png'),('src/assets/baalda-wordmark-silver.png','wordmark-silver.png'),('dist/baalda-icon.png','favicon-128.png')]:
    require((source/file).read_bytes()==(assets/orig).read_bytes(),file)
print('Checked', count, 'compiled files. HODLmind service, branding, sign-in and local dashboard interface verified.')
