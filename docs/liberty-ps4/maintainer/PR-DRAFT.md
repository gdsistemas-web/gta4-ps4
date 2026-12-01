# Draft pull request — do not submit before reviewing the docs

**Title:** docs(ps4): document standalone Ubuntu 26.04 build and package reproduction

## Summary

Add a community-tested local build recipe for the PS4 port, including the public Orbis SDK bundle that matches the pinned manifest, pinned DXC, local OpenOrbis stub generation and isolated OpenSSL 1.1 packaging setup. This provides an alternative to relying on a pre-populated CI runner cache.

## Testing performed

- Upstream baseline: `d73f8f5` (`v0.0.1`).
- Host: Ubuntu 26.04 x86-64, Intel i5-13420H, 8 GB RAM; single-job build.
- Successfully generated matching local ELF/EBOOT artifacts, a 141 MiB PKG and all 28 reported validator checks passed; the script reported 27 game-free entries.
- Installed the locally generated package on a base PS4 (CUH-1004A, reported firmware 14.02 / GoldHEN 2.4b18.14).
- Installer UI launched, accepted extracted folder input and the matching TU8, and explicitly reported successful installation and integrity validation. Start Game reached the loading artwork and opening 3D cutscene. The tester reported intermittent audio breakup and visual stutter despite FPS peaks of 25–30. Interactive driving was reached (15.8 FPS instantaneous screenshot reading). The radar circle and markers were present, but the map/route was missing. Portuguese tutorial text was visible; Xbox button prompts remained. No average FPS, controlled frame-time trace, root cause, full translation validation or mission completion is claimed. Base data was labelled PT-BR; stock-data comparison remains pending.

## Scope and limitations

Documentation only; no performance changes or compatibility fixes are claimed. The procedure was run on one host. The locally built PRX hashes differ from upstream reference hashes; local hashes are recorded using the supported provenance overrides. No commercial game assets, title updates, console firmware binaries, personal data or generated packages are included.

Thank you for the work on this port. We plan to share repeatable base-PS4 test results and contribute narrowly scoped fixes once we have reproducible issues.


## Runtime telemetry follow-up

The first gameplay log confirms intermittent audio gaps and renderer stalls (202 reported hitch events, maximum 2040 ms). One audio reporting window recorded 4603 ms of silence. The log also contains surface-alias errors; their relationship to radar rendering is unverified. An initial single-variable draw-distance experiment (0.50 to 0.35) was reported. A cutscene screenshot showed 26.6 FPS / 35 ms, followed by a tester-reported drop to 4 FPS and complete audio loss. The matching log and controlled baseline repeat are pending; no improvement or regression is established. See the test report for measurements and limitations.


### FAT-001 follow-up (uncontrolled exploratory test)
With draw distance 0.35, the tester observed 15–25 FPS in gameplay with modest subjective improvement, but severe audio starvation remains. The pasted log includes a 2083 ms hitch (frame 5716), a 2041.3 ms maximum mixer callback, up to 498 gaps in a 10-second window and 5275 ms accumulated silence in another. Audio disappeared during a cutscene and partially returned in gameplay. These are excerpt maxima, not a matched before/after benchmark. Further profiling and source inspection are required; no fix is claimed.


### Build audit follow-up
The locally built ELF contains FFmpeg SIMD symbols and nine NASM objects were found. Runtime dispatch remains unverified. The source audit identified audio starvation diagnostics, a three-per-format XMA decoder pool, and a configurable renderer affinity mask. These are investigation notes, not fixes; keep the documentation PR separate from any eventual performance changes.


### Configuration experiments follow-up
CPU-001 (renderer mask 0x0f) did not yield a convincing overall subjective gain. AUDIO-001 (proposed 48-block audio queue) produced no perceived audio improvement; effective settings and matching runtime logs remain unverified. The tester also reported distant box-like geometry and detail appearing on approach while using the inherited 0.35 draw-distance profile. LOD/streaming regression is suspected, not confirmed. Restore the original baseline and repeat comparable scenes before further tuning. No source fix or upstream submission has been made.


