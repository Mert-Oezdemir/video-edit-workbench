---
name: video-editing-addon
description: Optional Instagram Edits MCP and local Workbench routing for talking-head/Reels edits, speech-safe silence cleanup, Turkish captions, semantic zoom, color/audio and verifiable exports. Use when Edits or comparable advanced short-form editing is requested; preserve existing local workflows.
---
# Video Editing Add-on

Read AGENTS-ADDON.md, references/backend-routing.md, references/video-knowledge.md and references/qa.md as needed. Root AGENTS.md and AI_START.md govern this repo. This skill is instructions, not a new MCP server. Stage names are not callable tools.

## Discover and plan
- Run existing `python workbench.py --help` and `python workbench.py doctor --json` for the local route. Follow editorial-intake. Resolve input paths, OS, permissions, space, tools and versions; probe duration, dimensions, frame rate, rotation, audio and color metadata.
- Identify desired platform, duration, language, rights, style and output. Label assumptions. Use the job example/schema only for planning; translate explicitly into actual CLI or live tool schemas.
- Prefer existing workbench.py, produce.py or word-accurate EDL pipeline. Use Edits only for a specific requested capability or editable Edits project. Discover tools again after opening a project; home/project tool sets differ.
- Analyze transcript, word boundaries, pauses, scene changes, levels and representative frames. Keep source and timeline times distinct. Propose cuts, captions, emphasis, assets, missing capabilities and rollback. Obtain review approval as required.

## Rough cut
- Preserve the message, sequence, speaker identity and qualifications. Remove dead air, failed takes and repetition only when meaning stays intact. Keep deliberate pauses and breaths; never cut inside words or strip all fillers blindly.
- Candidate heuristic: flag gaps over 0.4 s, retain 0.12–0.2 s padding when safe. Adjust to speech and style. Listen around joins. Maintain source asset IDs, intervals and rationale. Recompute source-to-timeline mapping before overlays/captions; check sync and duration after edits.

## Captions and visual polish
- Generate captions after approved cuts or remap reliably. For Turkish preserve ı, İ, ş, ğ, ç, ö, ü, names and original meaning. Test font glyph coverage, readable phrase length, contrast, timing and actual Instagram safe-zone overlays; avoid text under interface controls or across faces/products.
- Use semantic punch-ins at genuine emphasis or natural cuts (initial 1.05–1.15 scale if quality permits), not constant zoom. Hook must reflect source, no invented claims. B-roll, transitions, speed curves, filters and SFX only when needed. Verify manual or automatic effects against the selected backend.
- Check source LOG/profile and color space before white balance, HSL, color wheels, sharpening and LUT. Avoid double LUT, preserve skin tones, verify HDR/SDR. Where supported keep original video + caption + tracked isolated foreground as separate layers; inspect edges, occlusion and tracking. Do not claim unsupported tracking.

## Audio
- Read root reference/audio.md before changes. Prioritize speech intelligibility; conservative noise cleanup, balancing, ducking and restrained SFX. Example targets -14 LUFS integrated and <= -1 dBTP are configurable heuristics, not platform rules. Measure actual output.
- Use only authorized local music or properly licensed native UI music; native library/trend/saved/beat markers are discovered capabilities, not guarantees. Automation exports may omit licensed tracks. Check rendered audio, report manual native-music step rather than bypass rights.

## Review / delivery
- Read timeline back after mutations and verify frames at cuts, text, zooms, overlays and end. Inspect audio joins. Mark unreviewable items MANUAL_PENDING. Show preview and wait for user's required approval; never pass approval yourself.
- Export only to new paths when authorized. Suggested Reels 1080x1920 SDR, source-compatible FPS (24/30/60 if supported) and high quality; presets are not exact bitrates. Probe and decode actual output, verify audio streams and intended soundtrack. Preserve editable project/EDL, logs and captions when supported. No automatic publishing.
- Report actual backend/version, project/revision, cut log, preview and output locations, checks, blockers and manual steps.

## Orchestration
Planner -> analyzer -> rough cut -> caption/visual -> audio/color -> QA -> human review. Logical roles can run sequentially in one agent; do not spawn multiple agents by default. One timeline writer only. Handoff asset IDs, revision, timebase, paths and validation. Reject stale revisions and stop downstream mutations on failures.
