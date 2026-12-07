"""HODLmind: one story for signing in to the app (agreed with the owner on Dec 6, 2026).

Everyone signs up on the website (door.hodlmind.org) with an invite code, with a wallet or later an email,
and signs in to the app with the sign-in name and password shown on their Setup page. So the app's
sign-in box asks for "Email or sign-in name", has no "Sign up" tab (sign-up is on the website) and no
"Use a self-hosted server" link; a wrong password points to the Setup page. In the profile, a sign-in
name the server made (…@hodlmind.org, not a mailbox) is called "Sign-in name", and the "Not confirmed /
Resend it" lines stay hidden until the notes server can send email (set EMAIL_CONFIRM to true then).
Usage: python signin_words.py <source folder>   Run after brand.py. Stops if the original has moved on.
"""
import sys
from pathlib import Path

root = Path(sys.argv[1]) / "app" / "apps" / "desktop" / "src"
MARK = "HODLmind sign-in story"


def stop(what):
    sys.exit(f"signin_words.py: STOPPED. {what} The original app has moved on; this needs a look.")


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
# 1. the sign-in box
if edit("components/AuthDialog.tsx", [
    ('''    // An invitee usually has no account yet, so the invite card opens on
    // sign-up whatever the caller asked for.
    invitePrompt ? "sign-up" : initialMode,''',
     '''    // HODLmind sign-in story: people sign up on the website, so the box always opens on sign-in.
    invitePrompt || initialMode === "sign-up" ? "sign-in" : initialMode,'''),
    ('''    if (!invitePrompt) return;
    setMode("sign-up");''',
     '''    if (!invitePrompt) return;
    setMode("sign-in");'''),
    ('''            {mode !== "reset" && (
              <div className="segmented">
                <button
                  className={mode === "sign-in" ? "active" : ""}
                  onClick={() => setMode("sign-in")}
                  type="button"
                >
                  Sign in
                </button>
                <button
                  className={mode === "sign-up" ? "active" : ""}
                  onClick={() => setMode("sign-up")}
                  type="button"
                >
                  Sign up
                </button>
              </div>
            )}''',
     '''            {mode !== "reset" && (
              <p className="auth-invite-lede">
                Use the sign-in name and password on your Setup page at door.hodlmind.org. New here?
                Sign up there with your invite code.
              </p>
            )}'''),
    ('''                <input
                  type="email"
                  placeholder="Email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  autoComplete="email"
                  autoFocus''',
     '''                <input
                  type="email"
                  placeholder="Email or sign-in name"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  autoComplete="email"
                  autoFocus'''),
    ('''              <button
                type="button"
                className="linkish"
                onClick={() => {
                  setUrlDraft("");
                  setOwnOpen(false);
                  setServerError(null);
                  setStep("choose-server");
                }}
              >''',
     '''              <button
                type="button"
                className="linkish"
                hidden
                onClick={() => {
                  setUrlDraft("");
                  setOwnOpen(false);
                  setServerError(null);
                  setStep("choose-server");
                }}
              >'''),
]):
    done.append("sign-in box")

# 2. a wrong password points to the Setup page
if edit("lib/auth/signInErrorCopy.ts", [
    ('''    message: "Invalid email or password.",''',
     '''    // HODLmind sign-in story
    message: "Wrong sign-in name or password. Both are on your Setup page at door.hodlmind.org.",'''),
]):
    done.append("wrong-password message")

# 3. the profile
if edit("components/AccountSettings.tsx", [
    ('''            <span className="profile-row-title">Email</span>
            <span className="profile-row-hint">Used to sign in and for invitations.</span>''',
     '''            {/* HODLmind sign-in story: a name the server made is not a mailbox */}
            <span className="profile-row-title">{/@hodlmind\\.org$/i.test(session.user.email) ? "Sign-in name" : "Email"}</span>
            <span className="profile-row-hint">{/@hodlmind\\.org$/i.test(session.user.email)
              ? "Use it with your password to sign in. Both are on your Setup page at door.hodlmind.org."
              : "Used to sign in."}</span>'''),
    ('''              {session.user.emailVerified === true && (
                <span className="profile-pill ok">Confirmed</span>
              )}
              {session.user.emailVerified === false && (
                <span className="profile-pill warn">Not confirmed</span>
              )}''',
     '''              {EMAIL_CONFIRM && session.user.emailVerified === true && (
                <span className="profile-pill ok">Confirmed</span>
              )}
              {EMAIL_CONFIRM && session.user.emailVerified === false && (
                <span className="profile-pill warn">Not confirmed</span>
              )}'''),
    ('''            {session.user.emailVerified === false && (
              <span className="profile-row-hint profile-email-hint">
                Check your inbox for the confirmation email.{" "}''',
     '''            {EMAIL_CONFIRM && session.user.emailVerified === false && (
              <span className="profile-row-hint profile-email-hint">
                Check your inbox for the confirmation email.{" "}'''),
]):
    p = root / "components" / "AccountSettings.tsx"
    t = p.read_text(encoding="utf-8")
    first_import_end = t.find("\n", t.rfind("\nimport ", 0, t.find("export ")) + 1)
    # after the last import line block: find the end of the import section
    lines = t.split("\n")
    last = max(i for i, l in enumerate(lines[:400]) if l.startswith("import ") or l.startswith("} from "))
    lines.insert(last + 1, "\n// HODLmind: confirmation of a real email shows only once the notes server can send email.\nconst EMAIL_CONFIRM = false;")
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    done.append("profile")
print("signin_words.py: " + (", ".join(done) + " changed" if done else "already done"))
