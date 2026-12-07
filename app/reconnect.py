"""HODLmind: the app reconnects by itself when the internet comes back (decided Dec 7, 2026).

The app works offline: it reopens the last vault from the computer and keeps the sign-in. But when it was
opened without internet, it only checked the sign-in once, so sync stayed off until the app was quit and
opened again. Now, when the computer says it is back online and the app is not signed in, the app checks
the kept sign-in again; if it is good, sync starts and the offline changes go up. Someone who signed out
has no kept sign-in, so nothing happens for them.
Usage: python reconnect.py <source folder>   Stops if the original has moved on.
"""
import sys
from pathlib import Path

p = Path(sys.argv[1]) / "app" / "apps" / "desktop" / "src" / "store.ts"
MARK = "HODLmind reconnect"
t = p.read_text(encoding="utf-8")
if MARK in t:
    print("reconnect.py: already done"); sys.exit(0)


def stop(what):
    sys.exit(f"reconnect.py: STOPPED. {what} The original app has moved on; this needs a look.")


pairs = [
    ("async function landInLastVault(get: () => AppStore): Promise<void> {\n",
     "// HODLmind reconnect: hooked once, the first time the sign-in is restored.\n"
     "let hodlmindOnlineHooked = false;\n\n"
     "async function landInLastVault(get: () => AppStore): Promise<void> {\n"),
    ("  initAuth: async (opts) => {\n",
     """  initAuth: async (opts) => {
    if (!hodlmindOnlineHooked && typeof window !== "undefined") {
      // HODLmind reconnect: opened without internet, the sign-in check failed and the app stayed
      // signed out for the session. When the computer is back online, check the kept sign-in again.
      hodlmindOnlineHooked = true;
      window.addEventListener("online", () => {
        const s = get();
        if (s.authStatus === "signed-out" && !peekPendingInvite() && !hasPendingNoteLink()) void s.initAuth();
      });
    }
"""),
]
for old, new in pairs:
    if t.count(old) != 1:
        stop(f"In store.ts, expected one place for {old.strip().splitlines()[0][:70]!r}, found {t.count(old)}.")
    t = t.replace(old, new)
p.write_text(t, encoding="utf-8", newline="\n")
print("reconnect.py: the app reconnects when the internet comes back")
