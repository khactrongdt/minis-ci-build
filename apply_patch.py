#!/usr/bin/env python3
"""Tolerant patch applier: split feature.patch per-file, apply what fits, skip what doesn't."""
import subprocess, re, sys, os

PATCH = os.environ.get("GITHUB_WORKSPACE", ".") + "/feature.patch"
APP = os.environ.get("GITHUB_WORKSPACE", ".") + "/app"
data = open(PATCH, "r", encoding="utf-8", errors="surrogateescape").read()
parts = re.split(r"(?m)^(?=diff --git )", data)
ok, skip = [], []
for i, part in enumerate(parts):
    if not part.startswith("diff --git "):
        continue
    m = re.match(r"diff --git a/(\S+)", part)
    path = m.group(1) if m else f"frag{i}"
    frag = f"/tmp/frag_{i}.patch"
    open(frag, "w", encoding="utf-8", errors="surrogateescape").write(part)
    r = subprocess.run(["git", "apply", "--whitespace=nowarn", frag], cwd=APP,
                       capture_output=True, text=True)
    if r.returncode == 0:
        ok.append(path)
    else:
        skip.append(path)
print(f"APPLIED={len(ok)} SKIPPED={len(skip)}")
print("APPLIED-FILES:", ",".join(ok[:40]))
print("SKIPPED-FILES:", ",".join(skip[:40]))
if len(ok) < 5:
    print("TOO FEW APPLIED — patch mismatch beyond tolerance"); sys.exit(1)
