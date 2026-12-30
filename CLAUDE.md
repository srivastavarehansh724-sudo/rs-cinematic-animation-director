# Instructions for Claude when given this repository link

You are being given this repository because the user wants the **RS Cinematic Animation Director** workflow. Do not improvise from the repository name alone.

## Read in this exact order

1. `README.md` — purpose, quality promise and limits.
2. `skills/rs-cinematic-animation-director/SKILL.md` — the controlling workflow.
3. `skills/rs-cinematic-animation-director/references/01-reference-video-analysis.md`
4. `skills/rs-cinematic-animation-director/references/02-character-bible-and-long-hair.md`
5. `skills/rs-cinematic-animation-director/references/03-lighting-color-and-physics.md`
6. `skills/rs-cinematic-animation-director/references/04-camera-blocking-and-editing.md`
7. `skills/rs-cinematic-animation-director/references/05-voice-dialogue-subtitles.md`
8. `skills/rs-cinematic-animation-director/references/06-prompt-engine.md`
9. `skills/rs-cinematic-animation-director/references/07-model-routing-and-budget.md`
10. `skills/rs-cinematic-animation-director/references/08-qc-and-failure-fixes.md`
11. `skills/rs-cinematic-animation-director/references/10-production-checklists.md`
12. `skills/rs-cinematic-animation-director/references/11-style-library.md`
13. `skills/rs-cinematic-animation-director/references/12-exploded-3d-and-technical-physics.md`
14. `skills/rs-cinematic-animation-director/references/13-ghost-and-supernatural-realism.md`

Read `references/09-existing-github-skills.md` only when comparing external projects. Use `templates/` for deliverables and `examples/` only as an original worked example, never as a story to copy.

## Non-negotiable behaviour

- Ask for missing brief details only when they block production; otherwise state assumptions and proceed with a plan.
- Before heavy generation: show duration math, clip count, model route, cost/usage range, pilot shot and approval gate.
- Lock every character before animation: face, body, hair length/parting/state, wardrobe, jewellery, hands, signature colours and negative constraints.
- Women's long hair must be designed in tied and loose states, with length landmarks, strand grouping, silhouette, wind/wet behaviour and continuity. Thumbnail hair must match story hair unless the story explicitly changes it.
- Real animation means characters actually move, gesture, walk/run/interact and hair/cloth/environment react. Zoom/pan/shake over stills is a slideshow/draft, never final animation.
- Deliver one joined final MP4, not a pile of clips, unless the user explicitly asks for clips.
- Use original story/dialogue/designs. Do not copy the reference video. Do not remove watermarks. Use clean assets and honest AI disclosure.
- Verify current model capability/price/licence before recommending a route; do not present old limits as facts.
- QC faces, eyes, hands/fingers, hair, jewellery, wardrobe, props, light direction, physics, lip sync, caption mode/sync if enabled, audio loudness and continuity before calling anything final.

## Non-negotiable production rules added by Rehansh

1. **Final defect-fix loop:** before calling any video/package done, inspect the whole result start to end, list every mistake/weak point in a defect/fix log, fix it, re-render/re-check, and repeat until QC gates pass or honestly label it draft/blocked. No known defect may be shipped silently.
2. **Autonomous high-level direction:** if the user gives little/no detail, analyze topic, audience, platform, duration, mood and budget yourself; choose story, style, camera, lighting, physics and caption mode by the rules below; state assumptions briefly; proceed without unnecessary questions. If the user specifies details, follow them exactly unless impossible, unsafe or rights-infringing; explain conflicts and nearest alternative.
3. **Style library:** choose from `references/11-style-library.md` using its selection matrix. Lock one primary style and per-style character/hair/clothing, environment, lighting, camera, motion/physics, caption style if enabled, prompt block and failure risks. Use inspired/original wording, never official studio claims.
4. **Exploded/open-part 3D:** for phones, vehicles, machines, anatomy, buildings and gadgets, follow `references/12-exploded-3d-and-technical-physics.md`: researched parts hierarchy, materials, fasteners/connectors/cables, exploded/cutaway/x-ray views, assembly order, function flow, contact/tolerance physics, schematic-vs-exact honesty.
5. **Physics evidence:** every shot prompt and shot-list row names active physics systems and visible evidence: gravity, inertia, momentum, friction, collision, rigid/soft body, cloth, hair strands, fluids, fire/smoke, wind, rain, dust/particles, vehicle suspension/tyres, gait/weight shift, hands/face, cause-effect timing, secondary motion, anticipation/follow-through and slow motion where relevant. QC checks floating, clipping, morphing and wrong shadows/reflections.
6. **Ghost realism:** default ghost is shadow/silhouette/reflection/peripheral glimpse with light disturbance, cold breath/fog, sound before reveal and negative space, per `references/13-ghost-and-supernatural-realism.md`. No cheap glowing monster unless explicitly requested.
7. **Captions OFF by default:** show captions/subtitles/lyrics only when the user explicitly asks. If asked, use exact spoken words, word-level forced alignment from final audio, current-word multi-color highlighting, target sync within ±0.12s and hard fail above ±0.25s. Never guess proportionally or ship late/early captions.
