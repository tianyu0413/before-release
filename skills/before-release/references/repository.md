# Opening a repository

Adapted from the [upstream workflow](../NOTICE.md). Start with privacy. If the intended history includes confidential material, pause before any visibility change.

## Read the evidence

The readiness helper reports eleven indicators. It distinguishes regular files in the Git index from untracked candidates. It checks local version tags separately. A file can be indexed but still missing from the intended commit. A present workflow may never have run. Compare the selected ref with the index and working tree before drawing conclusions.

- Check the README from a new user's perspective. Look for purpose, prerequisites, installation, an example, supported versions, limitations, license and how to contribute. Check a usable private reporting route. Review [rights and attribution](licensing.md).
- Inspect reported clutter, generated content, untracked dependencies and ignore rules. The link check covers simple inline local Markdown links in indexed documents up to 1 MiB. Inspect anchors, complex Markdown, HTML, external destinations and generated docs separately.
- Look for evidence of a clean checkout using only documented steps. Do not execute untrusted code during review. If a separate verification task is authorized, compare the exact tested revision and environment with the release.
- For small personal tools, inline contribution guidance can suffice. For libraries review public API docs, compatibility, automated tests and dependency support. For standalone apps review distribution artifacts. For Skills check triggers, bundled helper paths, untrusted inputs and synthetic tests. For collaborative projects assess conduct and maintenance policies.
- Discuss missing indicators in context. No tag is normal before a first release. No CI is different from failing CI. A simple script may not require a package registry, bot or hosted docs.

## Languages

Use the relevant guides only. File markers are hints, especially in fixtures and monorepos. Preserve existing tools that already meet the goal.

[Python](languages/python.md) · [JavaScript and TypeScript](languages/javascript.md) · [Rust](languages/rust.md) · [Go](languages/go.md) · [C and C++](languages/cpp.md) · [Ruby](languages/ruby.md) · [Swift](languages/swift.md)
