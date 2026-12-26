# Repository and release checks

Use only sections relevant to the request. Separate confirmed blockers from optional improvements.

## Privacy first

- Compare the intended push with the scanner's wider view of local refs and working files. Check authors, committers, trailers, taggers, ref names and deleted files. Trace an object ID to affected commits locally with `git log --all --find-object=<id> --format=%h`. Do not print raw patches.
- Supplement the helper with a trusted installed Gitleaks v8. From a neutral working directory, use `gitleaks git --no-banner --redact --log-level error --log-opts=--all "$REPO_ROOT"`. Check exclusions and signal any coverage gap. Never verify a suspected secret against a live service.
- Look for real names, client examples, internal URLs, screenshots, logs, partial tokens, AI handoffs, plans and exported sessions. Inspect personal editor and assistant settings separately from intentional shared instructions. Review ignore rules, staged content and packaging scripts. Ignoring a tracked file does not remove its history.
- If a secret ever escaped, rotate it first. Discuss coordinated history cleanup or a fresh reviewed export. Do not rewrite history, paste secrets into commands or assume old copies disappeared. For recurring issues suggest a staged-file or pre-push check.

## Opening a project

- Confirm the intended audience, public attribution, right to distribute the code, license choice and dependency notices. Flag missing evidence. Never assume a license for the owner.
- Check that the README explains purpose, requirements, installation, usage and limitations without private paths. Verify links, public examples, contribution guidance and a usable private security contact.
- Review the language-specific build, lockfiles, test commands, dependency advisories and CI results for the intended commit. Distinguish documented instructions from an actual clean build. Only run trusted builds in a separately authorized verification task.
- Inspect generated content and release inventory for unnecessary caches, personal assets, test data, source maps and backups.

## GitHub, when in scope

Use authorized read-only access to the named repository. If it is local only, skip hosted operations. For a visibility change, review existing issues, PRs, wiki, Actions logs, artifacts and releases. Check repository rules, workflow permissions, secret scanning and push protection where available. Review custom patterns, bypasses, exclusions and unresolved alerts. Do not reveal alert payloads. Flag missing access instead of inferring success.

## Preparing a version

Compare the version file, changelog, tag target, build metadata and tested commit. Verify release notes, draft status, platform labels, checksums, signatures and the exact attachment list. Check generated source archives separately from installer files. For a future release, propose the next steps in order and stop before creating tags, pushing or publishing. If the user separately requests those actions, follow the project's documented release process and verify each result.
