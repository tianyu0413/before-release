# 参与贡献 · Contributing

请说明实际发布场景、检查范围、预期和实际结果。只提交虚构的最小样本。涉及真实泄露时请先阅读[安全反馈说明](SECURITY.md)。

Describe the release scenario, scope, expected behavior and observed result. Use synthetic fixtures only. Report sensitive findings through the [security process](SECURITY.md).

```sh
python3 -I -B -m unittest discover -s tests
python3 -I skills/before-release/scripts/readiness.py --repo .
python3 -I skills/before-release/scripts/audit.py --artifact skills/before-release
```

- Keep the review sequence and decision rules in the entry point. Put specialized guidance in the relevant reference. Try the [review scenarios](UPSTREAM.md#try-the-workflow) after workflow changes. The [scenario definitions](evals/evals.json) include prompts and separate grading criteria. Retain Python 3.9 compatibility and standard-library operation.
- Test failure, redaction and skipped-input behavior. Use temporary repositories. Never paste credentials, real transcripts or private file paths into reports.
- Keep both READMEs aligned. Maintain the [upstream attribution](NOTICE.md) in both the checkout and installed Skill. Contribute only material you can distribute under [CC BY-SA 4.0](LICENSE).
- For upstream updates, pin the source revision, review each row of the [coverage map](UPSTREAM.md), retain notices and rerun tests. Do not reintroduce automatic organization selection or publication.

请在主文件中保留完整审查流程与判断标准，按需加载专项指南。修改流程后请用[典型场景](UPSTREAM.md#try-the-workflow)验证实际表现，[评估用例](evals/evals.json)包含提示语和单独的评分依据。请同时检查异常情况和脱敏行为。同步中英文文档和两份署名声明。仅提交有权按 CC BY-SA 4.0 分发的内容。
