#!/usr/bin/env python3
import base64, hashlib, json, os, subprocess, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cat_bytes = open(os.path.join(root, "catalog.json"), "rb").read()
cat = json.loads(cat_bytes)
pkgs = cat["packages"]; assert pkgs, "empty catalog"
ids = [p["id"] for p in pkgs]; assert len(ids) == len(set(ids)), "duplicate id"
sig = base64.b64decode(open(os.path.join(root, "catalog.json.sig")).read())
open("/tmp/catalog.sig.bin", "wb").write(sig)
r = subprocess.run(["openssl", "dgst", "-sha256", "-verify",
    os.path.join(root, "publisher/catalog-signing-public.pem"),
    "-signature", "/tmp/catalog.sig.bin", os.path.join(root, "catalog.json")],
    capture_output=True, text=True)
assert r.returncode == 0 and "Verified OK" in r.stdout, "signature FAIL"
want = set()
for p in pkgs:
    fn = p["url"].split("/")[-1]; want.add(fn)
    assert p["size"] < 10_000_000, f">10MB USB-only: {fn}"
    assert len(p.get("changelog", "")) <= 64, f"changelog >64: {p['id']}"
    raw = open(os.path.join(root, "packages", fn), "rb").read()
    assert b"\n" not in raw.strip(), f"b64 not unwrapped: {fn}"
    data = base64.b64decode(raw)
    assert len(data) == p["size"], f"size mismatch: {fn}"
    assert hashlib.sha256(data).hexdigest() == p["sha256"], f"sha mismatch: {fn}"
have = set(os.listdir(os.path.join(root, "packages")))
assert have == want, f"latest-only mismatch extra={have-want} missing={want-have}"
print(f"OK catalog v{cat['catalogVersion']} {len(pkgs)} packages signature+sha+latest-only")
