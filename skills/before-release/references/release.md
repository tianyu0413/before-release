# Release evidence

Identify the intended commit, tag, audience and exact assets. Distinguish a dry run from an actual release. For manual distribution follow local build records, checksums and handoff to the uploader. Review automation below only where used or required.

- Compare version files, package manifests, changelog, release notes, target commit and build metadata. The helper compares root VERSION, package.json version and local v-prefixed SemVer tags on HEAD only. Check other version sources manually. A tag elsewhere in history is not evidence for this build.
- Verify successful tests, build provenance and dependency advisories for the intended version. Inspect release automation for scoped permissions, explicit destinations and short-lived trusted publishing where supported. Treat all account details as owner decisions.
- Scan generated source archives separately from actual downloads. Compare file inventory, architecture, filenames, checksums and signatures with the draft. Exclude personal backups, caches and unrelated files. Use [coverage](coverage.md) and [macOS](macos.md) when applicable.
- Review update channels and rollback options. Report which steps require separate authorization. Do not create or push tags, generate signing credentials, upload builds or publish from this review.

## Reviewing automation

1. Trace one proposed release from an approved commit through a protected tag or release event. For SemVer projects compare `v1.2.3`, `v1.2.3-rc.1` or `v1.2.3-pre.1` with the manifest, changelog and target channel. Apply registry-specific version syntax. Ensure prereleases cannot silently replace stable downloads.
2. Check that tests gate packaging, each supported target is built, and upload jobs consume the same reviewed artifacts by digest. Inspect provenance, signatures and published checksums. Rebuilding in a privileged upload job breaks that chain. Check how reruns avoid replacing released bytes.
3. Verify the intended registry, namespace, maintainer continuity and protected environment with owner-provided evidence. For teams prefer shared stewardship. Check that OIDC trust is limited to the intended repository, workflow and environment. Where tokens are necessary, check scope and rotation without requesting values.
4. Compare dry-run evidence with release notes, upgrade instructions and the recovery plan. Inspect [GitHub workflow protections](github.md) where applicable. Treat unavailable settings as **Unchecked**. Do not trigger the pipeline.
