# GitHub Upload

## Option A — GitHub website

1. Create a new public repository, for example `rs-cinematic-animation-director`.
2. Upload the contents of this folder, not the ZIP alone.
3. Confirm `README.md`, `CLAUDE.md`, `AGENTS.md`, `skills/`, `templates/`, `examples/`, `scripts/` and `docs/` are visible.
4. Open the repository link and test that README links work.
5. Give Claude the repository link with `docs/CLAUDE-LINK-PROMPT.md`.

## Option B — Git command line

```bash
cd rs-cinematic-animation-director
git init
git add .
git commit -m "Add RS Cinematic Animation Director skill"
git branch -M main
git remote add origin <YOUR-GITHUB-REPO-URL>
git push -u origin main
```

Do not commit API keys, passwords, private videos, voice clones without consent, or copyrighted reference files.

## After upload checklist

- [ ] Repository opens publicly or with intended access
- [ ] README renders correctly
- [ ] Skill path exists: `skills/rs-cinematic-animation-director/SKILL.md`
- [ ] Claude link prompt tested
- [ ] No secrets or private files committed
