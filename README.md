# RS Cinematic Animation Director

**Hindi/Hinglish:** Ye ek original Claude/Agent Skill hai jo ek idea, kahani, gaana ya script ko ek hi final animated video me badalne ka poora director system deta hai. Iska focus hai: locked character design, auraton ke lambe baalon ki sahi detailing, expressive chehre, cinematic light, believable physics, real character movement, saaf Hindi dialogue, captions sirf jab user explicitly bole tab exact-sync multi-color, aur strict defect-fix QC. Ye sirf zoom-pan slideshow ko animation nahi maanta.

**English summary:** RS Cinematic Animation Director is a model-agnostic production skill for original animated stories, suspense films, music videos, documentaries and shorts. It turns a brief into a character bible, environment bible, storyboard, voice-timed shot list, keyframes, animated clips, sound design, edit, QC and one final joined MP4.

## Quality promise — and honest limits

This system is designed to match or exceed the observable readability of simplified 3D Hindi suspense animation while fixing common weaknesses: drifting faces, fused fingers, floating jewellery, stretched arms, thumbnail/story hair mismatch, approximate lip sync, flat lighting and missing cloth/hair physics.

It does **not** promise that every AI model can render every shot perfectly, that a long film is free, or that one prompt can create a finished 15-minute film. Before heavy generation, the agent must calculate clip count, estimate cost/usage as a range, make a pilot when risk is high, and get approval when the budget could be consumed.

## What it produces

1. Project brief and audience promise
2. Story structure with chapters/hooks/cliffhangers
3. Character bible and model-sheet prompts
4. Long-hair design states: tied, loose, wet, windy, sleeping, action
5. Environment, vehicle and prop bible
6. Voice-first timing and dialogue script
7. Storyboard/animatic and shot list CSV/JSON
8. Keyframe prompts and image-to-video prompts
9. Lighting, colour and physics plan for every shot
10. Music, ambience, Foley, loudness plan; captions OFF by default, exact-sync only if explicitly requested
11. Style-library selection, exploded-view technical plan and ghost-reveal plan when relevant
12. Edit/color/QC report, defect/fix log and repair loop
13. One final joined MP4 plus thumbnail/title/description/tags pack

## Install / use with Claude

### Claude Code

```bash
git clone <YOUR-GITHUB-REPO-URL> rs-cinematic-animation-director
mkdir -p ~/.claude/skills
cp -r rs-cinematic-animation-director/skills/rs-cinematic-animation-director ~/.claude/skills/
```

Then ask:

```text
Use the rs-cinematic-animation-director skill. Read its SKILL.md first, then the references it points to. Make a production plan for my Hindi animated suspense story. Do not start heavy video generation until you show duration/clip math, budget risk and a pilot plan.
```

### Claude with only a GitHub link

Give Claude the repository link and the copy-paste prompt in [docs/CLAUDE-LINK-PROMPT.md](docs/CLAUDE-LINK-PROMPT.md). The root [CLAUDE.md](CLAUDE.md) tells the agent exactly which files to read first.

### Other agents

Read [AGENTS.md](AGENTS.md), then [skills/rs-cinematic-animation-director/SKILL.md](skills/rs-cinematic-animation-director/SKILL.md).

## Repository structure

```text
rs-cinematic-animation-director/
├── README.md
├── CLAUDE.md
├── AGENTS.md
├── skills/rs-cinematic-animation-director/
│   ├── SKILL.md
│   └── references/01...13
├── templates/
├── examples/
├── scripts/
└── docs/
```

## Start here

- Main skill: [skills/rs-cinematic-animation-director/SKILL.md](skills/rs-cinematic-animation-director/SKILL.md)
- Reference analysis: [skills/rs-cinematic-animation-director/references/01-reference-video-analysis.md](skills/rs-cinematic-animation-director/references/01-reference-video-analysis.md)
- Character + long hair: [skills/rs-cinematic-animation-director/references/02-character-bible-and-long-hair.md](skills/rs-cinematic-animation-director/references/02-character-bible-and-long-hair.md)
- Lighting + physics: [skills/rs-cinematic-animation-director/references/03-lighting-color-and-physics.md](skills/rs-cinematic-animation-director/references/03-lighting-color-and-physics.md)
- Style library: [skills/rs-cinematic-animation-director/references/11-style-library.md](skills/rs-cinematic-animation-director/references/11-style-library.md)
- Exploded 3D: [skills/rs-cinematic-animation-director/references/12-exploded-3d-and-technical-physics.md](skills/rs-cinematic-animation-director/references/12-exploded-3d-and-technical-physics.md)
- Ghost realism: [skills/rs-cinematic-animation-director/references/13-ghost-and-supernatural-realism.md](skills/rs-cinematic-animation-director/references/13-ghost-and-supernatural-realism.md)
- Install: [docs/INSTALL.md](docs/INSTALL.md)
- GitHub upload: [docs/GITHUB-UPLOAD.md](docs/GITHUB-UPLOAD.md)

## Originality and safety rules

- Create original stories, characters, dialogue and designs.
- Do not copy a reference video's plot, dialogue, character likeness, logo, thumbnail or exact scene sequence.
- Use clean, licensed or officially watermark-free assets. Do not remove watermarks.
- Disclose AI-generated/altered content where platform rules require it.
- Verify current model capabilities, prices, licences and platform policies before production; model features change quickly.

## Licence

MIT. See [LICENSE](LICENSE).

## Rehansh rules — final quality contract

- **Self-review/fix loop:** inspect the whole result, list every defect, fix, re-render/re-check, repeat until QC passes or label draft/blocked. No known defect ships silently.
- **Autonomous direction:** with little/no detail, the agent analyzes and chooses the best high-level story/style/camera/lighting/physics itself, states assumptions briefly and proceeds. User-specified details are followed exactly unless impossible/unsafe.
- **Styles:** Ghibli-inspired hand-painted, paper-cut, origami, claymation, stop-motion, anime, ligne claire, comic/manga, watercolor, oil painting, low-poly/stylized/realistic 3D, photoreal, miniature, pixel art, cyberpunk, VHS, Indian miniature/folk, shadow puppet, silhouette, documentary infographic and product exploded-view — see the style library.
- **Exploded 3D:** accurate parts, hierarchy, fasteners/cables, cutaway/x-ray, assembly/disassembly, function flow and technical physics; schematic vs exact must be honest.
- **Ghost:** realistic shadow/silhouette/reflection presence by default, not a cheap glowing monster.
- **Captions:** OFF by default. Only on explicit request: exact words, word-level alignment, current-word color highlight, ±0.12s target, >±0.25s hard fail, editable caption file plus burned-in only if requested.
