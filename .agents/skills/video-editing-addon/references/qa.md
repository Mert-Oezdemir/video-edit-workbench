# QA and handoff

Status: PASS (direct evidence), FAIL, MANUAL_PENDING, NOT_APPLICABLE. Intended settings are not measurements.

| Check | Evidence |
|---|---|
| Sources | Original files unchanged; hashes when practical, distinct output and project |
| Meaning/cuts | Transcript comparison, cut log, word-boundary and audible join review |
| Captions | Correct language, Turkish glyphs, names, timing, contrast, phrase length |
| Visual/safe zone | Frames/UI preview, no clipping/overlaps, stable tracking and natural zoom |
| Audio | Playback or measurements, speech, clipping, sync, music audibility and rights |
| Color | Input profile, suitable LUT, output HDR/SDR metadata, visual review |
| Timeline | Revision, track order, duration, editable project or EDL saved |
| Export | Actual path, size, successful probe/decode, resolution, fps, duration, codecs/audio and loudness when available |
| Approval | User reviewed actual preview before final; use existing Workbench approval mechanism |
| Publication | Not performed |

Report JSON fields: job_id, status (planned/partial/review_ready/failed), backend, backend_version, source_assets, project_id_or_path, revision, edits_applied, edits_skipped, output_files, measurements, checks[{name,status,evidence}], blockers, assumptions, manual_steps. Null unknowns. No credentials/private media contents. Critical MANUAL_PENDING or FAIL means partial/not ready. User owns approval.
