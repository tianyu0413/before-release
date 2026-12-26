# Release evidence

Identify the intended commit, tag, audience and exact assets. Distinguish a dry run from an actual release.

- Compare version files, package manifests, changelog, release notes, target commit and build metadata. The helper compares root VERSION, package.json version and local v-prefixed SemVer tags on HEAD only. Check other version sources manually. A tag elsewhere in history is not evidence for this build.
- Verify successful tests, build provenance and dependency advisories for the intended version. Inspect release automation for scoped permissions, explicit destinations and short-lived trusted publishing where supported. Treat all account details as owner decisions.
- Scan generated source archives separately from actual downloads. Compare file inventory, architecture, filenames, checksums and signatures with the draft. Exclude personal backups, caches and unrelated files. Use [coverage](coverage.md) and [macOS](macos.md) when applicable.
- Review update channels and rollback options. Report which steps require separate authorization. Do not create or push tags, generate signing credentials, upload builds or publish from this review.
