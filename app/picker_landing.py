"""HODLmind: no flash of the old choices right after signing in (Dec 8, 2026).

Right after a sign-in (and when the app starts with a saved sign-in), the first screen briefly showed
the signed-in choices (New vault, Open existing, Join a team) before the app opened the person's notes
by itself. Now it shows "Opening your vault…" from the moment the sign-in lands until the notes open.
If nothing opens within 8 seconds (an account with no vault yet), the choices appear as before.
Usage: python picker_landing.py <source folder>   Run after welcome_signin.py.
"""
import sys
from pathlib import Path

root = Path(sys.argv[1]) / "app" / "apps" / "desktop" / "src"
MARK = "HODLmind no flash after sign-in"


def stop(what):
    sys.exit(f"picker_landing.py: STOPPED. {what} The original app has moved on; this needs a look.")


p = root / "components" / "VaultPicker.tsx"
t = p.read_text(encoding="utf-8")
if MARK in t:
    print("picker_landing.py: already done"); sys.exit(0)
if "HODLmind one-button sign-in" not in t:
    stop("welcome_signin.py has not run first.")
pairs = [
    ("  const landingVault = useStore((s) => s.landingVault);\n",
     """  const storeLanding = useStore((s) => s.landingVault);
  // HODLmind no flash after sign-in: from the moment a sign-in lands until the app has opened the
  // notes by itself, say "Opening your vault…" instead of flashing the signed-in choices.
  const [settling, setSettling] = useState(false);
  const wasSignedIn = useRef<boolean | null>(null);
  const sawLanding = useRef(false);
  useEffect(() => {
    if (authStatus === "unknown") return;
    const now = authStatus === "signed-in";
    const was = wasSignedIn.current;
    wasSignedIn.current = now;
    if (now && was !== true) {
      sawLanding.current = false;
      setSettling(true);
      const timer = setTimeout(() => setSettling(false), 8000);
      return () => clearTimeout(timer);
    }
    if (!now) setSettling(false);
  }, [authStatus]);
  useEffect(() => {
    if (storeLanding) sawLanding.current = true;
    else if (sawLanding.current) setSettling(false);
  }, [storeLanding]);
  const landingVault = storeLanding || (settling && authStatus === "signed-in");
"""),
]
for old, new in pairs:
    if t.count(old) != 1:
        stop(f"In VaultPicker.tsx, expected one place for {old.strip().splitlines()[0][:70]!r}, found {t.count(old)}.")
    t = t.replace(old, new)
p.write_text(t, encoding="utf-8", newline="\n")
print("picker_landing.py: no flash of the old choices after signing in")
