#!/usr/bin/env python3
"""Turn a clean copy of the notes app's source (Baalda, Apache-2.0) into the HODLmind-named app.

Usage: brand.py <folder holding the unchanged Baalda source> <this folder>

Nothing in the original project is edited by hand. Every difference between their app and ours
is made by this one file, so moving to a newer version of their app means running it again.
It changes: the name people see, the pictures, the place the app keeps its sign-in on the
computer, and where it looks for updates. The licence files of the original stay in place.
It stops with an error if something it expects to change is no longer there.
"""
import base64, pathlib, re, shutil, sys

src = pathlib.Path(sys.argv[1]).resolve()
ours = pathlib.Path(sys.argv[2]).resolve()
desk = src / "app" / "apps" / "desktop"
tauri = desk / "src-tauri"
OLD, NEW = "Baalda", "HODLmind"
OLD_ID, NEW_ID = "com.baalda.context", "org.hodlmind.notes"
DOWNLOAD_PAGE = "https://door.hodlmind.org/app"
changed = {}


def must(cond, what):
    if not cond:
        sys.exit(f"brand.py: STOPPED. {what}")


def edit(path, fn, need=True):
    text = path.read_text(encoding="utf-8")
    new = fn(text)
    if new != text:
        path.write_text(new, encoding="utf-8", newline="\n")
        changed[str(path.relative_to(src))] = True
    else:
        must(not need, f"nothing to change in {path.relative_to(src)}; the original has moved on, so this file needs a look")


# 1. The name people see. Whole word only, capital B: the lower-case word is used for things the
#    app stores and must stay as it is.
word = re.compile(r"(?:(?<=\\n)|(?<=\\t)|(?<![A-Za-z0-9_]))Baalda(?![A-Za-z0-9_])")
TEXT = {".ts", ".tsx", ".js", ".css", ".html", ".md", ".rs", ".plist", ".json", ".txt"}
count = 0
for base in (desk / "src", tauri / "src", desk / "public"):
    for p in sorted(base.rglob("*")):
        if p.is_file() and p.suffix in TEXT:
            try:
                t = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            n = len(word.findall(t))
            if n:
                p.write_text(word.sub(NEW, t), encoding="utf-8", newline="\n")
                count += n
for p in (desk / "index.html", tauri / "Info.plist"):
    edit(p, lambda t: word.sub(NEW, t))
edit(tauri / "Cargo.toml", lambda t: t.replace('description = "Baalda', 'description = "HODLmind').replace('authors = ["Baalda"]', 'authors = ["HODLmind"]'))
edit(desk / "src" / "lib" / "brand.ts", lambda t: t.replace('BRAND_DOMAIN = "baalda.com"', 'BRAND_DOMAIN = "hodlmind.org"'))
must(count > 50, f"only {count} places said {OLD}; expected many more")

# 2. Where the app keeps the sign-in on the computer. Ours gets its own drawer, so the two apps
#    can sit on one computer without touching each other's sign-in.
edit(tauri / "src" / "keychain.rs", lambda t: t.replace(f'SERVICE: &str = "{OLD_ID}"', f'SERVICE: &str = "{NEW_ID}"'))

# 3. The "get the newest version" link points at our own page, not at their downloads.
edit(desk / "src" / "lib" / "updater.ts", lambda t: re.sub(r"https://github\.com/naveedharri/baalda/releases/(tag/staging|latest)", DOWNLOAD_PAGE, t))

# 4. Our name, our own identifier, our update address: one settings file laid over theirs.
shutil.copy(ours / "tauri.hodlmind.conf.json", tauri / "tauri.hodlmind.conf.json")
# The licence of the original, its notice, and our own note saying this is a changed version go inside the app.
shutil.copy(ours / "NOTICE-HODLmind.txt", tauri / "NOTICE-HODLmind.txt")
must((src / "LICENSE").exists() and (src / "NOTICE").exists(), "the original's LICENSE or NOTICE file is gone")