### AUDIO-001 measured follow-up
The matching log confirms 48 queue credits and the default renderer mask. Severe audio starvation persists: one window recorded 799 submitted blocks and 5739 ms silence. A 2505 ms frame hitch coincided with a 2498.9 ms maximum mixer callback in the subsequent report. The XMA pool recorded 5993 on-demand opens out of 32000 requests. A controlled 3-to-8 pool-capacity experiment is proposed but not executed; these observations do not establish root cause or a fix.


Build 002 (XMA-001) compiled incrementally with the one-line pool-depth change; package and matched runtime validation pending. Keep this experimental code change separate from the documentation-only PR.


Build 002 package generation completed, with 27 game-free entries, 28 successful validator checks and matching staged EBOOT. Runtime validation remains pending. Do not include generated artifacts or experimental code in the documentation-only PR.


Build 002 first console smoke test: tester reports successful launch, 17–27 FPS in cutscene, 19–26 FPS in gameplay, textures OK, continued intermittent audio breakup and freezes, and missing minimap details with arrow visible. Runtime log, effective configuration and controlled comparisons are pending. No performance or audio fix is claimed.


Build 002 runtime log confirms 48 audio credits and renderer mask 0x5f. XMA pool reached 8,886 ready hits / 1,114 on-demand opens (10,000 cumulative requests, 11.14% misses), compared with 18.73% in the earlier 48-credit Build 001 reference (unmatched workloads). Forty consecutive nominal 10-second gap reports in Build 002 contain 115,633 ms silence and 53,318 submitted blocks; audio starvation remains. Largest visible hitch 1,149 ms. No matched A/B result, audio fix or radar fix is claimed. Keep XMA experiment separate from documentation PR.


Source audit follow-up: existing PS4 audio priority and affinity options support a configuration-only controlled experiment. A separate diagnostic issue was identified by inspection: submitted/callback counters reset only in windows with gaps, so the next warning after clean windows can include older counts. A diagnostic-only patch and controlled priority trial are proposed, not executed. No root-cause or performance fix is claimed.


PRIORITY-001 preliminary cutscene observation: tester reports much smoother audio, occasional remaining breakup, 21–27 FPS without noticed drops, and short visual freezes. Effective priority and gameplay telemetry are pending; this is not a proven optimization. Keep the documentation PR separate from the experimental configuration and code changes.


PRIORITY-001 gameplay follow-up: tester reports substantially smoother gameplay with residual occasional audio and image stutter. No new numerical gameplay FPS range or matching log was supplied. Preserve the current profile, collect effective priority return codes and runtime telemetry, and perform a repeated matched A/B before proposing a default change. No confirmed fix or upstream submission.


PRIORITY-001 telemetry confirms successful worker/mixer priority changes 700 to 650, 48 queue blocks and original affinity. Forty consecutive gap-bearing reports contain 53,662 ms silence vs 115,633 ms pre-priority (53.6% less in these unmatched windows), 64,933 vs 53,318 submitted blocks, and weighted callback wall duration ~6.14 vs ~7.48 ms. Later workload still produces severe underruns and a 1,239 ms frame-2372 renderer-associated hitch. At 10,000 XMA requests, 819 misses vs 1,114 before priority change; no causal inference. Preserve current candidate, verify config and reproduce a matched priority-only A/B before proposing defaults. No confirmed fix or upstream submission.


RENDER-001 source audit confirms existing PS4 warning-level frame-timeline instrumentation and captures the full candidate console config (priority 650, queue 48, draw distance 0.35, default renderer affinity). Upstream historical tests already found no FPS improvement from fast memcmp, spin locks or renderer mask 0x0f. The next isolated config-only test enables frame timeline; queue submit does not prove GPU completion, and hitch warnings are rate-limited. No new build, profiling results, or fix yet.


RENDER-001 smoke test: the tester verified a one-line frame-timeline config diff and successful FTP transfer. Reports 24–31 FPS in the opening cutscene, 21–29 FPS in gameplay, slight visual freezes/occasional drops, no noticed audio breakup, and working vehicle radio. Radar/map route remains absent with arrow visible. These are subjective observations and displayed FPS ranges; matching log and repeatable A/B are pending. Do not attribute improvements to frame-timeline instrumentation or claim a resolved audio defect. Preserve the candidate and keep radar investigation separate. No new build or upstream submission.


