"""HODLmind: a simpler first screen for the notes app (chosen by the owner on Dec 5, 2026).

People who use the HODLmind app already have their Living Notes: the server makes them at sign-up.
So the first button is "Get started", which opens the sign-in; after signing in the app opens their
Living Notes by itself (the original app's own landing rule). "Open existing" and "Join a team" stay
as they are. The word "vault" and the two small lines under the buttons are gone from this screen.
Someone already signed in with no notebook yet gets a new one from the same button.
Usage: python first_screen.py <source folder>   Run after brand.py. Stops if the original has moved on.
"""
import sys
from pathlib import Path

p = Path(sys.argv[1]) / "app" / "apps" / "desktop" / "src" / "components" / "VaultPicker.tsx"
t = p.read_text(encoding="utf-8")
if "HODLmind first screen" in t:
    print("first_screen.py: already done"); sys.exit(0)


def stop(what):
    sys.exit(f"first_screen.py: STOPPED. {what} The original app has moved on; this needs a look.")


def once(old, new):
    global t
    if t.count(old) != 1:
        stop(f"Expected one place for: {old.strip().splitlines()[0][:70]!r}, found {t.count(old)}.")
    t = t.replace(old, new)


# 1. "New vault" becomes "Get started", which signs in (or, already signed in, makes a notebook)
once('''                <motion.button
                  className="primary hero"
                  disabled={busy}
                  onClick={() => void startNewVault()}
                  whileHover={reduceMotion ? undefined : { scale: 1.04, y: -1 }}
                  whileTap={reduceMotion ? undefined : { scale: 0.96 }}
                  transition={SPRING}
                >
                  New vault
                </motion.button>
''', '''                {/* HODLmind first screen: their notes already exist, so getting started means signing in */}
                <motion.button
                  className="primary hero"
                  disabled={busy || authStatus === "unknown"}
                  onClick={() => {
                    if (authStatus === "signed-in") {
                      void startNewVault();
                      return;
                    }
                    setSignInFor("open");
                    setSignInOpen(true);
                  }}
                  whileHover={reduceMotion ? undefined : { scale: 1.04, y: -1 }}
                  whileTap={reduceMotion ? undefined : { scale: 0.96 }}
                  transition={SPRING}
                >
                  Get started
                </motion.button>
''')

# 2. no "A vault is any folder of .md files. Open by path" line
once('''        {!inFlow && (
          <motion.p
            className="hint"
''', '''        {!inFlow && pathOpen && (
          <motion.p
            className="hint"
''')

# 3. no "Have an account? Sign in to sync and collaborate." line: Get started does that now
s = t.find('        {!inFlow && authStatus !== "signed-in" && (\n          <motion.p\n            className="hint picker-signin"')
e = t.find("            to sync and collaborate.\n          </motion.p>\n        )}\n", s)
if s < 0 or e < 0 or t.count('className="hint picker-signin"') != 1:
    stop("Could not find the small sign-in line.")
t = t[:s] + t[e + len("            to sync and collaborate.\n          </motion.p>\n        )}\n"):]
p.write_text(t, encoding="utf-8", newline="\n")
print("first_screen.py: the first screen reads Get started, Open existing, Join a team")
