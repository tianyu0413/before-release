# Coverage and limits

**Repository.** Use a checkout root. The helper reads locally reachable Git objects, staged blobs, tracked files and unignored new files. It does not fetch remote refs or read ignored backups by default. Separately account for LFS payloads, submodules, reflogs and distributed bundles. A blob can occur in several commits. File presence in the index is not evidence of quality or inclusion in a particular tag.

**Patterns.** The helper inspects raw bytes, slash-escaped JSON and common embedded UTF-16 text in overlapping blocks. It looks for personal paths, email addresses, common token formats, Bearer values, Basic authorization headers and passwords in URLs including PostgreSQL, MySQL, MongoDB and Redis. Pattern matches are leads. Length thresholds, unfamiliar schemes, split or encoded values and other credential formats can cause misses. Gitleaks is optional and applies to Git history only. GitHub noreply aliases are exempt. The helper cannot infer intent, decode every binary format or perform OCR.

**Media.** Common image, document and video suffixes including GIF, AVIF, HEIF, WebM and M4V trigger `incomplete:visual-review`. The scanner still checks their bytes. Review visible content, recordings and metadata locally even for renamed or unrecognized media. Keep them unverified if this requires transmitting private media.

**Filename triage.** Treat SSH key backups, public keys and credential files as review candidates. A filename alone cannot confirm exposure. Conventional templates such as `.env.sample` and `credentials.example.json` skip only the name warning. The scanner still checks the contents. Check the origin of sample data separately.

**Archives.** ZIP, IPA, APK and JAR members are inspected in memory. ZIP signatures at the start of a Git blob trigger the same inspection, including staged and deleted versions. Up to two more ZIP layers inside an outer archive are supported. Encryption, corruption, unsupported formats and depth limits require separate review. Renamed formats, embedded archives, disk image metadata and container layers may escape checks. Never run target programs or unpack untrusted paths into a workspace.

**Limits.** 128 MiB per item, 2 GiB cumulative and 100,000 items per run. Nested members share the budget. This does not sandbox parsers. Treat errors or absent results as incomplete.

**Output.** JSON includes pattern occurrences (`summary.matches`), automatic coverage gaps (`summary.gaps`), counts by rule, object and item counts, and up to 60 examples. Counts include repeated versions. Only use `--show-paths` for safe filenames in a trusted local context. A requested Gitleaks scan contributes one alert or gap on findings or failure. Unrequested external tools and manual checks are outside these counters. Record their status explicitly in the final report.
