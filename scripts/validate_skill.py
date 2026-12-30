#!/usr/bin/env python3
"""Validate RS Cinematic Animation Director repository structure and links."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/rs-cinematic-animation-director/SKILL.md"
REQUIRED = [
    "README.md", "CLAUDE.md", "AGENTS.md", "LICENSE", "CHANGELOG.md", ".gitignore",
    ".claude-plugin/marketplace.json",
    "skills/rs-cinematic-animation-director/SKILL.md",
    "skills/rs-cinematic-animation-director/references/01-reference-video-analysis.md",
    "skills/rs-cinematic-animation-director/references/02-character-bible-and-long-hair.md",
    "skills/rs-cinematic-animation-director/references/03-lighting-color-and-physics.md",
    "skills/rs-cinematic-animation-director/references/04-camera-blocking-and-editing.md",
    "skills/rs-cinematic-animation-director/references/05-voice-dialogue-subtitles.md",
    "skills/rs-cinematic-animation-director/references/06-prompt-engine.md",
    "skills/rs-cinematic-animation-director/references/07-model-routing-and-budget.md",
    "skills/rs-cinematic-animation-director/references/08-qc-and-failure-fixes.md",
    "skills/rs-cinematic-animation-director/references/09-existing-github-skills.md",
    "skills/rs-cinematic-animation-director/references/10-production-checklists.md",
    "skills/rs-cinematic-animation-director/references/11-style-library.md",
    "skills/rs-cinematic-animation-director/references/12-exploded-3d-and-technical-physics.md",
    "skills/rs-cinematic-animation-director/references/13-ghost-and-supernatural-realism.md",
    "templates/project-brief.md", "templates/character-sheet.md",
    "templates/environment-prop-bible.md", "templates/shot-list.csv",
    "templates/shot-list.json", "templates/prompt-pack.md",
    "templates/continuity-ledger.md", "templates/qc-report.md",
    "templates/style-selection.md", "templates/exploded-view-parts.md",
    "templates/caption-plan.md", "templates/defect-fix-log.md",
    "templates/autonomous-assumptions.md",
    "examples/original-75s-hindi-suspense-scene.md", "examples/sample-project.json",
    "scripts/validate_skill.py", "scripts/shot_plan.py", "scripts/qc_media.py",
    "docs/INSTALL.md", "docs/CLAUDE-LINK-PROMPT.md", "docs/GITHUB-UPLOAD.md",
]

def main() -> int:
    errors = []
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            errors.append(f"Missing required file: {rel}")
    if SKILL.is_file():
        text = SKILL.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            errors.append("SKILL.md missing YAML frontmatter")
        else:
            fm = m.group(1)
            name = re.search(r"^name:\s*(.+)$", fm, re.M)
            desc = re.search(r"^description:\s*(.+)$", fm, re.M)
            if not name or name.group(1).strip() != "rs-cinematic-animation-director":
                errors.append("SKILL.md name must be rs-cinematic-animation-director")
            if not desc:
                errors.append("SKILL.md description missing")
            elif len(desc.group(1).strip()) > 1024:
                errors.append(f"SKILL.md description too long: {len(desc.group(1).strip())} > 1024")
    link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8", errors="ignore")
        for target in link_re.findall(text):
            target = target.strip().strip("<>")
            if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            clean = target.split("#", 1)[0]
            if clean and not (md.parent / clean).resolve().exists():
                errors.append(f"Broken link in {md.relative_to(ROOT)}: {target}")
    if errors:
        print("VALIDATION FAILED")
        for e in errors:
            print("-", e)
        return 1
    print(f"VALIDATION PASSED: {len(REQUIRED)} required files, frontmatter and internal links OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())
