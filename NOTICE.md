# Before Release

Before Release is an independent adaptation of [open-sourcing](https://github.com/trailofbits/skills/tree/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/open-sourcing) by **Evan Sultanik and Trail of Bits**, version 0.1.2, from [trailofbits/skills](https://github.com/trailofbits/skills). The source snapshot is `c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5`. The upstream work is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Adaptation © 2026 tianyu0413. This version is shared under the same [Creative Commons Attribution-ShareAlike 4.0 International license](https://creativecommons.org/licenses/by-sa/4.0/legalcode). Preserve attribution and indicate further changes. No endorsement by the upstream authors is implied.

## Changes

- Reworked the original workflow and six language guides for read-only, local-first assessments. Adapted the license comparison, engineering checks and final review to evaluate release evidence. Expanded SSH backup detection and narrowed template exemptions to filename warnings. Removed organization detection, account selection and internal policies.
- Ported the eleven indicators in [check_readiness.sh](https://github.com/trailofbits/skills/blob/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/open-sourcing/skills/open-sourcing/scripts/check_readiness.sh) to Python. Added evidence for staged files, version consistency, local documentation links and release clutter. Adapted engineering review to the deliverables, maintenance practices and impact of failures.
- Integrated the independently developed Before Release privacy scanner, redacted reports, regression tests, Swift and macOS checks. Extended detection of embedded UTF-16 paths, connection strings and authorization headers, and added media review reminders. The earlier local revision `e9fe0dc` predates this adaptation and retains its original license.
- The bundled Python tools use the standard library. Optional external scanners are not distributed here. Their own terms apply.
