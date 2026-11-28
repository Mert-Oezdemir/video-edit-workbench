# Three.js and animated infographic development ideas

Date: 2026-11-28 · Status: proposal/backlog; not a claim of working features or test results.

[Turkish version](threejs-ve-infografik-gelistirme-fikirleri.md)

## Why?

The two reviewed social media posts suggest integrating Three.js into video engines and presenting curiosity-provoking flowcharts with a single sentence. The second post is a humorous engagement hypothesis, not a verified description of the algorithm. The goal is understandable visual storytelling, not complexity; the goal is to provide a lighter path for suitable tasks, not remove Blender.

## Preserve the existing foundation

[SKILL.md](../SKILL.md), [style.md](style.md), and [creative-tools.md](creative-tools.md) already describe the GSAP/Three.js browser scene. Reuse [render.mjs](../scripts/render.mjs), [audit.mjs](../scripts/audit.mjs), and the program timeline. Keep the simple FFmpeg path as the default; use 3D only when it improves the explanation. Paid APIs, external uploads, and automatic publishing remain disabled by default.

## Proposed development sequence

1. **P0 — Validate the existing engine:** Inspect the current browser rendering commands and dependencies; produce a three-second local GSAP + Three.js scene. The same timecode should yield the same camera and object state; do not capture frames until shaders, fonts, and assets are ready. If WebGL is unavailable, provide a 2D version or an explicit error. Do not claim Blender or Three.js is faster without measuring the same resolution, FPS, scene, and device.
2. **P1 — Declarative scene contract:** Design a versioned scene manifest that does not replace the existing work/program.json: sceneId, renderer (html/three/diagram), startFrame, durationFrames, fps, width, height, seed, assets, fallback. Derive time from a single source (frame/fps); do not animate based on requestAnimationFrame deltas. Use only authorized local files and known templates; never treat LLM text as directly executable JS.
3. **P1 — Explanatory templates:** Exploded 3D part views, camera-driven layer reveals, decision trees, comparison cards, and timelines. Keep text in a readable HTML layer in 3D scenes; support Turkish characters, safe areas, captions, and a reduced-motion option.
4. **P2 — Flowboard / Remotion handoff:** Validate the [Flowboard Studio](https://github.com/Mert-Oezdemir/flowboard-studio) JSON schema and connections before adding it as SVG/PNG or an authorized HTML scene. Review the [Prompt Motion Studio](https://github.com/Mert-Oezdemir/prompt-motion-studio) MP4 output through the existing external_handoff approach. Align the timebases of separate render engines; do not automatically install external repositories.
5. **P2 — Performance and quality report:** Measure per-frame and total render time, memory, missing frames, font/asset errors, and output duration/FPS. Provide 2D/3D samples at 1080x1920 and 1920x1080; 4K is optional. Report GPU, browser, and version information. Preserve source media.

## Proposed acceptance criteria

- [ ] Verify a 90-frame / 30 fps / three-second sample with FFprobe.
- [ ] Document the visual difference tolerance when selected frames are rendered again; do not promise bit-level equality across GPUs.
- [ ] Font/asset errors or WebGL loss never silently produce black frames.
- [ ] No diagram overflow or face/caption overlap; review source links and visual rights.
- [ ] Regression tests for simple FFmpeg modes pass; no preview is published without human approval.

First implementation: P0 and a single 3D scene only. Decide whether to combine repositories or build a new video engine after this validation.
