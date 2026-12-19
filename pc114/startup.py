"""Record only fixed names and elapsed times through the existing local boot logger."""
from pathlib import Path
import sys
from hashlib import sha256
p=Path(sys.argv[1])/'app/apps/desktop/src/App.tsx'
src=p.read_bytes()
if sha256(src).hexdigest()!='ab878199151d170b7a225b9cee8793fc7284f2daa3a7d33f99acb3eb5300c450':
    raise SystemExit("App.tsx changed. Check the startup path before continuing.")
s=src.decode()
def add_once(near, change):
    global s
    if s.count(near)!=1: raise SystemExit("Startup anchor changed")
    s=s.replace(near,change)
add_once('      const sessionRead = authManager.init();','''      perf.markOnce("session-read-start");
      const sessionRead = authManager.init();''')
add_once('        await launchUpdateGate({ onUpdating: (v) => setLaunchUpdating(v) });','''        perf.markOnce("update-check-start");
        await launchUpdateGate({ onUpdating: (v) => setLaunchUpdating(v) });
        perf.markOnce("update-gate-open");''')
add_once('      void useStore\n        .getState()\n        .initAuth({ session: sessionRead })','''      perf.markOnce("session-restore-start");
      void useStore
        .getState()
        .initAuth({ session: sessionRead })''')
p.write_text(s)
