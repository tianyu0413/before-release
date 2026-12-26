# 参与贡献 · Contributing

请说明实际发布场景、检查范围、预期和实际结果。只提交虚构的最小样本。涉及真实泄露时请先阅读[安全反馈说明](SECURITY.md)。

Describe the release scenario, scope, expected behavior and observed result. Use synthetic fixtures only. Report sensitive findings through the [security process](SECURITY.md).

```sh
python3 -I -B -m unittest discover -s tests
python3 -I skills/before-release/scripts/readiness.py --repo .
python3 -I skills/before-release/scripts/audit.py --artifact skills/before-release
```

- Keep the entry point short. Add specialized guidance to the relevant reference. Retain Python 3.9 compatibility and standard-library operation.
- Test failure, redaction and skipped-input behavior. Use temporary repositories. Never paste credentials, real transcripts or private file paths into reports.
- Keep both READMEs aligned. Maintain the [upstream attribution](NOTICE.md) in both the checkout and installed Skill. Contribute only material you can distribute under [CC BY-SA 4.0](LICENSE).
- For upstream updates, pin the source revision, review changes to each adapted section, retain notices and rerun tests. Do not reintroduce automatic organization selection or publication.

请保持入口简短，按需加载专项指南，验证异常情况和脱敏行为。同步中英文文档和两份署名声明。仅提交有权按 CC BY-SA 4.0 分发的内容。