# 5. Pictures: the name on the opening screen (light and dark), the small tab picture, and the
#    name shown on the sign-in return page.
pics = {
    "wordmark-ink.png": desk / "src" / "assets" / "baalda-wordmark-ink.png",
    "wordmark-silver.png": desk / "src" / "assets" / "baalda-wordmark-silver.png",
    "favicon-128.png": desk / "public" / "baalda-icon.png",
}
for name, dest in pics.items():
    must(dest.exists(), f"{dest.relative_to(src)} is gone; the original has moved its pictures")
    shutil.copy(ours / "assets" / name, dest)
datauri = tauri / "src" / "assets" / "wordmark-ink.datauri"
must(datauri.exists(), "the sign-in page picture is gone")
datauri.write_text("data:image/png;base64," + base64.b64encode((ours / "assets" / "wordmark-ink.png").read_bytes()).decode(), encoding="utf-8", newline="\n")

# 6. Small fixes to how the app behaves. Each one replaces an exact piece of the original, and the
#    script stops if that piece is no longer there, so a newer original cannot slip past unnoticed.
#    Found by the owner on Nov 30, 2026 while using the first build.
def swap(path, pairs):
    text = path.read_text(encoding="utf-8")
    for old_piece, new_piece in pairs:
        must(text.count(old_piece) == 1, f"a fix no longer fits {path.relative_to(src)}: expected exactly one of {old_piece[:60]!r}")
        text = text.replace(old_piece, new_piece)
    path.write_text(text, encoding="utf-8", newline="\n")
    changed[str(path.relative_to(src))] = True

swap(desk / "src" / "components" / "AccountVaultsTab.tsx", [
    # a) The tab called "Local" lists folders that are NOT synced. Say so.
    ("        Local <b>{localsOrdered.length}</b>", "        Not synced <b>{localsOrdered.length}</b>"),
    ("<b>No local folders yet</b>", "<b>No unsynced folders</b>"),
    ("<span>Folders you open on this computer without syncing show up here.</span>",
     "<span>Folders that are only on this computer and not synced show up here. Synced vaults are on the Synced tab.</span>"),
    # b) "Open existing" said nothing when it worked, and left a folder that already belongs to a
    #    synced vault with syncing off until the next launch. Now it starts syncing and says so.
    ("""      if (path) await useStore.getState().openLocalVault(path);
""", r"""      if (path) {
        await useStore.getState().openLocalVault(path);
        const name = path.split(/[\\/]/).filter(Boolean).pop() ?? "The folder";
        let message = `${name} is open. It is on this computer only and not synced.`;
        try {
          const owner = (await ipc.peekVaultStamp(path))?.organizationId ?? null;
          const now = useStore.getState();
          if (owner && now.session && now.organizations.some((o) => o.id === owner)) {
            await now.setActiveOrganization(owner);
            if (useStore.getState().vault?.path === path) {
              message = `${name} is open and syncing.`;
              setScope("synced");
            } else {
              message = `${name} belongs to a vault that is kept in another folder on this computer, so that folder was opened.`;
            }
          }
        } catch (e) {
          console.warn("[vault] could not start syncing the opened folder", e);
        }
        toast(message);
      }
"""),
])

# 6b. Clicking Home in the sidebar opened Home at full width and hid the sidebar every time. The
#     app already has a button to hide the sidebar, so Home now just opens and leaves the sidebar
#     alone. Asked for on Dec 3, 2026.
swap(desk / "src" / "components" / "HomeNavigation.tsx", [
    ("void st.openHome(true, true).catch(onError)", "void st.openHome(true, false).catch(onError)"),
])

# 7. Check nothing people can read still says the old name.
left = []
for base in (desk / "src", tauri / "src"):
    for p in sorted(base.rglob("*")):
        if p.is_file() and p.suffix in TEXT and OLD in p.read_text(encoding="utf-8", errors="ignore"):
            left.append(str(p.relative_to(src)))
must(not left, f"the old name is still in: {left[:5]}")
print(f"brand.py: done. {count} mentions of the name changed, {len(changed)} other files edited, pictures replaced.")
