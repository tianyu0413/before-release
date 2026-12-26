# Before Release

[English](README.en.md)

**开源前查仓库，发版前查安装包。** 一个跨项目使用的 Codex Skill，默认只读、在本地运行。

在 Codex 中输入 `$before-release`，告诉它这次准备公开什么。只检查安装包时，不需要检查整个仓库。

| 你可以这样问 | 重点检查 |
| --- | --- |
| 这个仓库可以公开了吗？ | 历史提交、凭据、AI 工作记录、许可证、文档与测试 |
| 这个 GitHub Release 还缺什么？ | 标签、版本、附件、校验值、推送保护和未处理的告警 |
| 这个 DMG 里有我的信息吗？ | 实际打包内容、本机路径、签名、公证和更新配置 |

脚本负责本地扫描，助手根据任务复核上下文和发布证据。访问不到的远端设置会列为未验证。检查不会自动创建标签、推送代码或发布应用。

改编自 Evan Sultanik 和 Trail of Bits 的 [open-sourcing 0.1.2](NOTICE.md)。本项目采用 [CC BY-SA 4.0](LICENSE)，保留上游的开源检查流程，增加安装包隐私扫描，移除自动组织识别。

## 安装、更新与卸载

扫描脚本使用 Python 3.9+ 标准库。检查仓库还需要 Git，挂载 DMG 需要 macOS。

解压源码或克隆仓库，进入包含 `skills/` 的根目录。以下命令安装到 [Codex 用户级目录](https://developers.openai.com/codex/skills/) `~/.agents/skills`。若已安装在 `$CODEX_HOME/skills`（默认 `~/.codex/skills`），请沿用已有副本或先卸载，避免重复安装。

```sh
skills_dir="$HOME/.agents/skills"
legacy="${CODEX_HOME:-$HOME/.codex}/skills"
if [ -e "$legacy/before-release" ] || [ -e "$skills_dir/before-release" ]; then
  echo "Before Release is already installed."
else
  mkdir -p "$skills_dir" && cp -R skills/before-release "$skills_dir/"
fi
```

在新的 Codex 会话中输入 `$before-release 检查当前仓库是否适合开源`。

**卸载**时把已安装的目录移到临时备份目录，命令会打印备份位置。需要保留个人修改时，请先另行保存。**更新**时先卸载，再从新版本的源码根目录执行安装命令。

```sh
installed="$HOME/.agents/skills/before-release"
test -d "$installed" || installed="${CODEX_HOME:-$HOME/.codex}/skills/before-release"
test -d "$installed" && backup=$(mktemp -d) && mv "$installed" "$backup/" && echo "$backup"
```

## 在终端独立运行

```sh
audit=skills/before-release/scripts/audit.py
python3 -I "$audit" --repo .
python3 -I skills/before-release/scripts/readiness.py --repo .
python3 -I "$audit" --artifact /path/to/Product.app
python3 -I "$audit" --artifact /path/to/Product.zip
python3 -I "$audit" --artifact /path/to/Product.dmg --mount-dmg
```

### 看懂检查结果

- **隐私**　`audit.py` 检查 Git 历史、暂存区、未忽略的工作文件或指定附件。可选加上 `--gitleaks /absolute/path/to/gitleaks`，只使用仓库外可信的 Gitleaks v8。不会自动安装，报告仅记录是否运行和是否告警。
- **开源准备**　`readiness.py` 检查 README、许可、贡献、安全政策、行为准则、忽略规则、编辑器配置、CI、依赖更新、测试和版本标签。另查更新日志、版本、本地链接和多余产物。区分 Git 索引与未跟踪文件，报告的内容以索引为准。缺少可选项不会阻断发布，退出码 2 表示检查不完整。
- **按需检查**　支持 Python、JavaScript / TypeScript、Go、Rust、C/C++、Ruby、Swift。只审查安装包时可跳过仓库规范。
- **检测边界**　内置规则可提示常见带密码的数据库连接串、Bearer 值和 Basic 认证头。Gitleaks 选项只检查 Git 历史。图片、视频及 PDF 仍需人工检查可见内容，脚本不会执行 OCR。

以下退出码适用于 `audit.py`。

JSON 中的 `summary.matches` 是规则命中次数，`summary.gaps` 是自动检查缺口数。同一内容在历史和工作区中可能重复命中。默认不输出匹配原文，文件名以摘要代替。仅在本地确认文件名安全后使用 `--show-paths`。

| 退出码 | 含义 |
| --- | --- |
| 0 | 未命中内置规则，仍需核对发布范围 |
| 1 | 有匹配项，需判断是否真实泄露 |
| 2 | 检查不完整，可能同时存在匹配项 |

## 脱敏报告示例

以下为虚构示例，展示助手如何汇总检查结果。

> **结论**　暂缓发布
>
> **范围**　检查 12 次提交和一个 ZIP，Gitleaks 已运行。
>
> **发现**　已删除的归档中有一处个人邮箱。先确认是否允许公开，并复查包含它的历史版本。
>
> **未验证**　有一张截图尚未人工检查，不能判断是否含私人消息。

## 谁负责哪些检查

| 执行者 | 检查范围 |
| --- | --- |
| 本地脚本 | Git 历史及暂存区、工作文件、常见路径与凭据、ZIP 和可信的单卷 DMG。检查关键文档是否已进入 Git 索引。 |
| 助手和维护者 | 结合上下文判断命中项，复核截图、私人业务信息、许可证、文档和实际分发清单。 |
| 独立工具 | Gitleaks 补充凭据检测。GitHub 设置、Apple 签名和公证需要单独核验。 |

脚本不主动上传内容。助手可能接收对话和工具输出，切勿分享未脱敏报告。未请求的外部检查须单独列出。详见[能力边界](skills/before-release/references/coverage.md)、[开源清单](skills/before-release/references/repository.md)和 [macOS 核验](skills/before-release/references/macos.md)。

## 开发与反馈

运行 `python3 -I -B -m unittest discover -s tests`。提交修复时请附上虚构数据构造的最小回归测试，说明测试环境与结果。敏感问题请按[安全反馈指南](SECURITY.md)私下报告。项目采用 [CC BY-SA 4.0](LICENSE)。

[贡献指南](CONTRIBUTING.md) · [更新日志](CHANGELOG.md) · [上游与改动](NOTICE.md) · [上游功能对照](UPSTREAM.md)

## 设计参考

[open-sourcing](https://github.com/trailofbits/skills/tree/main/plugins/open-sourcing) · [pii-check](https://github.com/clewisdev/skills/tree/main/pii-check) · [secret-scanning](https://skills.sh/github/awesome-copilot/secret-scanning) · [github-release](https://github.com/jezweb/claude-skills/tree/main/plugins/dev-tools/skills/github-release) · [macos-release](https://github.com/fayazara/macos-app-skills/tree/main/release)
