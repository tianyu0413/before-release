# Verify the delivered macOS app

1. Identify the exact image and its checksum. For a trusted local DMG within scope, use the helper below. It attaches read-only without opening Finder, examines the mounted tree and attempts to detach in a finally block. If mounting is disallowed, unavailable or fails, report incomplete. Never mount an unknown third-party image on the user's host for convenience.

   ```sh
   shasum -a 256 "$DMG"
   python3 -I "$SKILL_DIR/scripts/audit.py" --artifact "$DMG" --mount-dmg
   ```

2. Confirm the mounted inventory, volume name, installer links, hidden files and nested bundles. The automatic mount covers a single file system. Account separately for other partitions, extended attributes, Finder metadata and disk image metadata. Do not run the app. For an already mounted or unpacked bundle, set APP to its path.

   ```sh
   python3 -I "$SKILL_DIR/scripts/audit.py" --artifact "$APP"
   codesign --verify --deep --strict "$APP"
   plutil -extract CFBundleExecutable raw "$APP/Contents/Info.plist"
   ```

3. Check the executable named in Info.plist under Contents/MacOS, embedded frameworks, helper apps, extensions, plug-ins, resources and all architecture slices. Review signing identity, entitlements, provisioning profiles, absolute library references, source maps, debug symbols and embedded configuration locally. Verify that necessary public identifiers are intentional. A valid signature alone says nothing about privacy.
4. If a local path is detected, distinguish debug map entries (SO and OSO), debug sections, literal strings and linked dependencies. For a local executable BIN, this diagnostic prints counts instead of paths.

   ```sh
   nm -ap "$BIN" | awk '$5 == "SO" || $5 == "OSO" {n[$5]++} END {for (k in n) print k, n[k]}'
   ```

   Check that nm succeeded. Counts reflect symbols, not unique leaked paths. Plain strings output can miss Mach-O metadata. Compare raw scan results on the build product and the actual exported executable. If a debug map is responsible, consider stripping debug symbols on a distribution copy **before** signing and preserving symbols privately for crash analysis. Literal strings require a source or build configuration fix. Never strip a signed deliverable in place. Rebuild, sign, package and verify the final image again.

## Distribution readiness

For a public macOS release, match bundle ID, marketing version, build number, minimum OS and CPU slices against the advertised download. Confirm archive/export provenance. Distinguish ad hoc signing from Developer ID signing, notarization and ticket stapling. Inspect evidence for the app and final DMG independently. Do not initiate an online submission. Mark missing evidence explicitly.

If the app uses Sparkle, check the appcast channel, download URL, version progression, minimum OS, byte length and update signature against the final archive. Confirm that the public verification key is bundled and the signing key stays private. A checksum alone cannot authenticate an update.