### RENDER-001 runtime follow-up
Full trace confirms successful priority setting and a recurrent preceding recorder-phase stall at frame 2370 with downstream hitch at 2372. Audio gap telemetry remains nonzero despite positive subjective report; selected 40-window silence 51.562 s vs 53.662 s in PRIORITY-001. No controlled performance or causality claim. Repeat with timeline disabled, separate radar investigation; docs-only PR scope unchanged.


RENDER-002 follow-up: timeline-off reference uploaded; runtime control pending. Local radar diagnostic paths identified, and upstream handoff already documents the missing radar. RADAR-001 is proposed as a separate diagnostic, not a fix. No additional source changes or upstream submission.


RADAR-001 source inspection confirms a PS4 warning-level `ps5_hud_trace` branch recording radar and fan draw states. An independent bounded warning records implicit color attachment clears when placement content is considered absent. Historical PS4 handoff says nine radar draws with realized textures remain invisible and the PS5 E0 address offset fix does not apply. A short isolated trace and full-map comparison are proposed; no causal link, fix, runtime trace, or upstream submission yet. Keep the known-good candidate and documentation-only PR separate.


### RADAR-001 follow-up
Tester confirms pause map and zoom work, but minimap only shows the arrow; clean audio and minor freezes subjectively reported again. HUD trace logs pending. No radar fix or causal claim yet. Treat as reproduction evidence for the known upstream radar defect, separate from build documentation and audio experiments.


### RADAR-001 runtime trace
See the test report for sampled radar geometry, alpha/RGB masks and the 32x32 texture evidence. The missing radar is reproduced; neither the texture address nor blend translation is confirmed as the cause. Keep this investigation separate from the build documentation PR. No radar patch is ready for submission.


RADAR-002 source audit: preserve the frame-9000 sampled command sequence
(alpha-only mask writes, nine RGB map tiles using packed blend `010A010A`,
then RGB mask/composition draws). Native blend conversion and format-6
texture paths identified by local grep. Destination-alpha suppression is
a candidate mechanism, not established. No global offset correction or
blend override proposed for upstream at this point. Inspect exact decoder,
pipeline key, attachment state, texture upload and draw rejection code
before any isolated diagnostic patch. No new binary or public PR.


### RADAR-002 (local diagnostic only, not for merge)
Source review found no simple blend-factor conversion error. A default-off, PS4-only RGB overwrite probe is proposed to isolate destination-alpha dependency using the observed draw signature. It has not been compiled or tested. Do not include as a shipping fix or claim upstream submission.


RADAR-002 status update (v29): local diagnostic source patch applied and diff reviewed; no compilation, console validation or upstream publication yet. Keep diagnostic experiment out of the docs-only PR and do not describe it as a fix.

RADAR-002 status update (v30): incremental C++ build/link and create-fself step reported successful, with 53 compile warnings and one linker-driver warning. Binary hashes, package validation, installation and visual A/B evidence pending. Keep experimental code separate from the docs-only PR.

RADAR-002 status update (v31): local Build 003 ELF/eboot fingerprints and PKG digest recorded in the test report. The validator displayed 28 OK checks and 27 game-free entries; staged eboot matched the preserved binary. Installation and probe off/on runtime comparisons remain pending. This is still diagnostic-only code, not proposed for merge.


### RADAR-002 preliminary runtime outcome

Build 003 compiled and validated. A tester photograph now shows radar street tiles outside the circular outline; navigation route remains absent. Tester also reports slower character dialogue and reduced FPS while car music sounds normal. Probe marker and matched A/B logs remain pending. This is diagnostic evidence, not a merge-ready fix. The RGB overwrite alters both source and destination blend factors; further isolation is required.


### RADAR-002 runtime update (not for merge)
The RGB overwrite probe executed and revealed street tiles outside the circular mask. GPS route remains absent. Audio gap rate worsened around the gameplay transition, which also increased draw count; a matched control run is pending. See test report for exact metrics. Do not present as a final radar fix.


