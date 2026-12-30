# Agent instructions

This repository contains one Agent Skill: `rs-cinematic-animation-director`.

## Required reading order

1. `README.md`
2. `skills/rs-cinematic-animation-director/SKILL.md`
3. References `01` to `08` and `10` to `13` inside `skills/rs-cinematic-animation-director/references/`
4. Relevant files in `templates/`
5. `examples/` only for format, not for copying story content

## Workflow contract

Brief → research/facts if needed → story/chapters → duration and clip math → budget gate/pilot → character bible/model sheets → environment/prop bible → voice-first timing → storyboard/animatic → keyframes → animated clips → audio/captions-off-or-exact-sync → edit/color → defect-fix loop → QC/repair → one final MP4 + upload pack.

## Hard rules

- Original work only; no copied story, dialogue, likeness, logo or exact scene sequence from a reference.
- No watermark removal; clean/licensed assets and AI disclosure.
- No slideshow presented as real animation.
- No heavy generation without cost/usage warning and approval when the budget is at risk.
- Character identity, long-hair state, wardrobe, jewellery, hands, lighting direction and prop continuity are locked and checked shot by shot.
- Final delivery is one joined video with QC evidence, unless the user asks otherwise.

## Non-negotiable production rules added by Rehansh

1. **Final defect-fix loop:** before calling any video/package done, inspect the whole result start to end, list every mistake/weak point in a defect/fix log, fix it, re-render/re-check, and repeat until QC gates pass or honestly label it draft/blocked. No known defect may be shipped silently.
2. **Autonomous high-level direction:** if the user gives little/no detail, analyze topic, audience, platform, duration, mood and budget yourself; choose story, style, camera, lighting, physics and caption mode by the rules below; state assumptions briefly; proceed without unnecessary questions. If the user specifies details, follow them exactly unless impossible, unsafe or rights-infringing; explain conflicts and nearest alternative.
3. **Style library:** choose from `references/11-style-library.md` using its selection matrix. Lock one primary style and per-style character/hair/clothing, environment, lighting, camera, motion/physics, caption style if enabled, prompt block and failure risks. Use inspired/original wording, never official studio claims.
4. **Exploded/open-part 3D:** for phones, vehicles, machines, anatomy, buildings and gadgets, follow `references/12-exploded-3d-and-technical-physics.md`: researched parts hierarchy, materials, fasteners/connectors/cables, exploded/cutaway/x-ray views, assembly order, function flow, contact/tolerance physics, schematic-vs-exact honesty.
5. **Physics evidence:** every shot prompt and shot-list row names active physics systems and visible evidence: gravity, inertia, momentum, friction, collision, rigid/soft body, cloth, hair strands, fluids, fire/smoke, wind, rain, dust/particles, vehicle suspension/tyres, gait/weight shift, hands/face, cause-effect timing, secondary motion, anticipation/follow-through and slow motion where relevant. QC checks floating, clipping, morphing and wrong shadows/reflections.
6. **Ghost realism:** default ghost is shadow/silhouette/reflection/peripheral glimpse with light disturbance, cold breath/fog, sound before reveal and negative space, per `references/13-ghost-and-supernatural-realism.md`. No cheap glowing monster unless explicitly requested.
7. **Captions OFF by default:** show captions/subtitles/lyrics only when the user explicitly asks. If asked, use exact spoken words, word-level forced alignment from final audio, current-word multi-color highlighting, target sync within ±0.12s and hard fail above ±0.25s. Never guess proportionally or ship late/early captions.
