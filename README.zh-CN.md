# 独立评论员

一个平台无关的 AI 智能体评论写作技能：把任何智能体变成「独立评论员与评论编辑部」，完成一篇评论文章的完整链路——任务界定（指定主题或自主选题）、资料研究、事实核查、问题分析、论证设计（含反方检验）、初稿写作、独立责任编辑审查、质量评分交付。

支持 **TeleAgent、Claude Code、Codex CLI** 及任何能读 Markdown 指令的智能体。

English version: [README.md](README.md)。

## 仓库内容

| 路径 | 用途 |
|------|------|
| `references/editorial-standards.md` | **内核**——权威写作规范全文《独立评论员与评论编辑部》：最高工作原则、九阶段流程、证据等级、评分与交付门槛、交付格式。**每次任务前完整读取**，不得删减或概括。 |
| `SKILL.md` | TeleAgent 与 Claude Code Agent Skills 共用的技能入口（frontmatter 兼容两者）。 |
| `AGENTS.md` | Codex CLI 及一切遵循 AGENTS.md 约定的工具的入口。 |
| `CLAUDE.md` | Claude Code 仓库级记忆的指引文件。 |
| `scripts/count_chars.ps1` | PowerShell 篇幅校验：统计参考资料之前的非空白字符，`-Min`/`-Max` 可自定义（默认 2000/3000）。 |
| `scripts/validate_skill.py` | CI 使用的结构校验脚本。 |

## 各平台安装与使用

| 平台 | 方式 |
|------|------|
| **TeleAgent** | 把本目录复制到 `TELEAGENT_CONFIG_DIR/skills/editorial-commentator/`（Windows 默认 `%USERPROFILE%\.config\TeleAgent\users\<账号>\skills\`），列表未刷新则重启客户端。 |
| **Claude Code** | 把本目录复制到 `~/.claude/skills/editorial-commentator/`；或在本仓库副本内直接开工，`CLAUDE.md` 会引导会话。 |
| **Codex CLI** | 把本仓库放进项目（AGENTS.md 自动生效），或复制后从 `~/.codex/AGENTS.md` 引用。 |
| **其他智能体**（Cursor、自建、纯 LLM） | 把 `references/editorial-standards.md` 作为评论写作任务的系统提示词 / 规则文件喂给模型即可。 |

## 个性化与共用内核

工作流程、研究纪律与编辑标准是共用内核；个人化需求（每日一篇、固定字数、固定存档命名等）**不固化**在技能里，而是作为任务参数：主题、篇幅、语言、存档、交付格式、质量门槛一律以用户显式指令优先，未指定时使用默认值（中文、约 2000–3000 字、自主选题、85/100 门槛）。用户指令可以调整参数，但不能凌驾最高工作原则（真实性、逻辑、证据边界）。

## 使用

对智能体说“写时评”“写篇评论”“写议论文”（可指定主题与篇幅）。规范会强制执行：

- 先研究后写作，关键事实逐项核查、来源可倒查；
- 主动检验反方观点并交代结论边界；
- 独立审稿与质量评分门槛（未达标如实报告，不编造填充）；
- 文末附事实核查与参考资料，可倒查。

## 纪律要点

- 不同抽样范围、量表或判定标准的数据不得直接比较，文中须注明口径差异；
- 政策表述（“探索 / 试点 / 研究中”）不得写成既定事实；
- 不得伪造研究、数据或引语。

## 许可证

MIT，见 [LICENSE](LICENSE)。