# Opening a repository

Adapted from the [upstream workflow](../NOTICE.md). Start with privacy. If the intended history includes confidential material, pause before any visibility change.

## Read the evidence

The readiness helper reports eleven indicators. It distinguishes indexed files from untracked candidates and checks local version tags separately. Compare the selected ref with the index and working tree. The `ci` marker matches any GitHub workflow, even a manual release. Inspect triggers and results before claiming test coverage.

- Check the README from a new user's perspective. Look for purpose, prerequisites, installation, an example, supported versions, limitations, license and how to contribute. Check a usable private reporting route. Review [rights and attribution](licensing.md).
- Inspect reported clutter, generated content, untracked dependencies and ignore rules. The link check covers simple inline local Markdown links in indexed documents up to 1 MiB. Inspect anchors, complex Markdown, HTML, external destinations and generated docs separately.
- Look for evidence of a clean checkout using only documented steps. Do not execute untrusted code during review. If a separate verification task is authorized, compare the exact tested revision and environment with the release.
- For libraries review public API docs, compatibility, automated tests and dependency support. For standalone apps inspect the artifacts being distributed. For Skills check triggers, bundled helper paths, untrusted inputs and synthetic tests.

## Languages

Use the relevant guides only. File markers are hints, especially in fixtures and monorepos. Preserve existing tools that already meet the goal.

[Python](languages/python.md) · [JavaScript and TypeScript](languages/javascript.md) · [Rust](languages/rust.md) · [Go](languages/go.md) · [C and C++](languages/cpp.md) · [Ruby](languages/ruby.md) · [Swift](languages/swift.md)

## Engineering evidence

Use the stated audience, maintainers, release frequency and consequences of a failure. Avoid assigning a tier from file counts or asking the user to choose one. Combine the relevant cases.

| Situation | Evidence to look for |
| --- | --- |
| Personal tool, occasional source sharing | A working example, documented local checks and results for the reviewed revision can suffice. Contribution and private reporting instructions can live in the README. |
| Small project accepting contributions | Check whether others can reproduce the tests, submit fixes and report problems. Review how maintainers handle regressions and dependency updates, including manual processes. |
| Multiple teams, frequent releases or many downstream users | Inspect review responsibilities, required checks, compatibility coverage, conduct and maintenance policies, dependency response and release permissions. |
| High impact at any size | Follow the specific risk. For example, verify that private fixtures stay out of history, or that an updater authenticates the exact download. Investigate unsafe automation even in a one-person repository. |

- Match supported platforms and runtimes to results for the proposed revision, including the oldest advertised version and a current one. Accept equivalent local evidence where allowed. If CI exists, check PR coverage, required jobs and package tests. Explain relevant gaps.
- Distinguish optional automation from a failed test, a missing required check or a promise without evidence. Identify the smallest useful verification. A missing compatibility result may need one targeted test. A recurring failure across contributors may justify CI if the benefit outweighs runner time and upkeep.
- Look for enforced formatting, lint and applicable type checks. Keep existing working tools. Recommend a replacement only for a demonstrated gap. Where regressions matter, consider a coverage floor or a check against the base branch. Check whether changed behavior has tests even when coverage is high.
- For public APIs, check a sample signature and example against the exported interface. Look for a successful docs build, a versioned site when needed, and working links from the README and project website. Check generated pages for internal names and paths.
- For hosted CI, consult [workflow checks](github.md). For published packages, trace the [release process](release.md). Tool names in the language guides are examples of evidence to inspect. Do not run project commands during review.

## Final review

1. Follow the README as a new contributor using clean-checkout logs or independently authorized verification. Confirm prerequisites, install, one copyable example and test results without private dependencies or local state. Mark unverified execution **Unchecked** and explain whether it affects this decision.
2. Reconcile history, index, selected revision and any actual uploads. Confirm the privacy scan covered what will be shared, including any hosted history that becomes public. Distinguish deliberate omissions from failures.
3. After authorized fixes, rerun affected scans and readiness checks on the final revision and regenerated assets. Report remaining gaps, owner decisions and the smallest next steps. Keep publication separate.
