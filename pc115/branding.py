"""Apply after HODLmind 201c and before any local test-only changes."""
import json
import sys
from pathlib import Path
root=Path(sys.argv[1])/'app/apps/desktop'
pending={}
def change(path,old,new,count=1):
    path=root/path
    contents=pending.get(path,path.read_text())
    if contents.count(old)!=count:
        raise SystemExit('Branding input changed. Check '+str(path.relative_to(root))+' for '+repr(old))
    pending[path]=contents.replace(old,new)
def drop(path,start,end):
    p=root/path
    s=pending.get(p,p.read_text())
    assert s.count(start)==1, start
    offset=s.index(start)
    change(path,s[offset:s.index(end,offset+len(start))],'')
# The official Claude listing was upstream's listing, never HODLmind's.
mcp='src/components/McpTab.tsx'
for line in ['import * as ipc from "../lib/ipc";','import { isManagedServer } from "../lib/serverFeatures";','import { ToolLogo } from "./skills/ToolLogos";']:
    change(mcp,line+'\n','')
drop(mcp,'        {isManagedServer(serverUrl) && (','        <div className="profile-row">\n          <div className="profile-row-label">\n            <span className="profile-row-title">Server address')
drop(mcp,'/** The directory listing points at the managed server','type Client = "claude"')
# Keep local development local. Do not change user-configured stores or tokens.
change('src/lib/api.ts','api.baalda.com','notes.hodlmind.org',2)
change('src/lib/serverFeatures.ts','api.baalda.com','notes.hodlmind.org',2)
test='src/lib/__tests__/serverFeatures.test.ts'
change(test,'api.baalda.com','notes.hodlmind.org',5)
change(test,'API.HODLmind.com','NOTES.HODLMIND.ORG')
change(test,'staging.baalda.com','staging.hodlmind.org')
change(test,'    expect(isManagedServer(null)).toBe(false);','    expect(isManagedServer("https://api.baalda.com")).toBe(false);\n    expect(isManagedServer(null)).toBe(false);')
change('src/lib/__tests__/serverUrl.test.ts','api.baalda.com','notes.hodlmind.org',2)
# Keep the data interface in each HTML file intact. Avoid old names in copied instructions.
templates='src/lib/dashboard/templates.ts'
change(templates,'optional baalda API','optional HODLmind dashboard API')
change(templates,'Use /__baalda/sdk.js only when live data is useful','Use the dashboard script named in the file header only when live data is useful')
change(templates,'source: "HODLmind original · Apache-2.0"','source: "Adapted for HODLmind · Apache-2.0"',3)
change(templates,'author: "HODLmind"','author: "HODLmind adaptation"',3)
change('public/dashboard-templates/orbit-agentic-os.html','BAALDA ORIGINAL / ORBIT V.01','HODLmind / Orbit V.01')
for name in ['orbit','meridian','waystation']:
    template='public/dashboard-templates/'+name+'-agentic-os.html'
    change(template,'an original HODLmind Agentic OS template','an Agentic OS template adapted for HODLmind')
    if name!='orbit':
        change(template,'an original HODLmind template','adapted for HODLmind')
# Preserve the licence, sync headers, dashboard API, storage names and old link readers.
for path,contents in pending.items():
    path.write_text(contents)
print('Updated HODLmind desktop branding and service defaults in',len(pending),'files.')

