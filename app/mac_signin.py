"""HODLmind: on Macs, keep the sign-in in the app's own folder instead of the Mac keychain (the owner, Dec 6, 2026).

Why: the Mac keychain ties a saved item to an app identity that only Apple's paid developer program gives.
Without it, every update looks like a different app to the keychain, so the Mac asks for the password and the
app starts signed out. Here, on Macs only, the app's secrets (sign-in, remembered password, vault keys) are kept
in files in ~/Library/Application Support/org.hodlmind.notes/secrets (folder only you can open, files only you
can read). The first time a secret is asked for, it is moved over from the keychain once (that last time the
Mac may ask). Windows and Linux are unchanged. Switch back by removing this step once HODLmind has an Apple
developer account.
Usage: python mac_signin.py <source folder>   Stops if the original has moved on.
"""
import sys
from pathlib import Path

p = Path(sys.argv[1]) / "app" / "apps" / "desktop" / "src-tauri" / "src" / "keychain.rs"
MARK = "HODLmind mac sign-in file"
t = p.read_text(encoding="utf-8")
if MARK in t:
    print("mac_signin.py: already done"); sys.exit(0)


def stop(what):
    sys.exit(f"mac_signin.py: STOPPED. {what} The original app has moved on; this needs a look.")


pairs = [
    ("impl SecretStore for OsKeychain {\n    fn set(&self, key: &str, value: &str) -> AppResult<()> {\n        Self::entry(key)?\n            .set_password(value)",
     "impl OsKeychain {\n    #[allow(dead_code)]\n    fn kc_set(&self, key: &str, value: &str) -> AppResult<()> {\n        Self::entry(key)?\n            .set_password(value)"),
    ("    fn get(&self, key: &str) -> AppResult<Option<String>> {\n        match Self::entry(key)?.get_password() {",
     "    fn kc_get(&self, key: &str) -> AppResult<Option<String>> {\n        match Self::entry(key)?.get_password() {"),
    ("    fn delete(&self, key: &str) -> AppResult<()> {\n        match Self::entry(key)?.delete_credential() {",
     "    #[allow(dead_code)]\n    fn kc_delete(&self, key: &str) -> AppResult<()> {\n        match Self::entry(key)?.delete_credential() {"),
]
for old, new in pairs:
    if t.count(old) != 1:
        stop(f"expected one place for {old.splitlines()[0]!r}, found {t.count(old)}.")
    t = t.replace(old, new)

anchor = "// ---- Tauri commands -------------------------------------------------------\n"
if t.count(anchor) != 1:
    stop("expected one 'Tauri commands' line.")
ADD = r'''// HODLmind mac sign-in file: on Macs the secrets live in files, not the keychain (see app/mac_signin.py).
impl SecretStore for OsKeychain {
    fn set(&self, key: &str, value: &str) -> AppResult<()> {
        #[cfg(target_os = "macos")]
        let r = mac_file::set(key, value);
        #[cfg(not(target_os = "macos"))]
        let r = self.kc_set(key, value);
        r
    }

    fn get(&self, key: &str) -> AppResult<Option<String>> {
        #[cfg(target_os = "macos")]
        let r = mac_file::get(key);
        #[cfg(not(target_os = "macos"))]
        let r = self.kc_get(key);
        r
    }

    fn delete(&self, key: &str) -> AppResult<()> {
        #[cfg(target_os = "macos")]
        let r = mac_file::delete(key);
        #[cfg(not(target_os = "macos"))]
        let r = self.kc_delete(key);
        r
    }
}

/// One file per secret in ~/Library/Application Support/org.hodlmind.notes/secrets (folder 0700, files 0600).
/// A file holds "v1:<value>", or "deleted" after a sign-out, so a removed secret never comes back from the
/// keychain. A secret with no file yet is read from the keychain once and moved here.
#[cfg(target_os = "macos")]
mod mac_file {
    use super::OsKeychain;
    use crate::error::{AppError, AppResult};
    use sha2::{Digest, Sha256};
    use std::io::Write;
    use std::os::unix::fs::{OpenOptionsExt, PermissionsExt};
    use std::path::PathBuf;

    fn dir() -> AppResult<PathBuf> {
        let home = std::env::var_os("HOME").ok_or_else(|| AppError::new("no home folder"))?;
        Ok(PathBuf::from(home).join("Library/Application Support/org.hodlmind.notes/secrets"))
    }

    fn path(key: &str) -> AppResult<PathBuf> {
        let hex: String = Sha256::digest(key.as_bytes()).iter().map(|b| format!("{b:02x}")).collect();
        Ok(dir()?.join(hex))
    }

    fn write(key: &str, content: &str) -> AppResult<()> {
        let fail = |e: std::io::Error| AppError::new(format!("sign-in file ({key}): {e}"));
        let d = dir()?;
        std::fs::create_dir_all(&d).map_err(fail)?;
        std::fs::set_permissions(&d, std::fs::Permissions::from_mode(0o700)).map_err(fail)?;
        let p = path(key)?;
        let tmp = p.with_extension("new");
        {
            let mut f = std::fs::OpenOptions::new()
                .write(true)
                .create(true)
                .truncate(true)
                .mode(0o600)
                .open(&tmp)
                .map_err(fail)?;
            f.write_all(content.as_bytes()).map_err(fail)?;
            f.sync_all().map_err(fail)?;
        }
        std::fs::rename(&tmp, &p).map_err(fail)
    }

    /// Some(Some(v)): kept here. Some(None): removed here. None: never kept here.
    fn read(key: &str) -> AppResult<Option<Option<String>>> {
        match std::fs::read_to_string(path(key)?) {
            Ok(s) => Ok(Some(s.strip_prefix("v1:").map(str::to_string))),
            Err(e) if e.kind() == std::io::ErrorKind::NotFound => Ok(None),
            Err(e) => Err(AppError::new(format!("sign-in file ({key}): {e}"))),
        }
    }

    pub fn set(key: &str, value: &str) -> AppResult<()> {
        write(key, &format!("v1:{value}"))
    }

    pub fn delete(key: &str) -> AppResult<()> {
        write(key, "deleted")
    }

    pub fn get(key: &str) -> AppResult<Option<String>> {
        if let Some(kept) = read(key)? {
            return Ok(kept);
        }
        // Not moved yet: read it from the keychain once (the Mac may ask this one time), then keep it here.
        let old = OsKeychain.kc_get(key)?;
        if let Some(v) = &old {
            let _ = set(key, v);
        }
        Ok(old)
    }
}

'''
t = t.replace(anchor, ADD + anchor)
p.write_text(t, encoding="utf-8", newline="\n")
print("mac_signin.py: Mac sign-in kept in the app's own folder")
