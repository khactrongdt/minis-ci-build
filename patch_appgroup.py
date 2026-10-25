#!/usr/bin/env python3
"""Make the app survive a sideload signature without App Groups.

`containerURL(forSecurityApplicationGroupIdentifier:)` returns nil when the
entitlement is absent or not provisioned (AltStore/SideStore with a free
account, or a re-signed IPA that lost `com.apple.security.application-groups`).
Two call sites force-unwrapped it, which is a Swift trap at launch:

  AIChatViewModel.minisAppGroupRoot  (AIChatViewModel+RequestBudget.swift)
  AIChatViewModel.minisConfigRoot    (AIChatViewModel+RequestBudget.swift)
  MinisApp.migrateSharedDirToAppGroup (MinisApp.swift)

The first two are on the launch path (SoulStore.refreshCache -> ...), so the
app died before the first frame. Fall back to the app's own Application Support
directory: FileProvider visibility is lost, everything else works.

1.15 (6eda5523) kept the same two shapes, so the rewrite below is unchanged;
it is idempotent, which lets the same script run before and after a partial
manual back-port.
"""
import pathlib
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "app")

budget = root / "src/ios/Agent/Chat/AIChatViewModel+RequestBudget.swift"
s = budget.read_text()
old = """FileManager.default.containerURL(
            forSecurityApplicationGroupIdentifier: SharedContainerStore.appGroupID
        )!"""
new = """(FileManager.default.containerURL(
            forSecurityApplicationGroupIdentifier: SharedContainerStore.appGroupID
        ) ?? FileManager.default.urls(for: .applicationSupportDirectory, in: .userDomainMask)[0])"""
if new in s:
    print("app-group getter already has a fallback")
elif old in s:
    s = s.replace(old, new)
    budget.write_text(s)
else:
    sys.exit("app-group getter not found (checked 1.15 shape)")

apps = root / "src/ios/MinisApp.swift"
s = apps.read_text()
old = 'let container = fm.containerURL(forSecurityApplicationGroupIdentifier: "group.com.openminis.app")!'
new = 'guard let container = fm.containerURL(forSecurityApplicationGroupIdentifier: "group.com.openminis.app") else { return }'
if new in s:
    print("migrateSharedDirToAppGroup already guards the container")
elif old in s:
    s = s.replace(old, new)
    apps.write_text(s)
else:
    sys.exit("MinisApp force unwrap not found (checked 1.15 shape)")

print("patched app-group fallback in", root)
