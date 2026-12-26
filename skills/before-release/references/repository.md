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

## Engineering evidence

- Match each supported platform and runtime to passing results on the proposed revision. Include the oldest advertised version and a current one. Check whether PRs exercise the matrix and release jobs test the actual packages. Explain skipped combinations.
- Look for enforced formatting, lint and applicable type checks. Keep existing working tools. Recommend a replacement only for a demonstrated gap. Where regressions matter, consider a coverage floor or a check against the base branch. Check whether changed behavior has tests even when coverage is high.
- For public APIs, check a sample signature and example against the exported interface. Look for a successful docs build, a versioned site when needed, and working links from the README and project website. Check generated pages for internal names and paths.
- For hosted CI, consult [workflow checks](github.md). For published packages, trace the [release process](release.md). Tool names in the language guides are examples of evidence to inspect. Do not run project commands during review.

## Final review

1. Follow the README as a new contributor using clean-checkout logs or independently authorized verification. Confirm prerequisites, install, one copyable example and test results without private dependencies or local state. Mark unverified execution **Unchecked**.
2. Reconcile history, index, selected revision and any actual uploads. Confirm the privacy scan covered what will be shared, including any hosted history that becomes public. Distinguish deliberate omissions from failures.
3. After authorized fixes, rerun affected scans and readiness checks on the final revision and regenerated assets. Report remaining gaps, owner decisions and the smallest next steps. Keep publication separate.
