"""HODLmind: the first screen has one button, Sign in (decided Dec 7, 2026).

Everyone makes their account on the website first, so the app's first screen (also what you see after
signing out) shows one thing to do: "Sign in". It starts the browser sign-in straight away (Google or
wallet on door.hodlmind.org, then Yes). Under it: "New here? Sign up at door.hodlmind.org with your invite
code." and a small "Use a password instead". "Open existing" and "Join a team" show only once signed in;
they also live in the vault menu ("Join with code") and Account, Vaults ("Open existing").
Usage: python welcome_signin.py <source folder>   Run after first_screen.py and welcome_signin.py.
"""
import sys
from pathlib import Path

root = Path(sys.argv[1]) / "app" / "apps" / "desktop" / "src"
MARK = "HODLmind one-button sign-in"


def stop(what):
    sys.exit(f"welcome_signin.py: STOPPED. {what} The original app has moved on; this needs a look.")


p = root / "components" / "VaultPicker.tsx"
t = p.read_text(encoding="utf-8")
if MARK in t:
    print("welcome_signin.py: already done"); sys.exit(0)
pairs = [
    ("  const [error, setError] = useState<string | null>(null);\n",
     """  const [error, setError] = useState<string | null>(null);
  // HODLmind one-button sign-in: the browser sign-in starts straight from the first screen.
  const [browserWait, setBrowserWait] = useState(false);
  const browserFlow = useRef(0);
  const browserSignIn = async () => {
    const flow = ++browserFlow.current;
    setError(null);
    setBrowserWait(true);
    try {
      await useStore.getState().signInWithGoogle();
    } catch (e) {
      if (flow === browserFlow.current) setError(e instanceof Error ? e.message : String(e));
    } finally {
      if (flow === browserFlow.current) setBrowserWait(false);
    }
  };
"""),
    ('                  disabled={busy || authStatus === "unknown"}\n',
     '                  disabled={busy || browserWait || authStatus === "unknown"}\n'),
    ("""                    setSignInFor("open");
                    setSignInOpen(true);
                  }}""",
     """                    void browserSignIn();
                  }}"""),
    ("                  Get started\n",
     '                  {authStatus === "signed-in" ? "New vault" : browserWait ? "Waiting for your browser…" : "Sign in"}\n'),
    ("""                <motion.button
                  className={`ghost-pill lg${busy && !opening ? " is-busy" : ""}`}""",
     """                {authStatus === "signed-in" && (<>
                <motion.button
                  className={`ghost-pill lg${busy && !opening ? " is-busy" : ""}`}"""),
    ("""                  Join a team
                </motion.button>
""",
     """                  Join a team
                </motion.button>
                </>)}
"""),
    ('        {error && <p className="error">{error}</p>}\n',
     """        {error && <p className="error">{error}</p>}
        {authStatus !== "signed-in" && authStatus !== "unknown" && !inFlow && (
          <p className="hint">
            {browserWait ? (
              <>
                Finish in your browser: Google or your wallet, then Yes.{" "}
                <button type="button" className="linkish" onClick={() => { browserFlow.current++; setBrowserWait(false); }}>
                  Cancel
                </button>
              </>
            ) : (
              <>
                New here? Sign up at door.hodlmind.org with your invite code.{" "}
                <button type="button" className="linkish" onClick={() => { setSignInFor("open"); setSignInOpen(true); }}>
                  Use a password instead
                </button>
              </>
            )}
          </p>
        )}
"""),
]
for old, new in pairs:
    if t.count(old) != 1:
        stop(f"In VaultPicker.tsx, expected one place for {old.strip().splitlines()[0][:70]!r}, found {t.count(old)}.")
    t = t.replace(old, new)
p.write_text(t, encoding="utf-8", newline="\n")
print("welcome_signin.py: first screen has one Sign in button")
