"""HODLmind: no "Self-hosted" wording for people who use HODLmind (agreed with the owner on Dec 6, 2026).

The original app speaks to people who run their own server. On HODLmind, people do not, so:
the "Plan & Billing" tab is called "Usage", its heading says HODLmind with "No limits while HODLmind is
invite-only", and the notice shown when the app is newer than the server says the server is being
updated instead of asking the person to update a server of their own.
Usage: python plan_words.py <source folder>   Run after brand.py. Stops if the original has moved on.
"""
import sys
from pathlib import Path

root = Path(sys.argv[1]) / "app" / "apps" / "desktop" / "src"
MARK = "HODLmind plan words"


def stop(what):
    sys.exit(f"plan_words.py: STOPPED. {what} The original app has moved on; this needs a look.")


def edit(rel, pairs):
    p = root / rel
    t = p.read_text(encoding="utf-8")
    if MARK in t:
        return False
    for old, new in pairs:
        if t.count(old) != 1:
            stop(f"In {rel}, expected one place for {old.strip()[:70]!r}, found {t.count(old)}.")
        t = t.replace(old, new)
    p.write_text(t, encoding="utf-8", newline="\n")
    return True


done = []
if edit("components/AccountSettings.tsx", [
    ('''    id: "plan",
    label: "Plan & Billing",''', '''    id: "plan",
    label: "Usage", // HODLmind plan words'''),
]):
    done.append("tab name")
if edit("components/AccountPlanTab.tsx", [
    ('''<span className="billing-plan-name">Self-hosted</span>''',
     '''<span className="billing-plan-name">HODLmind</span>{/* HODLmind plan words */}'''),
]):
    done.append("plan heading")
if edit("lib/billing.ts", [
    ('''export const SELF_HOSTED_PLAN_COPY = "Everything is included on this server. There are no plan limits.";''',
     '''// HODLmind plan words
export const SELF_HOSTED_PLAN_COPY = "No limits while HODLmind is invite-only.";'''),
]):
    done.append("plan line")
# brand.py has already turned "Baalda" into "HODLmind" in this file
p = root / "components" / "BackendBehindNotice.tsx"
t = p.read_text(encoding="utf-8")
if MARK not in t:
    import re
    new, n = re.subn(r'export const BACKEND_BEHIND_SELF_HOSTED =\n  "[^"\n]*";',
                     'export const BACKEND_BEHIND_SELF_HOSTED = // HODLmind plan words\n  "The HODLmind server is being updated. Some sync features are paused until it finishes; nothing is lost.";', t)
    if n != 1:
        stop("Could not find the app-newer-than-server notice.")
    p.write_text(new, encoding="utf-8", newline="\n")
    done.append("server-update notice")
print("plan_words.py: " + (", ".join(done) + " changed" if done else "already done"))
