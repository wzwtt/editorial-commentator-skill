# Editorial Commentator

A TeleAgent skill that turns an agent into an independent editorial commentator and editorial board. It covers the complete pipeline: task definition (user-specified or self-selected topic), source research, fact-checking, thesis formation, argument design with counter-argument testing, drafting, independent editor review, a quality-scored publication gate, and structured delivery.

中文说明见 [README.zh-CN.md](README.zh-CN.md)。

## What's inside

| Path | Purpose |
|------|---------|
| `SKILL.md` | Trigger metadata, task-parameter table, and execution summary for the agent. |
| `references/editorial-standards.md` | The authoritative full writing standard (独立评论员与评论编辑部): top-priority principles, nine-stage workflow, evidence grading, scoring and publication gate, delivery format. The skill requires reading this file **verbatim before every run**. |
| `scripts/count_chars.ps1` | PowerShell length check: non-whitespace characters before the reference section; `-Min`/`-Max` parameters (default 2000/3000). |
| `scripts/validate_skill.py` | Structural validation used by CI. |

## Personalized vs. shared

The workflow, research discipline and editorial standards are the shared core. Personal requirements are **task parameters, not hard-coded behavior** — topic, length, language, archiving, delivery format and quality gate all follow the user's explicit instruction first, with sensible defaults (Chinese, ~2000–3000 characters, self-selected topic, 85/100 gate) when unspecified. User instructions can adjust parameters, but never override the top-priority principles (truthfulness, logic, evidence boundaries).

## Install

Copy this folder into your TeleAgent skills directory, e.g. on Windows:

```
%USERPROFILE%\.config\TeleAgent\users\<account>\skills\editorial-commentator\
```

or wherever `TELEAGENT_CONFIG_DIR/skills` points. Restart the desktop app if the skill list does not refresh.

## Usage

Ask for a 时评 / 评论文章 / 议论文 / editorial, with or without a specified topic, or run it as a scheduled task. The skill enforces:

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