# 安全反馈 · Security

## 私下报告

如果扫描器漏掉真实敏感信息、报告泄露原文，或审查过程意外修改文件、发起网络访问，请先停止发布。真实凭据如已暴露，应先撤销或轮换。

项目公开后，请优先使用仓库 **Security → Report a vulnerability** 私下报告。该入口尚未启用时，请通过已有的私密渠道联系维护者。没有可用渠道时，请只在本地保留复现材料，不要在公开 Issue 中描述敏感细节。

请使用虚构数据说明系统、Python 和 Git 版本、提交号、最小复现步骤、预期和实际结果。不要发送真实凭据、客户记录、用户目录、未脱敏报告或安装包。回归测试同样只接受合成样本。

## Private reports

Pause publication if a scan misses sensitive data, prints private values, modifies files or initiates unexpected network activity. Revoke or rotate exposed credentials first.

Once the repository is public, use **Security → Report a vulnerability** if enabled. Otherwise use an established private channel with the maintainer. If neither is available, keep the reproducer local. Do not post sensitive details in a public issue.

Use fictional data and include the OS, Python and Git versions, revision, minimal steps, expected behavior and observed results. Omit live secrets, customer data, home paths, raw reports and private binaries. Use synthetic inputs for regression tests.
