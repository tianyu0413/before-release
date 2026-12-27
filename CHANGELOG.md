# 更新日志 · Changelog

## 未发布 · Unreleased

- 按交付内容、维护方式和实际风险调整审查深度。保留 11 项仓库指标，区分可选工具、已有验证和必须通过的检查。
- 新增三组评估，覆盖个人源码开源、含私人路径的分发包和团队强制检查失败。

Reviews now account for deliverables, maintenance practices and risk. All eleven indicators remain available. Three new scenarios cover a solo source release, a private path in a download and a failed mandatory team check.

- 修复跨块 UTF-16 路径漏检，增加数据库连接串、认证头和常见媒体复核提示。
- 新增直接链接的语言指南、兼容性说明、安装迁移指南和[可复现的行为评估](UPSTREAM.md#try-the-workflow)。

Fixed UTF-16 boundary misses, expanded credential and media checks, and added direct language links, installation guidance and repeatable review scenarios.

- 主 Skill 按发布对象选择检查范围，明确区分仓库历史、当前源码与最终下载内容，并补充常见误判和风险判定规则。
- 修复 SSH 密钥备份和仅留在暂存区的文件名漏检。常见模板仅免除文件名告警，内容照常扫描。
- 补充许可证选择、六种语言的工程规范、历史数据核实、CI 和发布复核。新增[上游功能对照](UPSTREAM.md)。

The entry point now covers the review from scope selection to a decision for each deliverable. Expanded SSH and index-only filename checks. Template exceptions still require content scanning. Restored detailed licensing, engineering and final review guidance.

- 以 Trail of Bits 的 open-sourcing 0.1.2 为基础改编，采用 CC BY-SA 4.0，保留[上游署名和修改记录](NOTICE.md)。
- 新增 11 项仓库准备度指标、文档链接与版本检查，以及七种技术栈的按需指南。
- 保留本地隐私扫描和 macOS 分发检查，增加 AI 工作记录提示与可选 Gitleaks 脱敏检查。
- 移除组织自动识别和发布账号分配。审查默认只读。

Adapted open-sourcing 0.1.2 under CC BY-SA 4.0. Added repository indicators, local link and version checks, seven language guides, AI context hints and optional redacted Gitleaks results. Audits do not select a publishing identity or change remote settings.
