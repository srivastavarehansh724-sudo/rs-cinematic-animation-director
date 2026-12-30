# Install

## Claude Code

```bash
git clone <YOUR-GITHUB-REPO-URL> rs-cinematic-animation-director
mkdir -p ~/.claude/skills
cp -r rs-cinematic-animation-director/skills/rs-cinematic-animation-director ~/.claude/skills/
```

Restart or reload Claude Code if needed, then ask it to use `rs-cinematic-animation-director`.

## Claude with GitHub link

Send the repository link plus the prompt in `CLAUDE-LINK-PROMPT.md`. Claude should read `CLAUDE.md`, then the main `SKILL.md` and references in order.

## Other agents

Point the agent to `AGENTS.md`. The skill folder is self-contained under `skills/rs-cinematic-animation-director/`.

## Scripts

Python 3.10+ recommended. `qc_media.py` uses `ffprobe`/`ffmpeg` if available and reports gracefully if missing.

```bash
python3 scripts/validate_skill.py
python3 scripts/shot_plan.py --duration 75 --clip-seconds 5
python3 scripts/qc_media.py path/to/final.mp4
```
