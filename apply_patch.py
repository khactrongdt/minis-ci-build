#!/usr/bin/env python3
"""Per-file applier: try --3way (needs blobs — clone unfetched), fallback plain apply."""
import subprocess, re, sys, os
PATCH = os.environ.get("GITHUB_WORKSPACE", ".") + "/feature.patch"
APP = os.environ.get("GITHUB_WORKSPACE", ".") + "/app"
# unshallow để 3-way có blob gốc
subprocess.run(["git", "fetch", "--unshallow"], cwd=APP, capture_output=True)
subprocess.run(["git", "fetch", "--tags", "--depth", "200"], cwd=APP, capture_output=True)
data = open(PATCH, "r", encoding="utf-8", errors="surrogateescape").read()
parts = re.split(r"(?m)^(?=diff --git )", data)
ok3, ok1, skip = [], [], []
for i, part in enumerate(parts):
    if not part.startswith("diff --git "):
        continue
    m = re.match(r"diff --git a/(\S+)", part)
    path = m.group(1) if m else f"frag{i}"
    frag = f"/tmp/frag_{i}.patch"
    open(frag, "w", encoding="utf-8", errors="surrogateescape").write(part)
    r3 = subprocess.run(["git", "apply", "--3way", "--whitespace=nowarn", frag], cwd=APP, capture_output=True, text=True)
    if r3.returncode == 0:
        ok3.append(path); continue
    r1 = subprocess.run(["git", "apply", "--whitespace=nowarn", frag], cwd=APP, capture_output=True, text=True)
    if r1.returncode == 0:
        ok1.append(path)
    else:
        skip.append(path)
print(f"APPLIED-3WAY={len(ok3)} APPLIED-PLAIN={len(ok1)} SKIPPED={len(skip)}")
ios_ok = [p for p in ok3+ok1 if p.startswith("src/ios")]
print("IOS-APPLIED:", len(ios_ok))
compat = [p for p in ios_ok if "Compat" in p]
print("COMPAT-APPLIED:", len(compat), compat[:15])
if len(ios_ok) < 20:
    print("TOO FEW iOS APPLIED"); sys.exit(1)
