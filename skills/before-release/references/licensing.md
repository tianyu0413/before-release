# Licensing and attribution

Adapted from [Trail of Bits](../NOTICE.md). Explain the available choices and flag uncertainty for qualified review. Leave the decision to the rights holder.

## Establish constraints

1. Identify the owner, any explicit organizational policy and the material intended for distribution. Check code, documentation, data, fonts, images and bundled dependencies separately. Public visibility alone does not establish reuse rights.
2. Check the upstream revision, contributor rights, dependency licenses, exceptions and how components are combined or shipped. A repository-wide license cannot override obligations on individual components. Flag unclear linking, source delivery or compatibility for review.
3. Ask only about unresolved goals that affect the choice. Is closed-source redistribution acceptable? Is an express patent grant important? Should recipients of distributed modifications receive source? What about remote users of a modified service? Consider downstream ecosystem conventions.
4. Compare suitable options against those answers and verify the applicable texts. If commercial use must be forbidden, explain the conflict with the [Open Source Definition](https://opensource.org/osd). Do not silently switch license families.

## Compare options

| Candidate | Practical distinction |
| --- | --- |
| [MIT](https://opensource.org/license/mit) | Short permissive terms. Retain required notices. No express patent grant in the text. |
| [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) | Permissive with an explicit contributor patent grant subject to conditions. Check change notices and any applicable NOTICE obligations. |
| [GPLv3](https://www.gnu.org/licenses/gpl-3.0.html) | Consider when distributing covered modified software should carry copyleft and corresponding source obligations. Check how binaries and source are provided. |
| [AGPLv3](https://www.gnu.org/licenses/agpl-3.0.html#section13) | Also examine section 13 when users interact remotely with a modified program. Check the source offer to those users. This does not prohibit commercial hosting. |
| [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | For content such as documentation. Review attribution, indication of changes and share-alike when sharing adaptations. Commercial use is allowed. |
| [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) | For eligible content with a noncommercial restriction. Keep this distinction visible when describing a mixed project. |

[Creative Commons guidance](https://creativecommons.org/faq/) recommends software licenses for software. For existing works preserve the applicable terms. Never assume a preferred alternative can replace them.

## Verify the release

- Compare the complete license text, README, package metadata, [SPDX identifiers](https://spdx.org/licenses/), file headers and distributed copies. Distinguish `-only` from `-or-later` and license alternatives from cumulative requirements.
- For a fork, preserve original authorship, notices, disclaimers and required links. Identify modifications and their scope. Check third-party exceptions and share-alike terms. Request evidence of permission before suggesting relicensing prior contributions.
- Inspect what recipients actually receive, including vendor code, examples, generated assets and binary notices. Confirmed missing rights block distribution. Unresolved obligations need review. Do not change files or accept terms during the audit.
