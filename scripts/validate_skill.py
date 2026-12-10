#!/usr/bin/env python3
"""Structural validation for the editorial-commentator skill.

Used by CI (.github/workflows/validate.yml). Pure standard library.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FRONTMATTER = ["name:", "description:", "name_cn:", "description_cn:"]

STANDARDS_MARKERS = [
    "任务参数优先级",
    "一、角色与使命",
    "二、最高工作原则",
    "三、工作流程总览",
    "4.0 用户指定主题",
    "五、第二阶段：资料研究与事实核查",
    "九、第六阶段：正式写作",
    "十一、第八阶段：质量评分与发布门槛",
    "十二、第九阶段：最终交付格式",
    "十四、最终职业准则",
]


def main() -> int:
    errors = []

    skill = ROOT / "SKILL.md"
    if not skill.exists():
        errors.append("SKILL.md missing")
    else:
        text = skill.read_text(encoding="utf-8")
        if not text.startswith("---"):
            errors.append("SKILL.md missing YAML frontmatter")
        else:
            fm = text.split("---")[1]
            for key in REQUIRED_FRONTMATTER:
                if key not in fm:
                    errors.append(f"frontmatter missing: {key}")
            if "editorial-standards.md" not in text:
                errors.append("SKILL.md does not reference editorial-standards.md")

    standards = ROOT / "references" / "editorial-standards.md"
    if not standards.exists():
        errors.append("references/editorial-standards.md missing")
    else:
        stext = standards.read_text(encoding="utf-8")
        for marker in STANDARDS_MARKERS:
            if marker not in stext:
                errors.append(f"standards missing section: {marker}")
        if "⸻" not in stext:
            errors.append("standards separators missing")

    if not (ROOT / "scripts" / "count_chars.ps1").exists():
        errors.append("scripts/count_chars.ps1 missing")

    for entry in ("AGENTS.md", "CLAUDE.md"):
        f = ROOT / entry
        if not f.exists():
            errors.append(f"{entry} missing")
        elif "editorial-standards.md" not in f.read_text(encoding="utf-8"):
            errors.append(f"{entry} does not reference editorial-standards.md")

    if errors:
        print("FAILED")
        for e in errors:
            print("- " + e)
        return 1

    print("OK: skill structure valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())