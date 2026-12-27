# Upstream coverage

Baseline: [Trail of Bits open-sourcing 0.1.2](https://github.com/trailofbits/skills/tree/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/open-sourcing/skills/open-sourcing) · [Attribution and changes](NOTICE.md)

Use this map when updating the pinned revision. A guide requires human or agent review. A script produces evidence only for the checks named here.

| Upstream workflow | Before Release | Behavior to preserve |
| --- | --- | --- |
| 1. Organization profile | [Entry point](skills/before-release/SKILL.md) | Intentionally omit detect_org.sh and company policy. Use explicit owner decisions. |
| 2. Secrets first | [Privacy](skills/before-release/references/privacy.md), [scanner](skills/before-release/scripts/audit.py) | Ask about confidential history when unclear. Inspect local history, index, worktree and requested artifacts. Optional trusted Gitleaks. Keep hidden or unavailable surfaces explicit. |
| 3. Readiness | [Readiness helper](skills/before-release/scripts/readiness.py), [coverage](skills/before-release/references/coverage.md) | Keep all eleven indicators and evidence about versions, clutter and links. Interpret missing files in context. Filename warnings live in the scanner. |
| 4. Documentation | [Repository](skills/before-release/references/repository.md) | Verify first use, examples, reporting, contribution guidance and API docs where relevant. |
| 5. Licensing | [Licensing](skills/before-release/references/licensing.md) | Compare goals, dependencies, forks, metadata and distributed notices. Leave selection to the owner. |
| 6. Tests and CI | [Engineering evidence](skills/before-release/references/repository.md#engineering-evidence) | Match local or CI evidence to actual support, collaboration and risk. Retain matrix, tooling, coverage, docs and required job checks where applicable. No project execution during review. |
| 7. Settings | [GitHub](skills/before-release/references/github.md) | Check rulesets, required jobs, updates, labels, workflow permissions and visibility risks. Separate local configuration from verified hosting state. |
| 8. Versioning and releases | [Release](skills/before-release/references/release.md) | Trace versions, tag, build, provenance and trusted publishing without triggering any release. |
| 9. Ecosystems | [Language guides](skills/before-release/references/repository.md#languages) | Keep Python, C/C++, Rust, Go, JS/TS and Ruby guidance. Swift and [macOS](skills/before-release/references/macos.md) extend the baseline. |
| Final review | [Final review](skills/before-release/references/repository.md#final-review) | Check clean-clone evidence, confirm scope and rescan after changes. |

## Update checks

- Compare both upstream scripts, the workflow and each guide with the pinned revision. Record intentional differences here and update both notices.
- Run the [test suite](CONTRIBUTING.md). Check [readiness fixtures](tests/test_readiness.py) for alternate filenames and tags, and [audit fixtures](tests/test_audit.py) for SSH suffixes, templates and staged deletions.
- Keep template exclusions narrow. Unlike the upstream broad exclusion, an SSH key named like a sample still warrants review. Never skip scanning the bytes of a template.
- Keep the [entry point](skills/before-release/SKILL.md) usable on its own for scope, sequence and decisions. Keep specialist detail in the guides and helpers standard-library only.

## Try the workflow

Generate the [synthetic inputs](evals/fixtures.py) in a fresh temporary directory.

```sh
python3 -I -B evals/fixtures.py
```

1. Open [the cases](evals/evals.json). Start a fresh session per case with the selected Skill and only the listed inputs under the printed directory. Keep each repository's hidden Git directory. Use the prompt verbatim. Withhold expected outputs and assertions from the reviewer.
2. Run locally with no publication, network calls, mounting or execution of target content. Compare cases 6–8 using the same Swift source with different deliverables and requirements. Unit tests validate fixture evidence. They do not score assistant behavior.
3. Record pass or fail per assertion, keeping reports private and redacted. For comparisons hold model, tools, prompt and inputs fixed. Repeat with no Skill and with the pinned upstream Skill. Compare missed findings, false alarms, unnecessary actions and incomplete coverage. Do not infer overall superiority from a single run.

For repeat runs generate fresh inputs. No real credentials, client data or application binaries are needed.
