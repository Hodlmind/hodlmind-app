"""HODLmind: the app signs in through the website (decided Dec 7, 2026).

One account, one way in: the app's "Sign in with your browser" opens door.hodlmind.org/app/signin, the person
signs in there with Google or their wallet (as everywhere on the website) and says yes, and the website hands
the app the notes server's own one-time code (its unchanged desktop sign-in handoff). No second password to
find. The sign-in name and password stay as a second way, behind "Use a sign-in name and password instead".
The app's existing Google loopback flow is reused; only where it sends the browser changes.
Usage: python app_signin.py <source folder>   Run after signin_words.py. Stops if the original has moved on.
"""
import sys
from pathlib import Path

root = Path(sys.argv[1]) / "app" / "apps" / "desktop"
MARK = "HODLmind app sign-in"
DOOR = "https://door.hodlmind.org/app/signin"


def stop(what):
    sys.exit(f"app_signin.py: STOPPED. {what} The original app has moved on; this needs a look.")


def edit(rel, pairs):
    p = root / rel
    t = p.read_text(encoding="utf-8")
    if MARK in t:
        return False
    for old, new in pairs:
        if t.count(old) != 1:
            stop(f"In {rel}, expected one place for {old.strip().splitlines()[0][:70]!r}, found {t.count(old)}.")
        t = t.replace(old, new)
    p.write_text(t, encoding="utf-8", newline="\n")
    return True


done = []
# 1. the browser goes to the HODLmind website instead of Google directly
if edit("src/lib/auth/authManager.ts", [(
    """    const callbackURL = `${this.serverUrl}/api/desktop-auth/finish?redirect=${encodeURIComponent(
      redirect,
    )}`;
    const authorizeUrl = await this.api.socialSignInUrl("google", callbackURL);""",
    """    // HODLmind app sign-in: the website signs the person in (Google or wallet), then hands this
    // listener the notes server's one-time code, which is redeemed below exactly as before.
    const authorizeUrl = `""" + DOOR + """?redirect=${encodeURIComponent(redirect)}`;""")]):
    done.append("sign-in goes through the website")
# 2. the sign-in box: one big browser button first, the password form as the second way
if edit("src/components/AuthDialog.tsx", [
    ("  const [googleAvailable, setGoogleAvailable] = useState(false);\n",
     "  const [googleAvailable, setGoogleAvailable] = useState(false);\n"
     "  // HODLmind app sign-in: the sign-in name and password are the second way, opened on request.\n"
     "  const [pwOpen, setPwOpen] = useState(false);\n"),
    ("""                Use the sign-in name and password on your Setup page at door.hodlmind.org. New here?
                Sign up there with your invite code.""",
     """                Sign in with Google or your wallet, in your browser, the same way as on
                door.hodlmind.org. New here? Sign up there with your invite code."""),
    ('            {mode !== "reset" && googleAvailable && (\n', '            {mode !== "reset" && (\n'),
    ("""                  <GoogleGlyph />
                  <span>
                    {googleBusy ? "Waiting for your browser…" : "Continue with Google"}
                  </span>""",
     """                  <span>
                    {googleBusy ? "Waiting for your browser…" : "Sign in with your browser"}
                  </span>"""),
    ("""            ) : (
              <form onSubmit={submit} className="auth-form">""",
     """            ) : !pwOpen && !invitePrompt ? (
              <p className="auth-hint">
                <button type="button" className="link-btn" onClick={() => setPwOpen(true)}>
                  Use a sign-in name and password instead
                </button>
              </p>
            ) : (
              <form onSubmit={submit} className="auth-form">"""),
    ("function GoogleGlyph() {", "// eslint-disable-next-line @typescript-eslint/no-unused-vars\nexport function GoogleGlyph() {"),
]):
    done.append("sign-in box")
# 3. the waiting messages no longer say Google
if edit("src-tauri/src/oauth.rs", [
    ('format!("Google sign-in failed: {msg}")', 'format!("Sign-in failed: {msg}") /* HODLmind app sign-in */'),
    ('"Google sign-in timed out"', '"Sign-in timed out. Press Sign in to try again."'),
    ('"Google sign-in was interrupted"', '"Sign-in was interrupted"'),
]):
    done.append("sign-in messages")
print("app_signin.py: " + (", ".join(done) + " changed" if done else "already done"))
