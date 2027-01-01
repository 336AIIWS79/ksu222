#!/usr/bin/env python3
"""AIIWSovoeSU fork tool: rebind official KernelSU LKM binaries to our manager identity.

The GKI LKM is built upstream in the KernelSU DDK (Linux) container. This Windows
workstation has no Linux/DDK environment, so we start from the official v3.3.1
release LKM binaries (digests verified against the official release.json) and patch
exactly the three compile-time constants that tie the module to a manager APK:

  1. EXPECTED_SIZE  : `cmp w21, #0x33b`  -> `cmp w21, #0x362` in check_block()
  2. EXPECTED_HASH  : 64-char SHA-256 of the manager signing certificate (rodata)
  3. KSU_PACKAGE_NAME: "me.weishu.kernelsu" -> "com.aiwsvoe.su" (rodata, NUL padded)

Nothing else in the ELF is touched; section sizes and offsets are unchanged.
"""
import hashlib, json, os, re, struct, sys

SRC = r"C:\ksu-build\official\lkm"
REL = r"C:\ksu-build\official\release.json"
DST = sys.argv[1] if len(sys.argv) > 1 else r"C:\aiwsbuild\build\lkm\aarch64"

OLD_HASH = b"c371061b19d8c7d7d6133c6a9bafe198fa944e50c1b31c9d8daa8d7f1fc2d2d6"
OLD_PKG = b"me.weishu.kernelsu"
OLD_IMM = 0x33B

NEW_HASH = b"851660f299ca8bba1ce4914a917e7f689aaf11561210e471aa71ec7dda741366"
NEW_PKG = b"com.aiwsvoe.su"
NEW_IMM = 0x362
assert len(NEW_HASH) == 64
assert len(NEW_PKG) <= len(OLD_PKG)

def patch_cmp_text(data):
    hits = []
    for off in range(0, len(data) - 3, 4):
        w = struct.unpack_from("<I", data, off)[0]
        if (w & 0xFFC00000) != 0x71000000:   # SUBS (immediate), 32-bit
            continue
        if ((w >> 22) & 0x3) != 0:           # shift == 0
            continue
        if (w & 0x1F) != 0x1F:               # Rd == WZR -> CMP
            continue
        if ((w >> 10) & 0xFFF) != OLD_IMM:
            continue
        neww = (w & ~(0xFFF << 10)) | (NEW_IMM << 10)
        hits.append((off, w, neww))
        struct.pack_into("<I", data, off, neww)
    return hits

def main():
    os.makedirs(DST, exist_ok=True)
    rel = json.load(open(REL, encoding="utf-8"))
    digests = {a["name"]: a["digest"].split(":", 1)[1] for a in rel["assets"]}
    files = sorted(f for f in os.listdir(SRC) if f.startswith("lkm-aarch64-") and f.endswith("_kernelsu.ko"))
    assert len(files) == 8, files
    for name in files:
        data = bytearray(open(os.path.join(SRC, name), "rb").read())
        raw_hash = hashlib.sha256(open(os.path.join(SRC, name), "rb").read()).hexdigest()
        assert raw_hash == digests[name], f"{name}: source binary does not match official release digest"
        assert data.count(OLD_HASH) == 1, f"{name}: expected hash occurrences {data.count(OLD_HASH)}"
        assert data.count(OLD_PKG) == 3, f"{name}: expected package occurrences {data.count(OLD_PKG)}"
        hits = patch_cmp_text(data)
        assert len(hits) == 1, f"{name}: cmp sites {len(hits)}"
        assert data.count(OLD_HASH) == 1
        data = data.replace(OLD_HASH, NEW_HASH)
        repl = NEW_PKG + b"\x00" * (len(OLD_PKG) - len(NEW_PKG))
        data = data.replace(OLD_PKG, repl)
        assert OLD_HASH not in data and OLD_PKG not in data
        out_name = name.replace("lkm-aarch64-", "")
        out = os.path.join(DST, out_name)
        open(out, "wb").write(data)
        assert len(data) == os.path.getsize(os.path.join(SRC, name))
        print(f"OK {out_name:34s} size={len(data):7d} cmp@0x{hits[0][0]:x} 0x{hits[0][1]:08x}->0x{hits[0][2]:08x} sha256={hashlib.sha256(data).hexdigest()}")

if __name__ == "__main__":
    main()