**RADAR-002-A follow-up:** Streets disappear with probe off; a CE-34878-0 termination was reported in that run. No native crash signature available. Preserve as an experimental diagnostic; do not propose RGB bypass as production fix. Audio gaps also occur with probe off.


CRASH-001 follow-up: native log capture planned using one KLog receiver; the CE-34878-0 root cause remains unconfirmed. Do not submit the RGB bypass as a shipping fix.


CRASH-001 update: native SIGSYS (12) reproduced on `orbis` thread, with libkernel/libSceGnmDriver addresses and two application frames. Symbolization pending; no confirmed syscall, watchdog, memory or radar-related root cause. Keep crash investigation and RGB bypass separate from docs-only PR. No upstream submission.


CRASH-002 follow-up: report the symbolized SDL thread path as a diagnostic finding only; exact call and cause unverified. Keep crash investigation separate from documentation PR and experimental radar changes.


### CRASH-003 follow-up

The Build 003 relative return address `0x033aa815` directly follows `callq sceGnmSubmitDone@plt` at `0x033aa810`, inside the thread proxy for `SDLWindowedAppContext::RunMainMessageLoop()`. This confirms the implicated call site, not the underlying cause of SIGSYS. The SDL heartbeat calls `sceGnmAreSubmitsAllowed()` and then `sceGnmSubmitDone()` unconditionally, sleeps 100 ms after each iteration, and issues one final SubmitDone after joining the heartbeat on exit. The Vulkan presenter calls the same pair after `vkQueuePresentKHR`, conditionally calling SubmitDone if allowed. No common lock is visible between these explicit calls. The unconditional heartbeat may be intentional to support suspension; do not change that condition without evidence. Concurrent driver calls are a hypothesis, not a confirmed race.

Proposed Build 004 diagnostic: shared inline C++ mutex for the explicit notification pairs in both paths and the final exit notification. Release before logging and sleeping, and do not hold it across Vulkan queue acquisition or presentation. Preserve the original conditions, heartbeat interval, audio settings and radar code (probe OFF). The mutex may delay the independent heartbeat or presenter if a driver call blocks; it does not serialize internal Mesa/WSI calls or guarantee suspend safety. Not a shipping fix. The script `experiments/crash-003-gnm-probe.py` validates unique source anchors before writing, keeps original files under `experiments/CRASH-003/` locally, and generates a unified diff. Python syntax validated; C++ compile and console runtime pending. Use the exact Build 003 as the control. Repeat the same route with a single KLog receiver, capture exit or crash, and test normal PS-menu transition only after gameplay is stable. Do not force suspension during a GPU hang. Preserve saves and rollback to Build 003 if the diagnostic hangs or regresses. No fork/PR published.


**Experimental crash follow-up (not proposed for merge yet):** local application of the shared GNM notification mutex was confirmed. Build and runtime results remain pending; neither causality nor a fix has been established.


**CRASH-003 build update:** Build 004 compiled and linked successfully, with both modified translation units rebuilt and the EBOOT generated. Six C++ warnings plus one linker-command warning, no reported errors. Package hashes, validation and runtime stability remain pending. Keep experimental patch separate from the documentation PR.


**CRASH-003 package update:** Build 004 package validation passed (28 checks, 27 game-free entries, identical staged/preserved EBOOT). All three fingerprints recorded in the test report. Runtime evaluation pending; experimental mutex is not merge-ready.


**CRASH-003 first runtime observation:** no fatal signal in the supplied 8m44s game log and partial late-session KLog; normal requested close after successful suspension (108 ms). Audio underruns persist. This is a promising observation, not a confirmed fix; 20-minute active gameplay target and repeated controlled tests remain pending. Keep experimental changes separate from initial documentation PR.

### PERF-001 follow-up (not a proposed fix yet)

A local source inventory identifies high-volume diagnostic output in SDL events, semaphore waits, presenter traces, Vulkan submission and native frame recording. One wait entry is guarded by `ps4_trace_wait`; the definition and scope still need review. Do not claim a performance gain or suppress crash diagnostics. No source change made in this step.

### PERF-001 follow-up (not yet tested)
A narrow compile-time trace-volume experiment is prepared; keep it separate from the documentation PR and GNM/radar experiments until matched runtime results exist.
