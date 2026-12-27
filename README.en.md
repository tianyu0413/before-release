# Before Release

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-24292F)](skills/before-release/SKILL.md)
![Local read-only scan](https://img.shields.io/badge/Local-Read--only-18765D)
![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB)
[![License CC BY-SA 4.0](https://img.shields.io/badge/License-CC_BY--SA_4.0-596582)](LICENSE)

[简体中文](README.md) · **English**

**A Codex Skill for pre-release privacy checks.**

Check Git history, source code, and release packages for secrets, personal email addresses, local paths, and AI session logs.

Your username can end up in a compiled app even if it never appears in the source. Try this in Codex.

```text
$before-release Check only MyApp.dmg for my username and local file paths.
```

The read-only scanner runs locally and reports risks and gaps. The skill never edits files or publishes your project.

Adapted from [open-sourcing 0.1.2](NOTICE.md) by Evan Sultanik and Trail of Bits under [CC BY-SA 4.0](LICENSE).

## When does a review start?

The skill reviews only when you ask. Use plain language or invoke `$before-release` directly.

| Starts a review | Skips the review |
| --- | --- |
| Review these changes before committing. | Check the code logic before committing. |
| Check the changes, then push if everything looks good. | Run the tests, then push. |
| Is this repository ready to open source? | Make this repository public. |
| Check the installer for personal information. | Build the DMG. |

Asking only for a commit or push, declining a review, or discussing how the skill works won't start a scan.

## Install, update and uninstall

The helpers use the Python 3.9+ standard library. Repository checks also require Git. Mounting a DMG requires macOS.

Extract the source archive or clone the repository. From the root containing `skills/`, install into the [Codex user directory](https://developers.openai.com/codex/skills/) at `~/.agents/skills`. If you already use `$CODEX_HOME/skills` (typically `~/.codex/skills`), keep that copy or remove it before migrating to avoid duplicate installs.

```sh
skills_dir="$HOME/.agents/skills"
legacy="${CODEX_HOME:-$HOME/.codex}/skills"
if [ -e "$legacy/before-release" ] || [ -e "$skills_dir/before-release" ]; then
  echo "Before Release is already installed."
else
  mkdir -p "$skills_dir" && cp -R skills/before-release "$skills_dir/"
fi
```

In a new Codex session, try `$before-release Review this repository before I make it public.`

To **uninstall**, move the installed copy into a temporary backup directory. The command prints its location. Save any personal changes separately. To **update**, uninstall first and repeat the install step from the new checkout.

```sh
installed="$HOME/.agents/skills/before-release"
test -d "$installed" || installed="${CODEX_HOME:-$HOME/.codex}/skills/before-release"
test -d "$installed" && backup=$(mktemp -d) && mv "$installed" "$backup/" && echo "$backup"
```

## Which checks fit your project?

Pre-commit and pre-push reviews focus on the outgoing changes. For a release, describe what you plan to share and who will receive it.

- **Source only** — Review exposed history, privacy, rights and first use. Local results for the current revision can suffice for a personal tool. Missing CI, dependency bots or automated releases alone do not affect the decision.
- **Source and downloads** — Assess the source and each final download separately. Even a solo maintainer needs to check for embedded credentials, personal paths and any applicable signing or update requirements.
- **Shared maintenance or full review** — Review tests, permissions and release procedures in light of collaboration, release frequency and the impact of failures. Investigate failed mandatory CI even when local tests pass.

## Standalone use

```sh
audit=skills/before-release/scripts/audit.py
python3 -I "$audit" --repo .
python3 -I skills/before-release/scripts/readiness.py --repo .
python3 -I "$audit" --artifact /path/to/Product.app
python3 -I "$audit" --artifact /path/to/Product.zip
python3 -I "$audit" --artifact /path/to/Product.dmg --mount-dmg
```

### Reading the results

- **Privacy** — `audit.py` covers Git history, staged content, unignored working files or a specified artifact. Optionally pass `--gitleaks /absolute/path/to/gitleaks` with a trusted external Gitleaks v8 binary for repository scans. Only the outcome is reported. No automatic installation.
- **Readiness** — `readiness.py` checks README, license, contribution policy, security, conduct, ignore rules, editor settings, CI, dependency updates, tests and SemVer tags. It distinguishes indexed and untracked files. Changelog, version, simple local links and clutter receive separate checks. Missing optional indicators are informational. Exit 2 means incomplete.
- **On demand** — Python, JavaScript / TypeScript, Go, Rust, C/C++, Ruby and Swift. Skip repository readiness for artifact-only requests.
- **Limits** — Built-in checks flag common database URLs containing passwords, Bearer values and Basic authorization headers. The Gitleaks option checks Git history only. Images, videos and PDFs need visual review. No OCR is performed.

The following exit codes apply to `audit.py`.

The JSON summary reports pattern occurrences in `summary.matches` and automatic coverage gaps in `summary.gaps`. Repeated versions count separately. Matches are redacted and filenames hashed by default. Only use `--show-paths` in a trusted local context.

| Exit | Meaning |
| --- | --- |
| 0 | No built-in hits. Verify publication scope separately. |
| 1 | Findings need triage. |
| 2 | Incomplete checks, possibly alongside findings. |

## Redacted example

A fictional assistant report follows.

> **Decision** — Hold publication.
>
> **Coverage** — 12 commits and one ZIP. Gitleaks ran.
>
> **Finding** — A deleted archive contains a personal email. Confirm consent and review the affected history.
>
> **Gap** — One screenshot still needs visual review for private messages.

## Who checks what

| Reviewer | Scope |
| --- | --- |
| Local scanner | Git objects, staged and working files, common paths and secrets, ZIPs and trusted single-volume DMGs. Reports whether key project files are indexed. |
| Assistant and maintainer | Context, screenshots, private business information, licensing, documentation and actual distribution inventory. |
| Independent tools | Gitleaks supplements credential detection. GitHub settings, Apple signatures and notarization require separate checks. |

The script does not upload content. Assistants may receive tool output. Keep raw reports private. Reports identify unverified checks within scope. See [limits](skills/before-release/references/coverage.md), [repository review](skills/before-release/references/repository.md) and [macOS checks](skills/before-release/references/macos.md).

## Contributing

Run `python3 -I -B -m unittest discover -s tests`. Include a minimal synthetic regression test, environment and results with fixes. Follow the [security guide](SECURITY.md) for private reports. Distributed under [CC BY-SA 4.0](LICENSE).

[Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Upstream and changes](NOTICE.md) · [Coverage map](UPSTREAM.md)

## References

[open-sourcing](https://github.com/trailofbits/skills/tree/main/plugins/open-sourcing) · [pii-check](https://github.com/clewisdev/skills/tree/main/pii-check) · [secret-scanning](https://skills.sh/github/awesome-copilot/secret-scanning) · [github-release](https://github.com/jezweb/claude-skills/tree/main/plugins/dev-tools/skills/github-release) · [macos-release](https://github.com/fayazara/macos-app-skills/tree/main/release)
