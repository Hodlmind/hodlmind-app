#!/bin/bash
exec > >(tee "$GITHUB_WORKSPACE/linux-repack.log") 2>&1
sudo apt-get install -y squashfs-tools >/dev/null
set -euo pipefail
A=$(ls "$GITHUB_WORKSPACE"/source/app/apps/desktop/src-tauri/target/x86_64-unknown-linux-gnu/release/bundle/appimage/*.AppImage | head -1)
echo "the AppImage: $(basename "$A"), $(stat -c %s "$A") bytes"
OFF=$(python3 - "$A" <<'PY'
import struct, sys
d = open(sys.argv[1], "rb").read(64)
assert d[:4] == b"\x7fELF" and d[4] == 2, "not a 64-bit ELF"
shoff, = struct.unpack_from("<Q", d, 0x28); shentsize, shnum = struct.unpack_from("<HH", d, 0x3A)
off = shoff + shentsize * shnum
with open(sys.argv[1], "rb") as f:
    f.seek(off); assert f.read(4) == b"hsqs", "no squashfs where the runtime ends"
print(off)
PY
)
COMP=$(unsquashfs -s -o "$OFF" "$A" | sed -n 's/^Compression //p' | head -1)
echo "runtime ends at $OFF; compression $COMP"
W=$(mktemp -d); cd "$W"
unsquashfs -q -n -o "$OFF" -d squashfs-root "$A" >/dev/null
gone=$(find squashfs-root/usr/lib -maxdepth 2 \( -name 'libepoxy.so*' -o -name 'libwayland-client.so*' -o -name 'libwayland-cursor.so*' -o -name 'libwayland-egl.so*' -o -name 'libwayland-server.so*' \) -print -delete)
echo "left out:"; echo "$gone"
[ -n "$gone" ] || { echo "none of those libraries were in the app; the build has changed, so stop and look"; exit 1; }
head -c "$OFF" "$A" > runtime
mksquashfs squashfs-root fs.sqfs -root-owned -noappend -comp "$COMP" -quiet >/dev/null
cat runtime fs.sqfs > repacked.AppImage; chmod +x repacked.AppImage
unsquashfs -q -n -o "$OFF" -d check repacked.AppImage >/dev/null
test -e check/AppRun && test -e check/usr/bin/desktop
test -z "$(find check/usr/lib -maxdepth 2 \( -name 'libepoxy.so*' -o -name 'libwayland-*.so*' \))"
cmp -n "$OFF" "$A" repacked.AppImage
cp repacked.AppImage "$A"; chmod +x "$A"
echo "repacked: $(stat -c %s "$A") bytes; the five libraries are gone; the rest is unchanged"

