# Backend routing

## Default: existing Workbench
Follow root AI_START.md and reference/agent-capabilities.md. Use workbench.py doctor, edit/shorts/faceless as appropriate; for reviewed projects use existing produce.py or transcribe/cuts/build/verify pipeline. No new core dependencies. The job schema here is not a Workbench CLI manifest. Inspect help and existing formats. Use external_handoff.py only to register actual local output for review; no native timeline conversion is implied.

## Edits (optional, requested native project)
- In the installed app use Settings > Automation > Enable Automation Server and its generated local HTTP MCP setup for Codex/Claude. Some documented builds use http://127.0.0.1:19501/mcp; never assume the port. Keep bearer token in local credential settings, never prompt, commit or log. Do not expose loopback publicly.
- Discover live schemas, open a new authorized project, refresh tool discovery; reported ~32/274 tool counts depend on version/context. TaricaTarica stage skills, iamjeeth inventory, lionmir discovery docs are community references, not official guarantees. faisalkhanzemi bridge only if required and authorized. NomaDamas phone workflow is separate and opt-in.
- SSD import errors: inspect permissions and current app sandbox; copy permitted media into allowed staging without altering originals. Verify copies and free space. Do not bypass security.
- On export errors inspect supported parameters and status; avoid blind retries. Native licensed music may export silent; verify and use cleared local audio or manual UI finish. No publishing. Do not assume mobile/desktop project sync.

## Optional alternative backends
MakeMyClip: editable local timeline/NLE interchange; test FCPXML/XMEML import and effect losses, no assumed Edits conversion.
Reelwright: transcript-grounded structured timeline and preview; verify actual implementation.
FFmpeg skill: local probe, conversion, QA and batch; existing Workbench FFmpeg is preferred. Never edit authoritative timeline from two engines.
Rushcut: optional multi-backend MCP (VEGAS/Resolve etc.); verify license, app and backend version. AGPL-3.0 review before code reuse; keep independent by default.
All are references only, not installed adapters. No unapproved network calls, uploads, paid services, automated dependency installs or credits. Verify upstream commit/license before adopting code.

## Failures
NO_CONNECTION -> stop edits, check local app/client; AUTH_FAILED -> refresh locally; MISSING_TOOL -> refresh schema or explicit alternative/manual; IMPORT_DENIED -> authorized staging; STALE_REVISION -> reread timeline; QA_FAILED -> new revision or partial report. Never silently switch an editable native project to flattened MP4. Document limits.
