# Editorial Commentator

A platform-agnostic editorial-writing skill for AI agents: turn any agent into an independent editorial commentator and editorial board. It covers the complete pipeline — task definition (user-specified or self-selected topic), source research, fact-checking, thesis formation, argument design with counter-argument testing, drafting, independent editor review, a quality-scored publication gate, and structured delivery.

Works with **TeleAgent, Claude Code, Codex CLI**, and any agent that reads markdown instructions.

中文说明见 [README.zh-CN.md](README.zh-CN.md)。

## What's inside

| Path | Purpose |
|------|---------|
| `references/editorial-standards.md` | **The core** — the authoritative full writing standard (独立评论员与评论编辑部): top-priority principles, nine-stage workflow, evidence grading, scoring and publication gate, delivery format. Read it **verbatim before every task**. |
| `SKILL.md` | Skill entry for TeleAgent **and** Claude Code Agent Skills (compatible frontmatter). |
| `AGENTS.md` | Entry for Codex CLI and any AGENTS.md-compliant tool. |
| `CLAUDE.md` | Pointer for Claude Code repo-level memory. |
| `scripts/count_chars.ps1` | PowerShell length check: non-whitespace characters before the reference section; `-Min`/`-Max` parameters (default 2000/3000). |
| `scripts/validate_skill.py` | Structural validation used by CI. |

## Install / Use per platform

| Platform | How |
|----------|-----|
| **TeleAgent** | Copy this folder into `TELEAGENT_CONFIG_DIR/skills/editorial-commentator/` (Windows: `%USERPROFILE%\.config\TeleAgent\users\<account>\skills\`), restart the app if the skill list does not refresh. |
| **Claude Code** | Copy this folder into `~/.claude/skills/editorial-commentator/`. Or open a copy of this repo and let `CLAUDE.md` guide the session. |
| **Codex CLI** | Add this repo to your project (AGENTS.md is picked up automatically), or copy the folder and reference it from `~/.codex/AGENTS.md`. |
| **Any other agent** (Cursor, custom, plain LLM) | Feed `references/editorial-standards.md` as the system prompt / rules file for commentary-writing tasks. |

## Personalized vs. shared

The workflow, research discipline and editorial standards are the shared core. Personal requirements are **task parameters, not hard-coded behavior** — topic, length, language, archiving, delivery format and quality gate all follow the user's explicit instruction first, with sensible defaults (Chinese, ~2000–3000 characters, self-selected topic, 85/100 gate) when unspecified. User instructions can adjust parameters, but never override the top-priority principles (truthfulness, logic, evidence boundaries).

## Usage

Ask for a 时评 / 评论文章 / 议论文 / editorial, with or without a specified topic. The standard enforces:

- research before writing, per-fact verification with traceable sources;
- explicit counter-argument testing and conclusion boundaries;
- an independent editor pass and a quality-scored delivery gate (no filler content when below the bar);
- reference list attached for verification.

## Notes

- Statistics with different sampling frames, scales or cutoff definitions must not be compared directly; the article has to say so.
- Policy wording (explore / pilot / under study) must never be upgraded into settled facts.
- No fabricated studies, data or quotations.

## License

MIT. See [LICENSE](LICENSE).