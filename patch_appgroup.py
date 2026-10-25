#!/usr/bin/env python3
"""Make the app survive a sideload signature without App Groups.

`containerURL(forSecurityApplicationGroupIdentifier:)` returns nil when the
entitlement is absent or not provisioned (AltStore/SideStore with a free
account, or a re-signed IPA that lost `com.apple.security.application-groups`).
Three call sites force-unwrapped it, which is a Swift trap at launch:

  AIChatViewModel.minisAppGroupRoot  (RequestBudget.swift:273)
  AIChatViewModel.minisConfigRoot    (RequestBudget.swift:282)
  MinisApp.migrateSharedDirToAppGroup (MinisApp.swift:1165)

The first two are on the launch path (SoulStore.refreshCache -> ...), so the
app died before the first frame. Fall back to the app's own Application Support
directory: FileProvider visibility is lost, everything else works.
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
assert old in s, "app-group getter not found"
s = s.replace(old, new)
budget.write_text(s)

apps = root / "src/ios/MinisApp.swift"
s = apps.read_text()
old = 'let container = fm.containerURL(forSecurityApplicationGroupIdentifier: "group.com.openminis.app")!'
new = 'guard let container = fm.containerURL(forSecurityApplicationGroupIdentifier: "group.com.openminis.app") else { return }'
assert old in s, "MinisApp force unwrap not found"
s = s.replace(old, new)
apps.write_text(s)

print("patched app-group fallback in", root)
