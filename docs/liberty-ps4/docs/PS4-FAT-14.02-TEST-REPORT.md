# Base PS4 / firmware 14.02 — community test report

Date: 2026-12-01. Status: installation passed; loading screen and opening 3D cutscene reached; intermittent audio and visual stutter reported; interactive driving reached; radar map/route missing; Portuguese tutorial text visible; performance and audio issues remain.

## Test environment

- PS4 FAT CUH-1004A; system software 14.02; GoldHEN 2.4b18.14 (previously reported by tester; not independently verified in the current screenshot).
- Local build of upstream `d73f8f5`, tag `v0.0.1`; package title ID `LBTY00001`, displayed version `01.00`.
- Package SHA-256: `24963f297704a2edb1b8c9a3db191e8c05ea87cb5923903b5a0c8ff38a7e4f30`.
- Xbox 360 USA input, Title ID `545407F2`, Media ID `6AC07221`, base version `0.0.0.5`, TU8 target `0.0.8.5`. The tester's base files were labelled PT-BR; modification provenance and runtime effects are unverified. Use only legally obtained inputs; do not distribute them. Treat this as a non-stock test until confirmed with an unmodified source.

## Timeline (local time, UTC−03:00)

| Time | Observation |
|---|---|
| 07:42 | Full Git checkout still processing large submodules |
| 07:47 | Recursive checkout finished; no fatal error visible |
| 08:41 | Compilation in progress; repeated generated-code warnings |
| 08:46–08:47 | ELF and EBOOT generated |
| 08:50 | PKG produced and structurally validated |
| Before 09:00 | Installed PKG appears on PS4 home screen; initial installer opens |
| 09:47 | FileZilla reports 169 successful transfers and empty queue |
| 09:49 onward | Correct TU8 identified; MD5 matched reference; installer subsequently showed copying in progress |
| Later, same day | Completion screen displayed: “Installation and integrity validation completed successfully. The game can now start.” The Start Game button was available. Exact time not recorded. |

Times based on screenshots/terminal timestamps, not a formal benchmark.

## Results

| Test | Status | Evidence / notes |
|---|---|---|
| Local build | PASS | ELF and EBOOT hashes emitted |
| Package creation | PASS | 27 game-free entries checked; package produced |
| Package structural validation | PASS | 28 OK checks shown |
| Install package via GoldHEN | PASS | Home-screen tile visible |
| Launch installer | PASS | Install Liberty Recompiled UI displayed |
| Transfer source over FTP | PASS | 169 successful transfers, queue empty; full remote integrity not independently verified |
| TU8 file identity | PASS | MD5 matched expected `f041b5f6721d7ee578560bac21668826` |
| Source folder selection / copy start | PASS | Installer displayed validating/extracting/copy progress |
| Complete installation | PASS | Completion screen explicitly reports installation and integrity validation success; Start Game available. Extracted folder input accepted with TU8. |
| Start Game / loading screen | PASS | Screenshot shows game loading artwork; overlay shows 33 ms at one instant. Main menu not separately verified. |
| Opening 3D cutscene | PASS (reached) | Screenshot shows rendered characters and interior geometry; overlay shows 34 ms at one instant. Completion not verified. |
| Interactive gameplay / driving | PASS (reached) | Screenshot and tester report confirm driving; arrival at Roman's apartment not verified. |
| Audio | ISSUE OBSERVED | Tester reports intermittent audio breakup/stuttering during initial run. Frequency and audio subsystem cause unmeasured. |
| Visual smoothness | ISSUE OBSERVED | Tester reports occasional image stutter despite reported peaks of 25–30 FPS. No frame-time capture yet. |
| Radar map / GPS route | ISSUE OBSERVED | Player arrow and yellow objective marker visible; map background and route not rendered as expected. Tester confirms route missing. |
| Controller prompts | PARTIAL | Xbox RB/A glyphs visible on PS4; actual button mapping and font behavior not separately verified. |
| PT-BR text | PARTIAL PASS | Portuguese handbrake tutorial visible; dialogue subtitles and full localization not verified. |
| Save/load and restart | NOT TESTED | — |
| DLC | NOT TESTED | — |
| FPS / frame times | PARTIAL | Tester reports peaks of 25–30 FPS; loading and cutscene photos show instantaneous 33/34 ms respectively. Driving screenshot shows 15.8 FPS at one instant; no average, percentiles or controlled frame-time capture available. |

## First runtime observations (2026-12-01)

After selecting Start Game, the tester reached loading artwork and the opening 3D ship cutscene. During the initial run the tester reported intermittent audio breakup and visual stutter, despite FPS peaks of 25–30. These are qualitative observations from a single base-PS4 run, not a measured average or a confirmed regression. Irregular frame pacing, CPU contention, shader/resource work and audio-buffer underruns are hypotheses only; no root cause is established. The effective runtime settings and stock-input comparison are pending.

Capture a baseline with no settings changes; record the scene, duration, FPS/frame-time variations, and whether audio breakup coincides with visual stalls. Retrieve the matching runtime log. Then repeat with one setting changed at a time, and compare against unmodified legally obtained inputs if available.

## Gameplay follow-up (2026-12-01)

The tester reached interactive driving during the opening mission. The photo shows 15.8 FPS, Portuguese handbrake tutorial text and Xbox RB/A prompts. The radar circle, player arrow and yellow destination marker are visible, but the map background and GPS route are missing. The tester describes gameplay as only slightly fluid; intermittent audio breakup was reported earlier. This does not establish an average FPS, a new regression, a shader bug, a CPU bottleneck specific to this run, or a complete localization pass.

Upstream already documents the missing radar map and CPU-side performance limitations. Issue #5 reports approximately 17 FPS and audio gaps on another base PS4 (firmware 12.00). Our report adds a locally built package and a different reported firmware. Runtime logs and stock-input comparison are still pending.

Suggested first A/B experiment (not performed): keep the baseline config and record a repeatable 60-second driving segment, then change only `gta4_draw_distance_scale` from 0.5 to 0.35 if the baseline confirms 0.5. Restart the application, repeat the same segment, and compare FPS, hitches and audio gaps. Restore baseline if no useful gain. Keep GPU detiling disabled; upstream reports GPU hangs when enabled.

References: https://github.com/plastikman/gta4-ps4#performance ; https://github.com/plastikman/gta4-ps4/issues/5 ; https://github.com/plastikman/gta4-ps4/blob/d73f8f5/ps4/configs/native.toml

## Next test protocol

Use the baseline `ps4/configs/native.toml` without performance changes for the first run. Confirm the effective config from runtime logs if available. Record new-game boot, opening cutscene, driving from the docks to Roman's apartment, idle outside, busy street, save and reload. For each scene, record duration, FPS range/average if measured, audio symptoms, visual glitches, and crashes. Record resolution and any boost/GoldHEN settings rather than assuming them. Repeat with stock legally obtained game data if modified inputs cause a failure. Change one setting at a time for later A/B tests.

## Log collection

Upstream documents `/data/Liberty Recompiled/logs/Liberty Recompiled_NNN.log` (note the space in this path). Retrieve logs over FTP from the console on the local network. Keep build logs, matching ELF, and config locally. Before publishing, remove IPs, account names, home paths, personal identifiers, secrets and any proprietary data. Do not publish unreviewed screenshots or crash dumps.

For a new result, append: date, commit, package hash, hardware/firmware, input provenance (stock/modified), config changes, exact reproduction steps, expected/actual behavior, measurement method, and sanitized log excerpt. If reporting performance, use a repeatable scene and comparable config.

Upstream reference: https://github.com/plastikman/gta4-ps4#logs


## Runtime log analysis — 2026-12-01

Source: tester-supplied `Liberty Recompiled_001.log`, 2,967 nonempty/split lines, timestamps 11:58:30–13:16:24 as recorded by the console (timezone not established). The initial installer phase includes zero counters and missing default.xex before installation; do not treat those as a gameplay failure.

- 202 `ps5 hitch` records: median reported hitch 125.5 ms, maximum 2,040 ms (renderer wait 2,013 ms, frame 1415). These are selected hitch events, not all frames or average FPS.
- Later frame 13441: 113 ms total, 74 ms waiting for renderer, recorder last-frame work 108.4 ms. Frame 13425 reports 1,314 draws (63 water reflection, 176 environment reflection, 1,075 other, zero shadow draws).
- 61 ten-second audio gap reports: 9,730 reported gaps and 137,258 ms of reported silence summed across those reports; these totals are for logged windows, not an overall play-session rate. Example: 244 gaps and 4,603 ms silence in one 10-second report; another window reports a peak mixer callback of 946.7 ms. The audio issue is confirmed; root cause remains open.
- 45 memory snapshots; maximum sampled texture usage 176 MB against a 384 MB budget, no reported pressure=true or nonzero allocation failures. Last snapshot: 157 MB textures, 842 MB direct-memory free extent. This does not rule out unsampled memory issues.
- 28 `surface-address-alias-create` errors. Investigate as potential graphics/radar clues, not a proven GPS root cause.
- Initial vsync=true configuration warning; missing cache:/cache1: device errors are consistent with baseline guest_cache_device=false. Multiplayer backend unavailable; not a single-player blocker in this run.
- Diagnostic messages labelled PS5 are present in this PS4 log; device enumeration explicitly identifies PS4 Liverpool / RADV ORBIS.

## A/B test protocol (initial B run reported below)

A: download and preserve effective console native.toml; confirm it matches the intended baseline.
B: change only gta4_draw_distance_scale from 0.5 to 0.35, leaving frame cap at 30, GPU detiling disabled, texture budget and audio settings unchanged. Restart application. Repeat the same driving route and duration, ideally 60–120 seconds after warmup, three times per profile. Record FPS readings, hitch count/duration per matched interval, audio gap count/silence, visual quality and radar behavior. Restore A before testing other variables. Consider traffic, pedestrian density, and shadow interval separately. No improvement claimed yet.


## FAT-001 — preliminary test and audio loss (2026-12-01)

The tester downloaded the console configuration via FTP (2,214 bytes), preserved it locally, and showed a diff with exactly one change: `gta4_draw_distance_scale = 0.5` to `0.35`. Following the experiment, the tester initially perceived a slight improvement, but intermittent audio and visual stutter persisted. An opening-cutscene photo shows 26.6 FPS and 35 ms as displayed by the overlay. Subsequently, the tester reported a drop to 4 FPS and complete audio loss. It is not established whether the audio recovered, whether the stall occurred in a cutscene or interactive gameplay, or whether this is a regression relative to an identical baseline run. The new session log and independent verification of effective runtime settings are pending.

**Disposition:** FAT-001 is inconclusive for performance improvement and has not passed the stability criterion. Preserve the matching runtime log before restarting, record whether sound returns after FPS recovers or a pause/resume, then restore the baseline and repeat the same scene. Do not combine further tuning changes until the failure is characterized. Audio starvation, rendering contention, and output-device or mixer failure remain hypotheses.


## FAT-001: follow-up runtime log (2026-12-01)

Test profile: only `gta4_draw_distance_scale` changed from 0.50 to 0.35. Tester reported slightly improved gameplay, 15–25 FPS observed, persistent stuttering, a cutscene dip to 4 FPS followed by loss of audio, and partial audio recovery in gameplay. These are user observations, not a controlled FPS benchmark.

The supplied log excerpt spans 13:23:46 to 13:31:56 (console log clock). Selected evidence:

| Log time | Observation |
|---|---|
| 13:24:05 | 48 kHz stereo, 256 samples per frame, 24 frames of queued audio (128 ms). |
| 13:24:26 | Process mask 0x7f; audio core 5; renderer and other masks 0x5f. |
| 13:25:15 | 12 gaps, 176 ms silence, mixer mean 1.85 ms. |
| 13:25:25 | 213 gaps, 2277 ms silence, mixer mean 6.89 ms. |
| 13:25:41 | Frame 2372: 965 ms, including 935 ms renderer wait. |
| 13:27:53 | Frame 5716: 2083 ms total, only 23 ms attributed to renderer wait. |
| 13:27:55 | 156 gaps, 5109 ms silence, mixer callback maximum 2041.3 ms. |
| 13:30:46 | 498 gaps, 3813 ms silence. |
| 13:30:52 | XMA pool snapshot: 7525 ready decoders, 2475 opened on demand. |
| 13:31:36 | 349 gaps, 5275 ms silence, 886 submitted frames, mixer mean 11.27 ms. |

At 48 kHz, each 256-sample audio block corresponds to about 5.33 ms. The maintainer's README identifies 1875 submitted blocks per 10 seconds as real time. Several logged windows fall far below that target. The logs support audio starvation, but do not establish the cause of the persistent loss of particular sounds. Correlation of a 2-second hitch and a mixer spike does not establish causation. Texture memory samples remain below the 384 MB budget, with no allocation failures in the pasted excerpt. Surface alias errors recur; their relationship to the missing radar is unproven. The radar and host-path font issue are already documented upstream.

Next: inspect the checked-out code and build configuration for FFmpeg x86 assembly/NASM, XMA pool, audio-core affinity and wait instrumentation. Perform FAT-002 (traffic density 0.50 to 0.25, retaining FAT-001 draw distance), or an isolated audio test after inspecting source. Do not claim a performance improvement over baseline without matching scenes, log windows and repeat runs. No code fixes or upstream submissions made in this step.

Upstream reference: https://github.com/plastikman/gta4-ps4 (Performance, Help wanted, Configuration and Logs sections).


## Build 001: FFmpeg assembly and audio source audit (2026-12-01)

Local terminal evidence: NASM 3.01, CMake ASM_NASM compiler configured, nine FFmpeg `.asm.obj` objects (four libavcodec and five libavutil). Ninja includes NASM compile rules and the static archives. `nm --defined-only` on the final ELF lists `ff_fft_calc_sse`, `ff_dct32_float_sse2`, `ff_imdct36_float_ssse3`, `ff_imdct_half_avx` and other SIMD symbols. Assembly is present and linked; the historical handoff note about missing NASM does not describe this build. Runtime CPU feature detection and actual dispatch into these routines have not been verified. Do not assume AVX is selected or modify compiler flags on this evidence.

Source review (tester-provided excerpts):
- `glue/rexglue-sdk-main/src/audio/ps5/ps5_audio_driver.cpp`: `ps5_audio_frames` defaults to 24 on PS4, range 2–64; queue starvation leads to zero-filled PCM, and gaps count transitions into underrun rather than the number of missing blocks. The diagnostic period is 1875 output iterations (nominal 10 seconds); submitted/callback/sleep counters are exchanged only when the period reports gaps. Thus counts and callback durations can include earlier gap-free windows, especially the first report; do not interpret all callback figures as exclusive ten-second measurements or pure CPU execution time without inspecting the producer instrumentation.
- `src/audio/xma_context.cpp`: `kReady = 3` per sample-rate/channel format. The background worker frees retired contexts and creates ready decoders; if the pool is empty the caller opens a decoder on demand. At cumulative 12,000 requests, 9,244 ready hits and 2,756 misses were reported (~23% misses). This is a candidate for profiling, not a demonstrated root cause. Inspect per-format demand, creation latency and memory before changing capacity.
- `src/core/ps5_diag.cpp`: default audio core 5 on this console; renderer and others mask 0x5f. `ps4_renderer_cores` can restrict the three registered rendering-chain threads to cores 0–3 (0x0f, decimal 15) for shared L2 locality. The setting may also reduce scheduling flexibility. `e.applied_mask` is set before the affinity call succeeds, so an unsuccessful call is not automatically retried for an unchanged desired mask; investigate error codes and thread lifetime before proposing a fix.

Proposed CPU-001 experiment, not executed: keep FAT-001 settings unchanged and add only `ps4_renderer_cores = 15`; restart and compare the same cutscene and driving route against FAT-001, preferably repeated runs. Confirm renderer mask 0x0f and audio core 5 in the log. Capture gap duration, callback rate and hitches, and restore FAT-001 if performance worsens. A larger audio queue is a separate experiment; it can absorb brief delays but cannot cure a sustained producer throughput deficit. No source change or recompilation performed.

## CPU-001: first affinity trial — 2026-12-01

The tester copied the FAT-001 profile, added only `ps4_renderer_cores = 15` (0x0f), and showed the diff and successful FTP upload (2,281 bytes). After restarting, the tester reported 20–25 FPS in the opening cutscene when relatively stable, drops to 15 FPS, reduced perceived smoothness, 21–25 FPS in driving with occasional drops, continued audio breakup and the radar showing only the arrow. FAT-001 previously showed 15–25 FPS in driving, a 26.6 FPS cutscene snapshot, and an isolated 4 FPS dip. These are qualitative observations and ranges from unmatched runs, not comparable averages or measured minima. No CPU-001 runtime log has been supplied yet, so effective affinity, hitch counts and audio metrics are unverified.

Disposition: no convincing improvement overall; do not adopt this affinity as the default. Preserve the CPU-001 log before restarting; revert to FAT-001 for the next isolated experiment. No source changes or rebuilds performed.

## AUDIO-001: proposed isolated queue-depth experiment

Use FAT-001 as the reference, not CPU-001. Add only `ps5_audio_frames = 48` (nominal 256 ms vs default 24 blocks / 128 ms at 48 kHz, 256 samples per block). Keep all other settings unchanged, including the original renderer affinity. Restart and confirm the effective initial queue credit from the log (the driver may clamp it to the configured maximum). Compare the same cutscene and driving segment, including audio gaps, silence duration, mixer callbacks and perceived audio latency. A larger queue may absorb transient stalls but cannot fix sustained underproduction; it may also worsen audio/video latency. If no meaningful benefit, restore FAT-001. Do not modify the XMA pool or recompile before the test. AUDIO-001 is proposed, not yet executed.


## AUDIO-001: first queue-depth trial and visual-quality report — 2026-12-01

The tester reported no perceptible audio improvement after the proposed 48-block queue experiment. Audio breakup persists. Distant objects now appear as simple box-like geometry, with detail/textures appearing as the camera approaches. This is consistent with aggressive LOD selection or delayed asset streaming, but the cause is not established; no matching log or screenshot has been supplied for this run. The effective queue depth is unverified. The 0.35 draw-distance scale was inherited from FAT-001, not newly introduced in AUDIO-001. No causal link to the larger audio queue is claimed.

Disposition: do not adopt the larger queue based on this trial. Proposed GFX-001: restore the original saved baseline profile (0.50 draw-distance, default renderer affinity and audio queue) and repeat the same scene with the same camera position and direction. Compare near/far geometry, texture detail and time to load while stationary; if the symptom persists, investigate streaming/LOD and compare legally obtained stock data. If it improves, a repeat with only draw distance changed is needed to confirm causality. Keep the original log and config. No source changes or rebuilds have been made. For audio, next inspect XMA pool capacity and mixer instrumentation; an isolated pool-capacity trial is a hypothesis, not a fix.


## AUDIO-001 — matched queue-depth log, 2026-12-01

Source: tester-pasted runtime log, console timestamps 13:56:05.890–14:12:05.634 (approximately 16 minutes). The log explicitly confirms 48 audio credits (256 ms) at 48 kHz / 256 samples, and process affinity 0x7f, audio core 5, renderer/others 0x5f. The draw-distance value is inherited from the intended AUDIO-001 profile but not independently printed in this excerpt. A single affinity application failure is logged at 13:56:55.635. The tester reported persistent breakup and distant simplified geometry. No controlled matched baseline run or code change is established.

### Selected telemetry

| Time | Metric | Value |
|---|---|---|
| 13:57:44.913 | Audio | 272 gap events; 3013 ms silence; 1310 submitted blocks; mixer mean 7.61 ms |
| 13:57:59.476 | Frame 2372 | 1211 ms; 1183 ms renderer wait |
| 14:00:22.917 | XMA cumulative | 4259 hits / 1741 misses (6000 requests) |
| 14:03:12.341 | Frame 9868 | 2505 ms; 0 ms renderer wait; 2468 ms other-thread wait; recorder last-frame 2497.7 ms |
| 14:03:15.319 | Audio | 176 gaps; 5339 ms silence; 874 blocks; mixer maximum 2498.9 ms |
| 14:06:05.763 | Audio | 358 gaps; 5680 ms silence; 810 blocks; mixer mean 12.35 ms |
| 14:09:36.144 | Audio | 524 gaps; 4789 ms silence; 977 blocks |
| 14:10:16.410 | Audio | 474 gaps; 5739 ms silence; 799 blocks; mixer mean 12.76 ms |
| 14:10:37.379 | XMA cumulative | 26007 ready / 5993 on-demand opens (32000 requests; 18.73% misses) |
| 14:10:34.163 | Texture memory | 167/384 MB; pressure=false; zero allocation failures; 4038 evictions; 988 MB direct-memory free extent |

The nominal output target is 1875 blocks per 10 s. The 799-block window produced 42.61% of that target; 5739 ms silence was separately measured by the output driver. The 13:57:34.913 report contains 13033 submitted frames because counters are exchanged only on gap-bearing windows; do not treat that first figure as a ten-second throughput sample. Mixer callback means are elapsed durations, not necessarily CPU execution time; inspect instrumentation. The 2.5-second simultaneous recorder and mixer spikes suggest a shared stall but do not identify the cause. Several other hitches show renderer waits, while others show guest-thread waits; distinguish these pathways. The memory snapshots do not establish a texture-budget exhaustion problem. Surface alias, first-unwritten-resolve and missing shader archive diagnostics warrant separate graphics investigation; no causal relation to LOD or radar has been proven. The `Too few processor cores` warning must be traced to its local implementation; the process mask shows seven available CPU bits, not proof of a physical core shortage. The font atlas warning includes a host build path; sanitize it before sharing. The `cache:` and `cache1:` messages and absent DLC/multiplayer are not established causes of the observed single-player stutter.

### XMA-001 — proposed, not executed

Keep the exact same effective config for A/B (including 48 audio credits if using this log as reference), or restore baseline for both and capture a new control. Use the same scene, same save, 60–120 s measured after warmup, ideally three repetitions. Preserve Build 001 binaries and source diff. Increase only `kReady` from 3 to 8 in `glue/rexglue-sdk-main/src/audio/xma_context.cpp`. Build incrementally in the existing configured Ninja tree with `cmake --build ... --target gta4 --parallel 1`; package into a separate output directory. Measure incremental pool misses (difference of cumulative counters), silence duration per measured interval, submitted blocks, hitch counts, and memory. The pool worker still has to create every decoder and free retired contexts; a deeper pool may only buffer bursts, consume more memory, or increase contention. Do not claim a fix or merge if no repeatable improvement. Check package and save safety before installation; retain rollback package. Separately inspect scheduler warning and mixer callback instrumentation before altering affinity or timing. No experimental build or patch applied by the assistant.


## XMA-001 — Build 002 compiled (2026-12-01)

The tester showed the source backup and a one-line diff at `glue/rexglue-sdk-main/src/audio/xma_context.cpp`: `static constexpr size_t kReady = 3;` changed to `8`. The existing CMake/Ninja tree was built with `cmake --build "$ROOT/build" --target gta4 --parallel 1`. Output showed recompilation of `xma_context.cpp.obj`, relinking `librexruntime.a`, relinking `gta4` and `create-fself: gta4 -> eboot.bin`. Ten C++ warnings (unused parameters/function, missing field initializer) and an unused `-pthread` link argument were printed; no build error was shown. The binary hashes, package validation, installation, and runtime results remain pending. No source changes beyond the displayed diff were independently verified.

Next: preserve the two binaries and patch, verify the local stub hashes against Build 001, build a separate `package-002`, compare staged eboot to the saved Build 002 eboot, retain the original package and back up saves/config before installing. Keep the effective AUDIO-001 configuration (48 credits, default affinity) for both sides of a matched test, or capture a new Build 001 reference using the original baseline settings. Evaluate incremental XMA misses, audio silence and frame hitches, not just FPS. No performance fix has yet been demonstrated.


## XMA-001 — Build 002 package validated (2026-12-01)

The tester preserved the ELF (152 MiB displayed), EBOOT (135 MiB displayed), and one-line patch. Package generation completed in `output/package-002`; the package script reported 27 game-free entries and the validator output contains 28 `[OK]` results. The `cmp` between preserved and staged EBOOT printed no differences. The package is 141 MiB displayed, with a `GTA4.pkg` symlink to `IV0000-LBTY00001_00-GTA4PS4000000000.pkg`.

Reported local SHA-256 values:

| Artifact | SHA-256 |
|---|---|
| ELF | `3514a0ffb61554060661fd0a8d381911879ff9677715aa2a129b0998be058184` |
| EBOOT | `24436c4dcfc4c756e7af3252ec93abd8112a153e3f1e66c98d28d7e355a5d7dc` |
| PKG | `18be560fc125b4293cfc5365c06af51eac66951326fbbad96971796c10d52b3b` |

The package command reused the Build 001 local PRX provenance overrides. These are tester-reported hashes and validation results, not independent verification of the binary bytes by the assistant. Installation and runtime performance remain unverified. Preserve both packages, back up saves and config before replacement, and use the same effective AUDIO-001 config (48 audio credits, renderer mask 0x5f, audio core 5) for the A/B trial. The prior AUDIO-001 reference is exploratory; a matched repeated control is still necessary. No upstream submission or proven fix.


## XMA-001 — Build 002 first console gameplay (2026-12-01)

The tester reports successful launch after package replacement, with 17–27 FPS in the cutscene and 19–26 FPS during interactive gameplay. Textures were reported OK in gameplay. Intermittent audio breakup and short image freezes persist; the minimap still shows the arrow without map details. These ranges are observations, not instrumented averages or matched measurements. No screenshot, matching Build 002 runtime log, effective audio queue/affinity settings, or independent installed EBOOT hash has been supplied for this step. The previous distant box-like geometry was not reported in this gameplay test; no causal attribution to the XMA change is justified.

Disposition: runtime smoke test passed by tester report; audio fix not demonstrated; pool-capacity effectiveness pending telemetry. Compare the cumulative ready/miss counters using differences over matched windows, not totals from different scene durations. The prior Build 001 AUDIO-001 reference reached 26,007 ready and 5,993 on-demand opens in 32,000 requests (18.7% misses). Confirm queue depth, affinity and full config match before comparing, and capture audio silence, submitted blocks and hitches over repeatable scenes. If the pool miss rate decreases without better audio, report the limited result rather than calling it a fix. Keep both binaries and the one-line experimental diff; no upstream submission.


## XMA-001 — Build 002 runtime telemetry (2026-12-01)

Source: tester-pasted runtime log, console clock 14:25:17.774–14:33:22.558. The effective audio queue was 48 blocks (256 ms), audio core 5, renderer/others mask 0x5f, process mask 0x7f. One affinity failure was reported after initial assignment. The full effective config and installed EBOOT hash were not independently verified. Gameplay was reported at 19–26 FPS, with textures OK, intermittent freezes/audio breakup, and missing map details.

### Decoder pool

| Cumulative requests | Ready | Opened on demand | Miss rate |
|---:|---:|---:|---:|
| 2,000 | 1,746 | 254 | 12.70% |
| 4,000 | 3,463 | 537 | 13.43% |
| 6,000 | 5,247 | 753 | 12.55% |
| 8,000 | 7,006 | 994 | 12.43% |
| 10,000 | 8,886 | 1,114 | 11.14% |

Earlier Build 001 FAT-001 at 10,000 requests had 2,475 misses (24.75%, different queue setting). The closer Build 001 AUDIO-001 reference with 48 credits had 5,993/32,000 misses (18.73%). Build 002's observed miss rate is lower than both, but different routes, durations, demand mixes and lack of repeats prevent causal attribution or a performance claim. Counters are cumulative, not independent samples.

### Audio

Manual transcription of the 40 consecutive gap-report windows ending 14:26:46.537 through 14:33:16.808, excluding the first mixed-startup report: 9,272 gap events, 115,633 ms reported silence across nominal 400 seconds (28.91%), 53,318 submitted blocks (71.09% of the nominal 75,000 target), median 221 gap events and 2,909.5 ms silence per window. Weighted mean of reported callback averages approximately 7.48 ms (weighted by submitted/callback counts). Reported per-window callback means range 5.61–9.96 ms. These are transcribed diagnostic counters, not an independently captured audio trace or CPU profile; timing drift and counter semantics apply. Worst reported silence in this excerpt was 4,661 ms (361 gaps, 1,001 submitted blocks) at 14:32:46.745. Largest reported callback maximum was 592.7 ms at 14:30:46.603. A deeper queue has not eliminated sustained starvation.

### Graphics and scheduling

Frame 2372: 1,149 ms total, 1,117 ms renderer wait (14:27:13.469). Frame 1929: 601 ms total, recorder last-frame work 590.8 ms (14:26:56.042). Frame 7658: 617 ms total, 0 ms renderer wait, 4 ms other-thread wait (14:30:43.579); unresolved attribution. Frame 8966: 351 ms total, recorder last-frame work 339.1 ms. Texture usage peaked at 172 MB of 384 MB in the supplied snapshots; no reported pressure, allocation retries or failures. Surface-address alias and first-unwritten-resolve diagnostics recur, including 64x64 surfaces around 14:32:59; no demonstrated link to radar. Guest nanosleep(1 us) averaged 1078 us; repeated processor-core warnings require source inspection rather than changing scheduler parameters blindly. Wait counters are not CPU utilization.

Disposition: Build 002 smoke test passed, pool hit-rate observation promising, audio and minimap unresolved. Do not increase queue or pool again before controlled A/B and source audit. Keep current binaries and experimental patch; compare Build 001 and Build 002 with identical effective config and repeated scene. Inspect producer/callback timing, guest scheduling warning and existing CPU sampler instrumentation; measure profiling overhead before interpreting samples. No upstream submission or confirmed performance fix.


## Source audit — audio scheduling and diagnostic counters (2026-12-01)

The tester supplied local source excerpts from `audio_system.cpp`, `ps5_diag.cpp`, `xthread.cpp`, `threading_ps4.cpp`, and `ps5_audio_driver.cpp`.

- `ps4_audio_thread_priority` defaults to 0 (leave unchanged); the documented PS4 scale is 256 highest, 700 normal, 767 lowest. `Ps4RaiseAudioThreadPriority` calls `scePthreadSetprio` and logs the previous value, requested value and return code. The supplied excerpt confirms the worker call; the game mixer call site still needs confirmation.
- The existing `ps4_audio_core` layout reserves core 5 by default, with masks for registered renderer and other threads. The implementation records `applied_mask` before checking the affinity call result; a failed attempt may therefore not be retried for an unchanged mask. Failure reason and affected thread remain unknown.
- The guest callback wall-clock measurement wraps `function_dispatcher_->Execute`; it includes time spent inside guest code and any waits/preemption there, but not the preceding worker semaphore wait. It is not an exclusive CPU-time measurement.
- The driver consumes 256-sample blocks at 48 kHz, with silence when the queue is empty. In `OutputThread`, the submitted/callback/sleep counters are exchanged only inside `if (gaps)`, while the gap and output-window counters reset every 1875 output iterations. After a gap-free window, the next warning can include accumulated counts from earlier windows. This explains why the first warning can report 11211 callbacks; later consecutive warning windows are more useful. A diagnostic-only fix should reset counters at every reporting boundary, including gap-free ones.
- `XThread::SetActiveCpu` emits the processor-count warning when `logical_processor_count() < 6`. The separate affinity log reports mask 0x7f; inspect the implementation of `logical_processor_count()` and effective masks before treating the warning as physical CPU shortage.

Proposed next experiment PRIORITY-001 (not executed): keep Build 002, current queue and affinity settings, change only `ps4_audio_thread_priority` from effective default 0 to 650 (moderate requested elevation relative to documented normal 700). Capture priority return codes, audio gaps/silence and frame times over a repeatable route; compare with a repeated control. Revert if audio or graphics deteriorates. Existing source comments report a prior ~25% FPS tradeoff when raising audio priority, so no benefit is guaranteed. No upstream code fix or submission.


## PRIORITY-001 — first cutscene observation (2026-12-01)

Following the proposed configuration-only change to `ps4_audio_thread_priority = 650` on Build 002 (XMA target 8, intended 48 audio credits), the tester reports substantially smoother sound, with only occasional breakup. Cutscene FPS was observed between 21 and 27, with no noticeable FPS drops; short visual freezes remain. Earlier Build 002 cutscene observations were 17–27 FPS with persistent audio breakup. This is a promising subjective observation, not a matched benchmark or proof of causation. The effective priority, previous actual priority, API return codes, other settings, gameplay results and corresponding telemetry have not yet been supplied. Keep the profile unchanged for the next gameplay test. Capture priority messages, consecutive audio reporting windows, submitted blocks, silence duration, hitch durations and decoder counters; compare against an otherwise identical control with priority 0 and repeat. Do not increase priority or modify affinity yet. No confirmed fix or upstream submission.


## PRIORITY-001 — interactive gameplay follow-up (2026-12-01)

The tester reports noticeably smoother interactive gameplay and generally lighter-feeling movement, with occasional remaining audio breakup and visual stutter. This follows the cutscene observation at 21–27 FPS; no new gameplay FPS range or instrumented frame timing was supplied. The report supports continuing with the current profile as a candidate reference, not declaring a fix or a measured speedup. Minimap and texture status were not explicitly rechecked in this report.

Next capture the complete matching runtime log and exact console native.toml before any additional changes. Verify the requested priority of 650, actual prior priority and API return codes; retain current binary and config. Compare consecutive gap-bearing windows, silence duration, submitted blocks, XMA pool misses and frame hitches against Build 002 before the priority change, excluding startup/mixed counter windows. A matched repeated route with priority 0 vs 650 is required before attributing improvements to the priority change. Inspect renderer/guest-thread waits and recorder timing separately; no new profiling or source change has been made. No upstream submission.


## PRIORITY-001 — runtime telemetry (2026-12-01)

Source: tester-pasted log, console clock 15:07:53.421–15:17:03.184. Build 002 is the reported installed binary; the full effective native.toml and installed EBOOT hash have not independently been captured. Both worker and game mixing threads report successful priority changes from 700 to 650 (result 0x0), at 15:07:55.170 and 15:08:12.217 respectively. Queue depth is confirmed at 48 blocks (256 ms), process mask 0x7f, audio core 5, renderer/other mask 0x5f. One later affinity failure remains unexplained. The tester reported smoother audio and gameplay, with cutscene FPS 21–27 and remaining image freezes. No new gameplay FPS range was reported.

### Audio comparison (exploratory)

Manual transcription of 40 consecutive gap reports, from 15:09:22.181 through 15:15:53.417, excludes the first accumulated startup report (11265 callbacks). Compared against 40 consecutive Build 002 pre-priority reports already recorded above:

| Metric | Build 002 pre-priority | PRIORITY-001 |
|---|---:|---:|
| Nominal reported duration | 400 s | 400 s |
| Gap events | 9272 | 7905 |
| Reported silence | 115633 ms | 53662 ms |
| Median silence per report | 2909.5 ms | 1056 ms |
| Submitted blocks | 53318 | 64933 |
| Nominal target coverage (75000 blocks) | 71.09% | 86.58% |
| Callback-count-weighted mean of reported callback durations | ~7.48 ms | ~6.14 ms |

Observed silence decreased 53.59% between these selected report sequences. This is not a matched A/B benchmark: scene timing, routes, activity, potential config drift, and instrumentation semantics limit attribution. Callback wall time includes guest waits/preemption; target coverage uses nominal rather than exact elapsed time. No pure CPU-time speedup is inferred. No assertion is made that the entire session had the same silence rate. Gap events count transitions and are not missing-block counts.

The first 28 consecutive reports (ending 15:13:52.923) contained 22783 ms silence, 48191 submitted blocks (91.79% nominal coverage), and weighted mean 5.78 ms; the next 12 (ending 15:15:53.417) contained 30879 ms silence, 16742 submitted blocks (74.41%), and weighted mean 7.18 ms. Worst reported silence was 3328 ms with 490 gaps, 1251 submitted blocks and 8.03 ms mean at 15:15:43.376. Maximum callback duration was 1030.5 ms at 15:14:43.071. A 1116 ms hitch (frame 9074 at 15:14:39.662) preceded that report, but causality is unresolved. After the last audio-gap warning, logs continue through 15:17:03 with audio event counts near 1875 per 10 s and almost unchanged scene statistics. This may reflect pause or idle state; confirm tester activity before interpreting the absence of warnings as gameplay recovery.

The XMA pool reached 13077 ready hits / 923 on-demand opens at 14000 cumulative requests (6.59% misses); at the shared 10000-request milestone, 9181/819 (8.19% misses) versus pre-priority 8886/1114 (11.14%). Different workloads prevent causal attribution to priority or a direct performance claim.

### Rendering and remaining stalls

Frame 2372: 1239 ms total, 1210 ms renderer wait, recorder last-frame work 1232.1 ms. The same frame index was previously a major hitch in FAT-001 (965 ms) and Build 002 pre-priority (1149 ms); useful reproducible investigation point, not proof of identical scene or a single cause. Frame 4962: 553 ms total, 9 ms renderer wait, 16 ms other-thread wait; remainder unresolved. Frame 9074: 1116 ms, zero renderer wait, 54 ms other-thread wait, recorder last-frame work 50.1 ms; remainder unresolved. Frame 9678: 314 ms total, 280 ms other-thread wait. Frame 10434: 276 ms total, 243 ms renderer wait, recorder last-frame work 280.8 ms. Numerous later hitches at multiples of 120 frames warrant inspecting periodic renderer work and reporting selection; no periodic root cause established. Recorder and guest wait measures overlap and must not be added as exclusive times.

Frame 8625 recorded 1860 draws (135 water, 122 environment, 1603 other), a heavy scene around the later audio degradation. Peak sampled texture usage 175/384 MB; no sampled pressure, allocation retries or failures, minimum reported direct-memory free extent 870 MB. No evidence of texture-budget exhaustion in these snapshots; no conclusion about bandwidth or other memory costs. Surface aliases recur, including 64x64 color/depth surfaces around 15:14:46 and subsequent color surfaces. Radar link remains unproven. Fonts fall back to stock; no correction made.

Disposition: successful application of configured audio priority, promising measured association and perceived improvement; not a verified fix or justified default change. Preserve current profile/binary, obtain exact native.toml, confirm what happened around 15:14 and whether paused after 15:16, then inspect the existing hitch and frame-timeline instrumentation before a short targeted profiling run. A repeatable 0 vs 650 priority A/B on the same Build 002, same config/route and multiple repeats remains required. No new source edits, build or upstream submission in this step.


## RENDER-001 — source audit and saved console configuration (2026-12-01)

The tester downloaded the current 2302-byte console native.toml to `experiments/RENDER-001/native.baseline.toml`. It confirms priority 650, audio credits 48, draw distance 0.35, shadow distance and all four density factors 0.5, FXAA, motion blur off, shadow minimum indices 1000, frame cap 30, environment reflection interval 4, water interval 2, shadow interval 2, GPU arena 1536 MiB, texture budget 384 MB, GPU detile off, cache device off, log level warn, CPU sampler off and frame timeline off. No explicit renderer affinity override is present; the previous log confirms renderer/other mask 0x5f and audio core 5. This is a post-run config capture, not independent verification of the executable or a matched A/B. Preserve it as the candidate reference.

Local `graphics_system.cpp` confirms that the existing frame timeline uses CLOCK_MONOTONIC and a 64-entry ring of atomic stage timestamps. Each log entry contains `frame:guest_ns,worker_present,worker_handoff,recorder_start,queue_submit,publish_end`; the last five values are microsecond offsets from guest present, and -1 denotes a missing stage. Eight entries are emitted per warning line on PS4, after publish. Stage markers include guest Present, worker handoff, recorder start, queue submit and publish end. Queue submit is not GPU completion; timeline intervals are wall-clock intervals and can include scheduling or waits. Guest-present intervals can be measured between consecutive frame IDs, and differences between valid stage offsets can isolate pipeline phases. Missing or mismatched entries must not be treated as zero. The hitch log only records frames >100 ms, after 600 presents, at most once per second; it is not a complete hitch count or a frame-time distribution. Its recorder value refers to the last recorded frame rather than necessarily the same submitted frame.

Historical upstream notes `ps4/RENDERER-REWORK-SCOPE.md` (Nov 4–5) report no FPS gain from fast memcmp or spin locks, despite lower capture costs; renderer affinity 0x0f also did not improve per-draw recorder time (CXIV). Prior CXIII timings showed about 41 ms recorder CPU work at roughly 1350 draws, with nearly zero GPU/output-image waits in that particular historical run. The proposed larger worker/recorder rework was not pursued in that report because the guest render thread would become the bottleneck, with estimated gains of only 2–3 FPS. Those historical measurements are not measurements of our current binary. The earlier radar defect is also documented upstream.

Proposed RENDER-001: same Build 002 and exact saved native.toml, toggle only `gta4_native_frame_timeline = true`, retain warning logs and disable CPU sampler/capture split. Record opening cutscene and transition to driving, including frame 2372 if reached, and a short repeatable driving segment. Keep original logs and record scene boundaries. Download the entire corresponding log (including rotated parts if needed), then restore the saved config with game closed. Compare per-frame intervals and stage differences with hitch records, accounting for profiling overhead. Inspect `ps4 recorder split` only in a later separate run if the timeline localizes the problem to recorder work; source comments explicitly mention instrumentation cost. No source modification, profiling run or new build yet; no confirmed root cause or upstream submission.


## RENDER-001 — configuration deployed and positive console smoke test (2026-12-01)

The tester provided a unified diff showing exactly one change from the saved candidate config: `gta4_native_frame_timeline = false` to `true`. FTP upload of the 2301-byte config to the console completed successfully. No new source edit or executable build was reported for this trial. Build 002 with the XMA pool experiment and the saved PRIORITY-001 profile (650 priority, 48 audio credits, 0.35 draw distance, default renderer affinity, 30 FPS cap) is the intended reference; the next runtime log should verify effective settings.

Reported console observations:

| Area | Result |
|---|---|
| Opening cutscene | 24–31 FPS observed; slight visual freezes remain. |
| Gameplay | 21–29 FPS observed; occasional rendering/FPS drops. |
| Audio | Tester reports excellent audio with no noticed breakup during this run. |
| Vehicle radio | Audible and working according to tester. |
| Minimap/radar | Arrow visible, map/route still missing; unresolved. |

The tester described this session as substantially smoother than earlier tests. The FPS values are observed ranges, not measured averages, percentiles or a matched benchmark. A displayed 31 FPS is a tester observation, not evidence that the configured 30 FPS cap was changed. Audio improvement is subjective pending the matching full log; no objective zero-underrun claim. The timeline toggle enables diagnostics and is not established as a performance or audio fix. Session duration, exact scene boundaries, runtime counters, effective binary identity and repeatability remain unverified. Earlier priority and XMA changes are plausible contributors, not independently established causes of the improvement.

Disposition: preserve the existing binary and both RENDER-001 config files. Collect the full matching console log (all rotated parts if needed), noting cutscene/gameplay and any stationary or paused intervals. Inspect frame timeline and audio reports before any further changes. Restore the saved timeline-off profile after profiling and repeat the same route to assess overhead and reproducibility. Investigate radar separately, without altering audio or graphics settings at the same time. No upstream submission and no validated code fix yet.

## RENDER-001 — complete runtime log and frame-stage analysis (2026-12-01)

Source: tester-provided 2,119-line log (715,180 characters as decoded), console clock 15:54:59.222–16:03:14.461. 10,672 contiguous unique timeline frame IDs (1–10672). Both audio thread priority changes 700 -> 650 returned 0x0; 48 credits (256 ms), audio core 5 and renderer/other masks 0x5f confirmed. One subsequent affinity failure persists. No installed binary hash verification or scene boundary labels. The timeline-only config experiment is not a demonstrated optimization.

### Audio telemetry versus perceived improvement

The tester reported no audible breakup and working vehicle radio. However, 41 gap warnings are present. Excluding the first accumulated startup warning (13,093 submitted blocks), 40 consecutive nominal 10-second reports (15:56:38.39–16:03:09.70) contain 7,689 gap events, 51,562 ms silence, 65,332 submitted blocks (87.11% of nominal 75,000), median silence 936 ms, and callback-count-weighted mean of reported callback durations 6.106 ms. PRIORITY-001's corresponding selected sequence contained 53,662 ms silence, 64,933 blocks, median 1,056 ms and weighted mean ~6.14 ms. The observed silence reduction is 3.91%, not a controlled speedup. Different workloads and instrumentation overhead preclude attribution.

First 27 of those windows: 19,014 ms silence, 47,060 submitted blocks (92.96% nominal coverage), weighted mean 5.71 ms. Final 13: 32,548 ms silence, 18,272 blocks (74.96%), weighted mean 7.12 ms. Worst report at 16:02:49.64: 3,269 ms silence, 462 gaps, 1,262 blocks, mean 7.92 ms, max 79.2 ms. Audio is not objectively fixed. No equivalence between gap events and missing frames. XMA pool cumulative counters: 1,735/265 at 2,000 requests, 8,953/1,047 at 10,000, 10,908/1,092 at 12,000 (9.10% misses). PRIORITY-001 had 8.19% misses at 10,000; workload differences apply. Late audio degradation despite lower incremental pool misses reinforces that pool misses alone cannot explain the audio problem.

### Frame intervals and pipeline timing

Using the local source-confirmed timeline schema documented above, subtract adjacent guest-present timestamps (ns) for contiguous frame IDs. The following is guest-present cadence, not necessarily unique displayed frames or GPU completion. Scene boundaries are unlabelled; ranges are analytical choices, not confirmed cutscene/gameplay boundaries.

| Frame IDs (inclusive) | Guest-present rate | Median interval | P95 | P99 |
|---|---:|---:|---:|---:|
| 1400–10672 | 22.29/s | 38.89 ms | 86.32 ms | 140.42 ms |
| 1400–4800 | 25.17/s | 33.58 ms | 82.54 ms | 135.63 ms |
| 4800–8500 | 22.10/s | 39.97 ms | 83.07 ms | 130.12 ms |
| 8500–10672 | 19.13/s | 45.79 ms | 96.12 ms | 154.48 ms |

For frames 1400–10672, 312/9272 intervals exceed 100 ms. There are 191 throttled hitch log lines (median 122 ms; 164/191 have other-thread wait > half the logged duration; 18/191 have renderer wait > half). These counts do not represent the same population. The maximum logged hitch is 1094 ms at frame 2372, vs 1239 ms in PRIORITY-001 (11.7% lower observed maximum). Frame 2370's recorder-start to queue-submit interval is 1095.771 ms (1104632-8861 us), frame 2371's worker-present to handoff interval is 1068.565 ms (1068735-170 us), and guest-present interval from frame 2371 to 2372 is 1093.967 ms. This identifies a preceding recorder-phase stall and downstream handoff delay at the recurrent frame index; does not establish which operation inside the phase was responsible or GPU vs CPU ownership. No addition of overlapping durations. The median recorder-start to submit interval for frames 1400–10672 is 34.464 ms, P95 49.874 ms; late segment median 40.115 ms. This is elapsed time, not pure CPU execution.

### Memory and minimap

35 memory snapshots: maximum 179/384 MB texture use, no pressure/retries/failures, minimum direct-memory free extent 601 MB. 27 surface-address-alias-create diagnostics, including 64x64 color/depth at 16:01:57 and later color aliases. Minimap/route remains missing per tester; the diagnostics do not establish a causal link. No memory-budget change proposed.

Disposition: retain Build 002 and priority 650 as candidate, but do not claim audio solved. Restore saved RENDER-001 timeline-off config after game exit and repeat identical route, capture exact scene boundaries and log (RENDER-002 control). Preserve both configs and current build. Inspect existing recorder split instrumentation and radar/resolve/surface-alias source before new changes. A diagnostic toggle may alter timing; no causal conclusion from the comparison. No new compilation, source edit, fork or PR submission.


## RENDER-002 — control configuration restored; radar source discovery (2026-12-01)

The tester successfully uploaded the saved 2302-byte `experiments/RENDER-001/native.baseline.toml` via FTP. This restores the intended timeline-off reference while retaining priority 650 and 48 audio credits. Effective runtime settings and repeatability still require a new console log. No new executable build or source modification was reported.

Local git grep identified the existing `ps4_capture_split` boolean (default false) at `graphics_system.cpp:180`, timer implementation around 4160–4332, bounded HUD/radar diagnostic description at 557, surface alias diagnostic at 22844, radar-phase/fan trace around 35608–35724, legacy radar draw diagnostics around 35724–35824, and implicit radar attachment clear diagnostics around 37175–37181. Exact paths are under `glue/rexglue-sdk-main/src/graphics/gta4_native/`. Historical upstream handoff lines 422, 440–441 and 484–499 explicitly document the missing radar/route, nine radar-phase DrawPrimitiveUp commands per frame and realized textures. These are historical observations, not evidence that the current runtime has the same draw states. The visible arrow with missing map/route is consistent with the known defect. No causal relationship to surface alias warnings has been established.

Next steps: first repeat the timeline-off control along the same route and record scene boundaries and audio/FPS symptoms. Inspect the exact HUD trace declaration, gating, draw-state logging, and historical radar notes. Then run an isolated RADAR-001 diagnostic with the existing HUD trace enabled only if its local declaration and PS4 path are verified; keep audio settings and other profiling flags unchanged. Collect a short active gameplay trace with radar visible and compare the full pause map separately. Restore the reference config after collecting logs. Recorder split is a separate experiment; source notes acknowledge measurement overhead. Do not change blend, stencil, surface alias handling or GPU detile based on grep results alone. No root cause or validated radar fix, no fork/PR published.


## RADAR-001 — existing PS4 HUD trace verified (2026-12-01)

The tester supplied local source excerpts from `graphics_system.cpp:540–570`, `35595–35725`, `37155–37205` and `ps4/HANDOFF-2026-11-02.md:410–455`. `ps5_hud_trace` is a boolean CVAR defaulting to false, with a diagnostic branch explicitly compiled for PS4 and PS5; PS4 emits `ps5 hud:` warnings. The trace records radar-phase draws, triangle fans, sky and selected 256x256 targets: initial 40 observations per category and short periodic bursts (frame modulo 600 < 3). Fields include primitive/count, shader and constant hashes, depth/stencil, blend, color-write mask, alpha test, culling, scissor/viewport, targets, texture metadata and first payload words, guest memory probes and first two draw-up vertex words. The source probes texture base and +/- 4096 bytes without visible bounds checks in the excerpt; diagnostic overhead and potential invalid access warrant a short test, with rollback if instability occurs. The legacy `gta4-native-radar-draw` trace is separately gated by `legacy_diagnostics`; enabling HUD trace alone does not guarantee those records.

The separate `gta4-native-radar-clear` warning occurs when a radar-phase color attachment is active but `HasCurrentPlacementContent` (or `presenter_written`) reports it uninitialized. Load op is CLEAR in that case; clear alpha is 1.0. The event is bounded to the first 64 and every 4096th thereafter. An opaque-black clear is a lead, not proof of erroneous clearing: initialization may legitimately require it. Historical handoff reports nine realized radar-phase DrawPrimitiveUp commands per frame, invisible map, and the PS5 E0 address-offset fix not applying to PS4 (historically offset zero). The defect predates our changes. Do not transplant that offset fix or disable stencil/clears globally.

Proposed RADAR-001: preserve the RENDER-002 timeline-off reference and current Build 002 candidate (XMA depth 8, priority 650, queue 48). If not already done, repeat a short uninstrumented control first. Clone the saved `experiments/RENDER-001/native.baseline.toml` into `experiments/RADAR-001/`, set only `ps5_hud_trace = true` (add if absent, replace if present, avoid duplicate keys), verify diff, upload with game closed. In active gameplay observe the radar arrow, map background, route, health/armor arcs, then separately open full pause map and set waypoint if available; capture about 30–60 seconds of active gameplay before closing. Preserve full runtime log locally and extract `ps5 hud: radar`, `ps5 hud: fan`, `gta4-native-radar-clear`, `gta4-native-radar-draw`, and `surface-address-alias-create` records, with frame/command identifiers retained. No trace or clear warning alone proves a rendering fault. Do not publish raw logs containing private paths or guest payload words. Restore exact reference TOML after test; no recompile, source edits or additional timers. RADAR-001 runtime pending, timeline-off repeatability still pending, no radar fix or upstream submission.


## RADAR-001 — runtime observations (2026-12-01)

The tester reports clean audio, good gameplay and only minor image freezes, with the HUD diagnostic experiment following restoration of the frame-timeline-disabled baseline. The full pause-menu map opens and zooms normally; the in-game minimap still displays only the player arrow, with no other details. This is a second subjective report of improved audio, now with frame timeline disabled; telemetry from this run has not been supplied. The precise active HUD trace setting and successful diagnostic output remain to be confirmed from the log. No new FPS measurement was supplied.

The working pause map narrows the investigation to differences in the minimap/HUD rendering path, but does not establish that all radar-specific assets are correct or that stencil is the cause. No source change is proposed yet. Collect the full RADAR-001 log, including ordinary and dropped-draw HUD traces, implicit clears and surface aliases. Correlate frame and command indices, shader hashes, triangle topology, stencil/depth state, color write masks, alpha/blend, texture capture and render target identity. Compare normal gameplay with pause-map rendering. Keep the existing priority, XMA pool and buffer intact. A successful map zoom is not evidence that a GPS route was successfully set; explicitly test manual waypoint and route display if needed.

## RADAR-001 — runtime trace analysis (2026-12-01)

Status: diagnostic capture completed; defect still reproduced; no source correction applied.

The supplied 6,166-line log contains 94 `ps5 hud: radar` records and 456
`ps5 hud: fan` records in the 231 x 227 radar viewport (92,804). These are
sampled diagnostic records, not counts of every draw in the session. All
94 radar records share the same shader pair, four-vertex geometry, viewport
and RGB write mask (`cwm=7`). Captured 512 x 512 map-tile payloads are present;
this does not prove that uploaded images or shader samples are correct.
Stencil is disabled on those 94 records.

450 of the 456 fan records in that viewport bind texture handle `40079DA0`,
guest format 6, dimensions 32 x 32, payload length 4096, guest base
`1FBF9000`. The logged first two payload words and first current memory word
are zero; the sampled word 4 KiB before the base is `FFFFFFFF` and the
sampled word 4 KiB after is zero. These are individual samples, not a full
texture dump. The earlier handoff explicitly says that the PS5 E0 offset
workaround does not apply on PS4. Do not introduce a global address offset
or force a white texture based on these samples alone.

Some mask-like fans have `cwm=8` while map draws have `cwm=7`, consistent
with separate alpha and RGB writes. Investigate the guest blend-factor
translation, color-write masks, texture format conversion and the
texture capture/address-resolution path. Destination-alpha dependency
is a hypothesis to verify against the actual blend decoder. No claim
that the texture is intended to be white or that the alpha mask is the
root cause has been established. The working full pause map and zoom
remain useful reproduction controls.

Performance: maximum reported hitch 931 ms (previous RENDER-001 maximum
1094 ms); texture usage peak 174 MB with a configured 384 MB budget.
These are descriptive observations of separate sessions, not controlled
performance improvements. Audio gap reports contain 33.347 s cumulative
reported silence, including initialization; excluding the first report,
34 reports total 33.288 s, with a callback-count-weighted mean of about
5.80 ms. Reports are conditional and some callback counts can span
multiple intervals, so this is not a session-wide silence fraction or
a fixed-duration benchmark. Subjective audio improvement persists but
telemetry does not establish a complete fix.

Next: inspect exact source paths and implementations before changing code.
Check the HUD trace site, color write mask and blend factor decoding,
guest texture format 6, capture and upload path, and existing PS4/PS5
address handling. Preserve the tested build and native.toml. A diagnostic
A/B experiment should change only one relevant behavior, scoped to the
radar, with a documented rollback. No upstream submission has been made.


## RADAR-002 — blend and alpha-mask investigation (2026-12-01)

Local grep output confirms guest blend factor values `kDstAlpha=10`,
`kOneMinusDstAlpha=11` (`include/rex/graphics/xenos.h:709–710`), native
Vulkan conversion references at `graphics_system.cpp:3062–3064`,
packed blend decoding in `native_fixed_function_policy.h` (destination
alpha field at bits 24–28), and pipeline attachment conversion at
`graphics_system.cpp:24047`. The complete decoder and conversion switches
have not yet been inspected; the existence of these references does not
establish a correct runtime blend state. Guest texture format 6 is
`k_8_8_8_8` (`xenos.h:451`). The texture swizzle policy, texture-specific
branches near lines 6564 and 40237, and `PhysicalHostOffset` implementation
are candidates for source inspection. Historical PS4 handoff again
explicitly rules out copying the PS5 E0 offset workaround blindly.

Re-examination of RADAR-001 at frame 9000 provides a concrete sequence:

| Command indices (sampled) | Guest packed blend | Color mask | Stage 0 |
|---|---|---|---|
| 849, 853 | `00010001` | 8 (alpha) | 32x32 format 6, handle 40079DA0 |
| 857 | `0B0A0B0A` | 7 (RGB) | same |
| 859, 864 | `00010001` | 8 | same |
| 869, 872, 875, 878, 881, 884, 887, 890, 893 | `010A010A` | 7 | nine 512x512 map tiles, format 18 |
| 895–964 | `0B0A0B0A` | 7 | 32x32 format 6, same handle |
| 968 | `07060706` | F | 32x32 format 20 |

All listed draws share VS `672D97058AC7790B` and PS
`D72B5CF469E02C54`; the viewport is 92,804 / 231x227. The 32x32
format-6 texture's initial captured words and current base sample are zero;
a neighboring word 4 KiB earlier is all ones. These samples neither show
all pixels nor establish the expected texture color or correct address.
No `gta4-native-radar-clear` record was found in the supplied log. That
weakens the specific logged implicit-clear hypothesis, but does not rule
out attachment lifetime or alpha preservation problems. The trace does
not prove that these draws reached GPU execution or produced fragments.

Subject to checking the decoder and enum, the map blend appears to use
source factor DST_ALPHA and destination factor ONE; mask draws appear to
write source alpha, and later RGB draws appear to combine DST_ALPHA and
ONE_MINUS_DST_ALPHA. If destination alpha is zero, map RGB contribution
would be suppressed under this interpretation. The hypothesis is testable
but not yet proven; check decoded factors, effective attachment format,
color mask, pipeline-key state, triangle fan handling and mask upload.

Next: read exact native blend decoder, factor conversion, blend pipeline
key and attachment construction; inspect the 32-bit texture special cases,
format conversion and swizzle policy; inspect guest memory offset code
and HUD draw skip logic. Do not globally modify blend or guest addressing.
If those implementations are consistent, design an isolated PS4-only
radar draw diagnostic override (source factor ONE for the map draws only,
not the mask or all triangle fans), with baseline and rollback and explicit
pipeline key consistency. That would be a diagnostic test, not a shipping
fix; it may expose unmasked tiles. No patch or new runtime test yet.


## RADAR-002 — source review and proposed Build 003 RGB probe (2026-12-01)

The supplied local source confirms `DecodeNativeBlendControl` fields and
Xenos enum values. `ConvertBlendFactor` maps 10 to `VK_BLEND_FACTOR_DST_ALPHA`
and 11 to `VK_BLEND_FACTOR_ONE_MINUS_DST_ALPHA`. Attachment construction
uses the decoded `key.blend_controls` and `key.blend_enable_mask`; the key's
primary factors are derived after the blend-enable mask. No simple factor
mapping defect was found in this source review. The skip-invisible-draw
predicate does not classify the observed 010A010A blend as a no-op. This
does not establish that all draws survive other filters or rasterize.

The swizzle policy intentionally uses identity image views on PS4 by default
(the global guest swizzle had previously swapped vehicle light colors).
`PhysicalHostOffset` returns zero on PS4; do not blindly copy the PS5
4 KiB offset workaround. The texture special case near 40237 is a startup
GPU guard for a logo draw shape, not a radar-specific texture fix; its
shader pair matches the radar pair, so those hashes alone are not exclusive
radar identifiers. The 6530–6620 excerpt is virtual texture capture logic,
not the complete CPU capture/upload path.

`010A010A` decodes RGB as source times destination alpha plus destination
(one), ADD. Proposed `010A0001` decodes RGB as source times one plus
destination times zero, ADD; alpha factors are unchanged, as is the RGB-only
write mask. This intentionally overwrites existing RGB and may draw visible
unmasked tiles. Subsequent compositing may still hide them, so a negative
result does not disprove all alpha-related hypotheses.

Included `experiments/radar-002-probe.py` is a proposed local source patch
script, syntax checked as Python only. It requires unique source anchors,
backs up the current graphics source, preserves the existing XMA edit,
adds default-off PS4-only `ps4_radar_rgb_probe`, and applies the override
before `NativeBlendEnableMask` and the primary key factor derivation.
The gate uses user-pointer drawing, active RT0, raw and effective RGB-only
masks, exact packed blend and the observed viewport (92,804,231,227).
It is deliberately tied to the observed 1080p signature, not an explicit
render-phase or shader identity check. Other draws sharing this signature
could be affected; other HUD scales/resolutions may not match. The one-time
`[RADAR-002]` warning verifies the branch ran, not successful GPU output.

Build 003 is not yet compiled, packaged, installed or tested. Retain Build
002 and its configuration. Use incremental build, preserve ELF/eboot and
hashes, verify package contents, then A/B test the new binary with probe off
and on, keeping audio priority 650, 48 credits and draw distance 0.35.
Keep other diagnostics consistent. Check the radar, map zoom, route, other
HUD, and audio. Revert via config false or the saved original graphics file.
Do not publish this probe as a definitive fix. No GitHub action taken.


## RADAR-002 — Local patch application (2026-12-01)

Tester ran `python3 radar-002-probe.py` successfully after moving the script from Downloads to the project root. The emitted diff contains the PS4-only, default-off `ps4_radar_rgb_probe` cvar and a guarded key rewrite from `0x010A010A` to `0x010A0001`, before `NativeBlendEnableMask`. The predicate checks user-pointer draws, active attachment 0, guest and normalized RGB-only masks, original blend word and exact viewport (92,804,231,227). It does not check render phase or shader hash, so other matching draws remain possible. The one-time `[RADAR-002]` warning confirms the key rewrite, not successful GPU rendering. The script writes the original source and patch before changing the source. XMA source is not touched. Build 003 compilation and runtime validation remain pending. Test off/on using the same executable and baseline settings; a missing warning is inconclusive. Restore original source from the experiment backup if needed.

## RADAR-002 — Build 003 incremental compilation (2026-12-01)

Tester supplied the terminal output of `cmake --build "$ROOT/build" --target gta4 --parallel 1` with LLVM 19 environment and `pipefail`. Ninja rebuilt `graphics_system.cpp.obj`, linked `librexgpu-gta4-native.a`, and reported linking `glue/gta4-recomp/gta4; create-fself: gta4 -> eboot.bin`. The compiler emitted 53 warnings (including missing-field initializers, unused parameters/functions and a switch enum warning); the linker driver additionally warned that `-pthread` was unused. No error is visible, and the shell prompt returned. No separate exit status, executable inspection, hashes, package validation or console run were provided yet. Build 003 preserves the existing XMA source change by incremental build; binary verification remains pending.

Next: preserve ELF and eboot in output/build-003, hash them, package with the already validated local stub provenance, compare staged eboot with preserved eboot, and inspect the package validation report before transfer. Test the default-off probe and then enable it with otherwise identical configurations, after closing/relaunching the game. Record the one-time probe warning and visual result separately. Do not publish this probe as a fix.

## RADAR-002 — Build 003 packaging and verification (2026-12-01)
Tester reported preserved ELF (152 MiB) and eboot (135 MiB), and a 141 MiB package. The existing local stub hashes and isolated OpenSSL setup were reused. The package script reported 27 game-free entries; all 28 displayed validator checks were OK. `cmp` between the preserved eboot and staged eboot succeeded. The package log also reports the same eboot digest as the preserved copy.

SHA-256 (reported by tester):
```
83556a5b33957fc30b547d581c4b31e238f043fe5766d3004a2cfa9112d775ee  gta4
79dddb792fd9f81dec2de2bb3823d8978dc23787a795aff289655c9c6edb3ddd  eboot.bin
17d0c429531efecbfa7b1c9ada7522955bd587e129ddc24c6df38bb2f4dd6d17  IV0000-LBTY00001_00-GTA4PS4000000000.pkg
```

The package has the same content ID as previous builds. Installation/replacement is not yet verified. Preserve external game data, saves, baseline configuration and Build 002 artifacts. Do not overwrite installed package internals manually. A/B plan: use the preserved RENDER-001 baseline (timeline off), explicitly set `ps4_radar_rgb_probe = false` for A and `true` for B; keep HUD trace off for both (unless a subsequent diagnostic run requires it). Restart the title between runs, reproduce the same gameplay location and capture visual results and separate logs. The one-time warning confirms the key override, not rendering success. If the installer refuses an already-installed package, stop and inspect the error before removing anything. No radar fix or upstream publication claimed.


## RADAR-002 — Build 003: positive visual probe, incomplete radar and audio regression report (2026-12-01)

The tester supplied a photograph of active gameplay following the Build 003 A/B instructions and reported that the map appeared. The photograph visibly shows street tiles extending outside the circular radar outline, player arrow, yellow objective marker and north indicator. No route line is apparent, consistent with the tester's report. The overlay reads 22.0 FPS and 41 ms (instantaneous separate displayed metrics, not a session average). The tester reports a lower frame rate and slowed character voices, subjectively like half speed; vehicle music remains normal. No objective voice-rate measurement is available.

The observed outcome is consistent with the experimental RGB overwrite probe (packed blend 0x010A010A -> 0x010A0001): bypassing the destination-alpha dependency allows map tiles to be visible without the intended circular clipping. This is strong but provisional evidence for a composition problem. The probe changes both RGB factors, so it does not isolate the destination-alpha factor alone; the exact failing mask, shader, attachment, or later composition step is not established. The GPS route and health/armor arcs are not confirmed fixed. The photo does not prove which configuration was active, binary identity, or that the pipeline marker fired. No claim of an audio or FPS regression caused specifically by the patch is justified until controlled A/B and matching logs are obtained.

Next: preserve the current session log before reopening the game, verify the `[RADAR-002] PS4 radar RGB probe` marker and effective TOML, then upload the existing native-A.toml with the game closed. Repeat the same mission/scene, compare dialogue, radio, FPS, and radar, and retain a separate control log. Re-enable native-B.toml for a matched repeat if needed. Keep XMA pool 8, priority 650, 48 audio frames and all other settings unchanged. Do not ship this RGB overwrite as a fix; it draws beyond the circular mask and leaves GPS unresolved. If audio issues persist with the probe disabled, investigate independently. Do not publish raw photograph, private paths, game assets, or logs without review.


## RADAR-002 / Build 003 — runtime confirmation and audio correlation (2026-12-01)

Evidence: complete user-supplied 924-line console log, 17:04:41.549–17:14:58.015 (console clock; timezone unverified), plus prior gameplay photograph and subjective report. This is not a matched A/B run. The photo shows streets extending outside the circular boundary, the player arrow, yellow marker and north indicator; route still absent. User reports slow-sounding character voices, normal car radio, lower FPS.

- Line 570, 17:10:41.983: `[RADAR-002] PS4 radar RGB probe: 010A010A -> 010A0001`. Confirms execution of the experimental pipeline-key branch at least once, not the identity of the entire installed binary or every draw. Together with the visual result this strongly implicates destination-alpha-dependent composition; root cause (mask texture, shader output, attachment contents, etc.) remains open. No HUD trace or frame timeline lines in this log.
- Worker and guest mixer priority 700 -> 650 succeeded, output 48 kHz / 256 samples, 48 credits (256 ms), process mask 0x7f, audio core 5, renderer/others 0x5f. One later affinity failure. Output format unchanged; the log does not measure voice playback pitch/rate.
- 53 reported audio-gap windows. First report contains 13044 submitted blocks accumulated over earlier no-gap periods; exclude it from fixed-window comparisons. Exclude the report at 17:10:51.548 straddling the probe marker (296 gaps, 1856 ms silence, 1527 blocks, 6.54 ms mean). The 10 consecutive reported windows ending immediately before the marker (17:09:11.034–17:10:41.533) total 665 gaps, 5126 ms reported silence, 17789 submitted blocks (94.87% of 18750 nominal), callback-count-weighted elapsed mean 5.6319 ms. The next 10 complete reports (17:11:01.607–17:12:32.053) total 3521 gaps, 22296 ms reported silence, 14570 blocks (77.71%), weighted elapsed mean 6.8771 ms. All 27 consecutive pre-marker reports after the first accumulated report: 2499 gaps, 18006 ms, 47249 blocks, weighted mean 5.708 ms. All 24 complete post-marker reports: 8715 gaps, 57453 ms, 34228 blocks, weighted mean 7.019 ms. These are nominal output-loop windows, not exact CPU utilization or matched game scenes.
- Final audio report (line 918): 527 gaps / 3504 ms silence, 1218 blocks, mean 8.21 ms, maximum callback 37.3 ms. Largest observed callback 1005.8 ms at 17:13:32.268 (line 808). A block period is 5.333 ms; callback elapsed time includes waits/preemption. No evidence that the pitch or voice sample rate changed by exactly 0.5x.
- Scene complexity changed around the first probe: frame 8025 had 827 draws (17:10:37.666), 8175 had 960, 8475 had 1577, 8775 had 2116 (17:11:15.142). From frames 7725–8175 the sampled frame-number cadence is about 22.8 FPS, vs 8175–8775 about 19.5 FPS; these are coarse draw-log interval estimates, not display FPS. Gameplay transition / workload is a confounder; the first probe log is not proof of a new sustained overhead attributable to the change.
- Largest hitch 1147 ms at frame 2372, 17:06:38.685, BEFORE the marker; renderer wait 1112 ms, last recorder work 1148.7 ms. Existing recurring startup/scene hitch remains. Texture peak 180 MB / 384 MB, smallest sampled direct-memory free extent 988 MB, no sampled pressure, allocation retries or failures. XMA pool final 16482 ready / 1518 misses in 18000 requests (8.43%); at 10000, 8746 / 1254 (12.54%). Workloads differ; no causal claim.

### Next controlled test (pending)

Keep Build 003 installed. Close the game, upload `experiments/RADAR-002/native-A.toml` (probe false), verify effective FTP configuration, then replay the same save/route and dialogue with diagnostics off. Capture a separate complete log. Compare similar gameplay windows with the B run and, ideally, repeat B with the same route. Do not change audio priorities, credits, XMA pool, texture budget or frame limit yet. Preserve logs locally; no proprietary assets or private console details in public PR. A missing probe line with option false is expected, not a failed test. If the map disappears and voice quality recovers, repeat to check reproducibility; if audio remains slow, investigate workload and mixer independently. Probe is not a shipping fix. After control test, inspect original alpha-only draw shader and mask texture payload/swizzle, and verify actual destination alpha before tile draws using bounded diagnostics. Avoid global blend changes or speculative address offsets.


## RADAR-002-A — probe-off control and unexpected termination (2026-12-01)

User reported smoother cutscenes and audio after switching off the RGB probe; in gameplay the radar streets disappeared again, leaving the player arrow. The PS4 then displayed CE-34878-0 and closed the application. This is a reported outcome, not a symbolized crash diagnosis. Build 003 was intended to remain installed for this control; effective binary hash and exact configuration were not independently captured. The log contains no RADAR-002 activation marker. The visual on/off contrast supports the destination-alpha bypass as a useful diagnostic, not a shipping fix or proof of the underlying alpha fault.

### Log analysis

- Source: user-supplied 637-line session log, console clock 17:21:29.452–17:28:01.481 (392.029 s; timezone not established). No explicit fatal exception, watchdog termination, device-lost message or backtrace found. The final lines are routine thread-wait counters, so crash mechanism is unresolved.
- Audio worker and guest mixer priority 700 -> 650, result 0x0; 48 credits (256 ms), 48 kHz / 256 samples. CPU layout process 0x7f, audio core 5, renderer and others 0x5f; one later affinity failure.
- 31 audio gap reports; exclude the first for accumulated callback counters. Remaining 30 consecutive nominal 10-second reports: 3,786 gaps, 29,516 ms reported silence, 50,716 submitted blocks, weighted callback mean 5.856 ms; maximum callback 907.1 ms. Nominal production 90.16% (50,716/56,250). These are output-loop reporting windows, not exact wall-time coverage or direct CPU utilization.
- First 25 consecutive reports after the initial report: probe-off 19,607 ms silence, 43,199 blocks, weighted callback 5.779 ms; prior probe-on run before first match (first 25 after initial) 17,292 ms, 43,638 blocks, 5.722 ms. Not scene-matched; do not infer causal performance improvement. The on-run's first actual matching command occurred later than these windows.
- Last audio report at 17:27:58.875: 251 gaps, 4,267 ms silence, 1,075 blocks, callback mean 6.75 ms, maximum 43.1 ms. Audio degradation is possible with RGB bypass disabled, ruling out a necessary dependence on its activation for this symptom; voice playback-rate change itself was not measured.
- 144 throttled hitch reports; max 962 ms at frame 2372 (923 ms renderer wait, recorder last frame 971.5 ms). Probe-on max 1,147 ms at same frame before first probe activation. Frame 8429 at 17:27:55.255: 185 ms, 161 ms other-thread wait, zero renderer wait.
- Peak sampled textures 172 MB / 384 MB; min largest free direct-memory extent 891 MB; no sampled pressure, allocation retries or failures. Does not exclude unsampled memory faults, fragmentation, or other memory domains.
- XMA at 6,000 cumulative requests: 5,012 ready, 988 on-the-spot (83.53% hits). Prior probe-on at same request count 5,042/958; workloads not matched.
- 64x64 color/depth surface-address alias diagnostics at 17:27:52.655, also seen in earlier sessions without reported crash. Last memory snapshot at frame 8400 (17:27:54.015), final draw sample frame 8325, final hitch frame 8429. Temporal proximity is not proof of cause.

### Next action: CRASH-001

Preserve both A/B logs and current native.toml before relaunch. Verify probe=false, priority=650, audio frames=48, timeline=false and HUD trace off/absent. Keep Build 003 ELF/EBOOT/PKG and exact hashes. Locate available kernel-log / crash-dump collection instructions in the local PS4 source tree; use supported read-only collection, preserve timestamp and title ID; symbolize a native stack only with matching Build 003 ELF and confirmed load address. No blind memory-offset, blend, or audio changes. If acceptable, repeat same scene once with probe off; if it crashes again, compare against preserved Build 002 using same config, after backing up saves and without deleting game data. One crash in a single session cannot establish Build 003 regression. Keep probe off for ordinary play; no new build or PR publication yet.


## CRASH-001 — Native console log capture plan (2026-12-01)

The local checkout's `ps4/HANDOFF-2026-11-02.md` search confirms GoldHEN KLog port 3232 (lines 935–937), a terminate handler `Ps4TerminateWithLog` (443, 477), explicit `[PS4 oom]` messages (395), and historical crash/watchdog and signal reports (449–453, 840–864). The maintainer warns that multiple lingering receivers overloaded the FTP/KLog servers and that receivers become stale on reboot (277). The maintainer also reports encrypted `.sorbisdmp` files; no dump decoding is attempted. Historical failures are not evidence of the current crash cause.

Next test: retain Build 003 with RADAR-002 disabled and the same audio settings (priority 650, 48 credits, XMA pool 8), frame timeline off. Before opening the title, enable the console's KLog service if needed, then run a single TCP client on the Linux host, saving its output locally: `mkdir -p logs; nc -v CONSOLE_LAN_IP 3232 2>&1 | tee logs/crash-001-klog.log`. Keep the receiver active through the reproduction and stop it with Ctrl+C after the crash or normal test end. Do not start concurrent log receivers. Preserve the matching application log and note the location in gameplay and whether the error recurs. If no data arrives, verify the server setting and network rather than assuming the crash has no native diagnostics.

Inspect the capture for `App Crash`, `ExceptionCode`, `BrF`, `SIGSEGV`, `SIGBUS`, `SIGSYS`, `SIGABRT`, `watchdog`, `PS4 terminate`, `PS4 oom`, `bad_alloc`, and `GameStopped`. Use the exact archived Build 003 ELF for symbolization; verify module identity and actual load/relocation base before translating any PC. The historical handoff mentions 0x400000, but it must not be assumed for an arbitrary address or module. No new compilation, settings experiment, or crash reproduction has yet been performed. If the crash recurs with RADAR-002 off, compare the same route on archived Build 002 after safeguarding saves.


## CRASH-001 — Native failure reproduced (2026-12-01)

Two tester-provided captures were read in full: 195 application-log lines and 7,459 pasted KLog/terminal lines (including command and repeated grep output). Application timestamps 17:37:35.675–17:39:08.347, 92.672 s, console clock. Build 003 with probe off was the requested test setup; no RADAR-002 activation marker appears. Effective audio priority 650 for both threads and 48 credits (256 ms) confirmed. No new binary identity verification on console.

KLog captured the actual fatal event: SIGSYS (12), thread `orbis`, TID 110412, process `eboot.bin`, PID 1632, App Crash reason 0xc. Registers RIP 0x80000097c (libkernel text 0x800000000–0x800054000), BrF 0x80048c298 and backtrace 0x80048d78d (libSceGnmDriver text 0x80048c000–0x800498000); BrT 0x800000970. Two frames in executable runtime text 0x400000–0x839c000: 0x37aa815 and 0x405844. Other frame 0x8000074d3 (libkernel). `rsi=0xc0048116`, `rdi=4` are consistent with a possible ioctl-shaped call, not proof of exact syscall or request semantics. `copyin: orbis has nonsleeping lock` was printed amidst backtrace collection; could be a diagnostic artifact rather than cause. A successful GNM heartbeat count 800, result 0, 108 us precedes the fatal signal; a successful Vulkan submit count 4400 is interleaved with the signal report. Neither establishes a causal heartbeat or GPU submission failure. No explicit watchdog exit, OOM, or C++ terminate message was observed in this capture. Prior CE-34878-0 without KLog cannot be assigned the same cause with certainty.

Last application hitch frame 1744, 173 ms (0 renderer wait, 138 ms other threads); last sampled texture memory frame 1500, 135/384 MB, 1301 MB free direct-memory extent, no sampled allocation failures or pressure. Earlier alias messages are not proven causal. Only one audio-gap report (9 gaps, 96 ms silence); its submitted/callback totals span earlier gap-free windows. Session ends too early for a representative audio comparison. KLog has 988 semwait diagnostic lines; logging overhead is a possible confounder, not measured. GPU flight trace was unavailable because an exclusive trace path already existed; do not delete it or enable extra diagnostics for the control run.

Next: verify the preserved Build 003 ELF SHA-256 (83556a5b33957fc30b547d581c4b31e238f043fe5766d3004a2cfa9112d775ee), inspect ELF program headers and symbolize the two application PCs against that ELF using llvm-addr2line. If linked at 0, try runtime text-base-relative 0x33aa815 and 0x5844, verifying segment mapping first; runtime module bases alone are not a universal load bias. Inspect source of the symbolized caller and GNM heartbeat, and historical handoff lines 437–480. Do not symbolize console SPRX addresses using the application ELF. No change to kernel/driver restrictions, audio or graphics settings. Preserve raw logs privately; publish only sanitized excerpts if needed. If necessary compare Build 002 with identical probe-off configuration after safeguarding saves. This is a reproduced native failure, not a verified root cause or a merge-ready fix.


## CRASH-002 — ELF symbolization (2026-12-01)

The preserved Build 003 ELF SHA-256 is `83556a5b33957fc30b547d581c4b31e238f043fe5766d3004a2cfa9112d775ee`, matching the earlier build manifest. ELF64 x86-64 ET_DYN, first executable PT_LOAD VAddr 0, console text mapping starts at 0x400000. Subtract the runtime load bias before symbolization.

| Runtime return PC | ELF VAddr | Symbol |
|---|---|---|
| 0x037aa815 | 0x033aa815 | `std::__1::__thread_proxy<... SDLWindowedAppContext::RunMainMessageLoop()::$_0 ...>` (windowed_app_context_sdl.cpp:0) |
| 0x00405844 | 0x00005844 | `(anonymous namespace)::runOnItsOwnAltStack(void* (*)(void*), void*)` (orbis_thread.cpp:0) |

Unadjusted absolute addresses resolve to unrelated symbols; do not use those. The line numbers are unavailable, so the exact call instruction is not yet established. Disassemble around 0x033aa815 and inspect the call immediately preceding the return PC (also symbolize PC-1). The matching local source grep identifies `sceGnmAreSubmitsAllowed` and `sceGnmSubmitDone` in `src/ui/windowed_app_context_sdl.cpp` lines 134/136 and an exit call at 168; `src/ui/vulkan/vulkan_presenter.cpp` lines 3176/3181 also call these APIs. This supports prioritizing the SDL heartbeat path, but concurrency, precise failing API and driver rejection reason remain unproven. The previous fatal KLog RIP lies in libkernel and branch/stack PCs in libSceGnmDriver. The register value 0xc0048116 is an observation only, not a decoded syscall or proven cause. The earlier `copyin` message may be related to crash reporting itself.

Historical HANDOFF lines 437–480 describe unrelated SIGSYS outcomes (watchdog `_exit(3)` and allocation failure). Matching signal alone is insufficient to equate those with this crash. Do not disable the heartbeat, submit completion, synchronization or kernel guards blindly. Next: inspect full SDL loop and Vulkan presentation call context, inspect the local ELF disassembly and import symbols, and locate driver-side GNM call sites if available in the matching SDK. Only after establishing the relevant operation, design a reversible, single-variable experiment with the radar probe off; compare startup, loading, cutscene, gameplay and clean shutdown. No source modification, Build 004, root-cause confirmation or upstream publication at this stage.


## CRASH-003 — exact GNM call site and proposed serialization diagnostic (2026-12-01)

The Build 003 relative return address `0x033aa815` directly follows `callq sceGnmSubmitDone@plt` at `0x033aa810`, inside the thread proxy for `SDLWindowedAppContext::RunMainMessageLoop()`. This confirms the implicated call site, not the underlying cause of SIGSYS. The SDL heartbeat calls `sceGnmAreSubmitsAllowed()` and then `sceGnmSubmitDone()` unconditionally, sleeps 100 ms after each iteration, and issues one final SubmitDone after joining the heartbeat on exit. The Vulkan presenter calls the same pair after `vkQueuePresentKHR`, conditionally calling SubmitDone if allowed. No common lock is visible between these explicit calls. The unconditional heartbeat may be intentional to support suspension; do not change that condition without evidence. Concurrent driver calls are a hypothesis, not a confirmed race.

Proposed Build 004 diagnostic: shared inline C++ mutex for the explicit notification pairs in both paths and the final exit notification. Release before logging and sleeping, and do not hold it across Vulkan queue acquisition or presentation. Preserve the original conditions, heartbeat interval, audio settings and radar code (probe OFF). The mutex may delay the independent heartbeat or presenter if a driver call blocks; it does not serialize internal Mesa/WSI calls or guarantee suspend safety. Not a shipping fix. The script `experiments/crash-003-gnm-probe.py` validates unique source anchors before writing, keeps original files under `experiments/CRASH-003/` locally, and generates a unified diff. Python syntax validated; C++ compile and console runtime pending. Use the exact Build 003 as the control. Repeat the same route with a single KLog receiver, capture exit or crash, and test normal PS-menu transition only after gameplay is stable. Do not force suspension during a GPU hang. Preserve saves and rollback to Build 003 if the diagnostic hangs or regresses. No fork/PR published.


### CRASH-003: local patch application confirmed (Build 004 pending)

The tester supplied the complete application diff and the script success message. The SDL heartbeat acquires the shared `Ps4GnmSubmitMutex()` before querying submission permission and calling `sceGnmSubmitDone()`, then releases it before logging and sleeping. The exit notification takes the same lock after joining the heartbeat. The Vulkan presenter locks the same mutex around its existing permission query and conditional notification, then releases it before logging. The new internal header `src/ui/ps4_gnm_submit_lock.h` defines an inline accessor with a function-local static `std::mutex`. Existing permission behavior is unchanged. The patch does not lock `vkQueuePresentKHR` or the driver's internal calls. It is not a proven fix; a blocked driver call could delay the other caller, and the underlying SIGSYS cause remains unknown. No C++ build, package, or console test has yet been supplied for Build 004. Keep RADAR-002 disabled for the first stability test; retain the XMA pool and audio settings. Compare with Build 003 A, record any SIGSYS and symbolize using the matching ELF for each build. A finite successful run does not establish a fix.


### CRASH-003: Build 004 compilation (2026-12-01)
The tester reported successful incremental compilation with `cmake --build "$ROOT/build" --target gta4 --parallel 1`. Both modified translation units compiled (SDL context: one warning; Vulkan presenter: five warnings), followed by linking `librexruntime.a` and the `gta4` executable and generating `eboot.bin` with create-fself. The final linker invocation emitted an unused `-pthread` argument warning. No compilation or linking errors were shown. Warnings concern existing unused parameters, pessimizing move and Vulkan structure initialization; no diagnostic was emitted for the new mutex. Hashes and package validation have not yet been supplied. Runtime behavior, SIGSYS mitigation, and suspend safety remain unverified. Preserve matching ELF/EBOOT, package separately, keep RADAR-002 disabled and use identical audio/render settings for a 20-minute gameplay stability target with one KLog receiver. A successful run alone does not establish a fix.


## Build 004 — package validation (2026-12-01)

Tester supplied successful incremental build and package output. Both modified UI translation units compiled, runtime linked, FSELF generated. Preserved ELF 152 MiB and EBOOT 135 MiB; PKG 141 MiB (rounded ls -lh values). SHA-256:

- ELF `08c6ebb72936e537902a8f97056f8f3bbb9b80520dc4336fafc9b458d99160f3`
- EBOOT `57e56b2976ed8cf3c020315a7e3438cb8705626914d55511ec8f6fc23a323e85`
- PKG `8b32891325fb0bcc3e21d485bb832bac372622a068cc0a96dd4c511e00bd1704`

All 28 displayed package checks passed; package script validated 27 game-free entries. `cmp` confirmed the staged EBOOT equals the preserved Build 004 EBOOT. This is package validation, not runtime validation.

Next: install the local package, preserve saves and data; use RADAR-002 native-A configuration (probe false, priority 650, 48 audio blocks, draw scale 0.35, frame timeline false). One KLog receiver, new log filename, reproduce same route; target 20 minutes of active gameplay after cutscene, stop on regression. Preserve both game log and KLog. A successful run does not establish causality or definitive stability. Shared mutex only covers explicit GNM calls, not internal Mesa calls; potential blocking remains. If crash recurs, symbolize against Build 004 ELF and actual load mapping, not Build 003 offsets. No fork or PR published.


## CRASH-003 / Build 004 — first runtime observation (2026-12-01)

The supplied game log contains 811 lines, from 17:55:24.224 to 18:04:08.389 (524.165 seconds, including startup). The supplied KLog is a late-session excerpt, not a complete boot-to-exit capture. No fatal signal or App Crash marker was found in either supplied file. The excerpt ends in a requested normal system close (killReason=0, forceKill=0), successful suspension in 108 ms, process unload, and GameStopped. This does not demonstrate an in-game graceful shutdown or a suspend/resume cycle. The 20-minute active-gameplay target remains unverified.

- Eleven sampled heartbeat reports (counts 4000 through 5000) all show allowed=1, result=0; maximum sampled call duration 2404 us. Of 296 logged presenter notifications, 148 are skipped with allowed=0 and the INT32_MIN sentinel, and 148 executed calls return zero. The logs are conditional samples, not a complete census. Mutex wait time is not measured. No proof that concurrency was the root cause; no control rerun of Build 003 in matched conditions.
- Last XMA pool sample: 18617 ready, 1383 opened on demand (93.085% hit rate, cumulative 20000 requests).
- Audio: 43 warning reports; excluding the first report (accumulated 11226 callbacks), 42 reports sum to 9911 gaps, 69943 ms silence, 69340 submitted blocks; callback-count-weighted mean 6.339 ms. First ten subsequent reports: 12107 ms silence, 18309 blocks, weighted mean 5.960 ms. Last ten: 32683 ms silence, 12622 blocks, weighted mean 7.942 ms. Nominal windows, not controlled equal workloads; counters can accumulate when warnings are absent. Peak single callback 1043.8 ms. Last report 3296 ms silence, 1257 blocks, 7.95 ms average. Audio degradation persists despite promising stability.
- 186 reported hitches; largest 1241 ms at frame 2372. Memory: 37 samples, peak texture use 189/384 MB, minimum sampled largest free direct-memory extent 565 MB, minimum flexible-free 168 MB, no reported allocation failures/retries or texture pressure. Last sampled frame 11100. The direct-memory free extent is not total free memory; declining extent merits longer observation.
- KLog includes 21 Mesa budget reports: average of reported CPU-core equivalents 5.82 (range 5.52–6.03), maximum reported GPU wait 2 ms per approximately five-second budget window. This suggests CPU pressure in this sampled segment, not proof that the GPU never bottlenecks. Presentation counts are not unique guest frames. The excerpt also contains 5963 SDL event-entry and 2759 semaphore-wait diagnostic lines. Logging may add overhead; no measurement yet.

Next: preserve Build 004 and current config; repeat with full KLog capture and game log, 20 minutes of active gameplay on comparable route, then normal close. Keep RADAR-002 disabled and audio/render config unchanged. Separately audit debug output and whether existing controls gate it; no logging or traffic changes during this stability repeat. If crash recurs, symbolize matching Build 004 ELF. Do not call the mutex a definitive fix or publish it as a tested shipping change.

## PERF-001 — source inventory (2026-12-01)

The tester supplied local `git grep` results after the Build 004 session. These locate diagnostics in the actual patched source tree:

| Source | Lines in tester tree | Diagnostic |
|---|---|---|
| `src/core/threading_posix.cpp` | 374, 390, 396, 409, 414, 1525, 1533, 1542, 1546, 1552, 1555 | PS4 semwait |
| `src/ui/windowed_app_context_sdl.cpp` | 163 | PS4 SDL event enter |
| `src/ui/presenter.cpp` | 107 | PS4 gfx |
| `src/ui/vulkan/vulkan_presenter.cpp` | 3031 | PS4 Vulkan submit |
| `src/graphics/gta4_native/graphics_system.cpp` | 39437, 40979 | PS4 native frame summary / record |

At line 1525 the wait entry is guarded by `ps4_trace_wait`. The supplied grep does not establish its definition, runtime configurability, sampling conditions or whether it controls other wait messages. Source context requested for all five files. Calls to sceKernelDebugOutText in hot paths are a plausible CPU/IO overhead, not yet measured. A later controlled test should suppress only confirmed routine diagnostic output, retaining fatal/error/heartbeat reporting and all synchronization semantics. Counters and trace conditions must be inspected for side effects before editing. Keep KLog capture and workload comparable, measure guest frames per elapsed second and audio gaps, and record closure and fatal signals. Build 004 is unchanged; no performance improvement or stability fix is claimed by this inventory.

## PERF-001 — source audit and narrow compile-time probe (2026-12-01)
The supplied source excerpts confirm unconditionally formatted SDL event logs, and two atomic sampled wait counters (first eight and each 1024th zero-based index). Some condition-wait logging occurs while its mutex is held. Presenter flow is sampled at 120 calls, Vulkan at 100 with errors retained, native frame summary at 120, native record on state changes or milestones. No runtime control was shown for the two selected hot paths.

Prepared `experiments/perf-001-hotpath-trace.py`: guarded replacements of the two sampled wait-counter blocks and SDL counter/format/output; shared `src/ps4_hotpath_trace.h` defaults `LIBERTY_PS4_HOTPATH_TRACE` to 0. Set it to 1 and rebuild to restore original trace behavior. The probe retains the missing-handle and condition error logs, actual waits, SDL event dispatch, Build 004 GNM lock and heartbeat, remaining graphics diagnostics, and periodic audio/memory stats. No changes to gameplay or rendering logic intended. This is a compile-time switch, not a native.toml cvar. Python syntax and anchor transformations checked on pasted source excerpts (not full source); applying, compiling, packaging and console testing remain pending. Compare Build 005 vs preserved Build 004, same config/route and KLog receiver, recording log volume, audio callback/gaps, guest frame rate, and crash behavior. A quiet log alone is not proof of a speedup. Do not distribute game assets or packages.

## PERF-001 — Build 005 compiled and packaged (2026-12-01)

Applied `experiments/perf-001-hotpath-trace.py` unchanged to the local tree, after confirming that the XMA, RADAR-002 and GNM sources matched `liberty-dev` and that the Build 004 hashes matched this report. The diff touches only `src/core/threading_posix.cpp`, `src/ui/windowed_app_context_sdl.cpp` and the new `src/ps4_hotpath_trace.h`.

Incremental one-job build: exit 0, two translation units rebuilt, `librexruntime.a` and `gta4` relinked, `create-fself` ran; two warnings (`-Wunused-parameter`, `-Wunused-command-line-argument`). A `strings` check of the ELF shows that the SDL event line and the sampled wait lines present in Build 004 are absent from Build 005. The missing-handle error, `[PS4 cv trace]`, GNM heartbeat and RADAR-002 strings remain.

Package: 27 game-free entries, 28 `[OK]` validator results, staged EBOOT identical to the preserved EBOOT. Build 004 hashes re-verified afterwards.

| Artifact | SHA-256 |
|---|---|
| ELF | `839493dc51eec9e332c43176190392ece5d6941105636b83d2ee69fd4eb00fc5` |
| EBOOT | `a9e14a3e5f0c3b64e7d655641c9749c122e196666a24006795607eb83fe108fb` |
| PKG | `18d703de54cf0391a9db2322e49c49fb28ad9d31ef4042b8895b7f557f350e51` |

### Build 004 baseline for log volume

The locally preserved Build 004 KLog capture is longer than the excerpt analysed above: 46,000 lines. SDL event lines: 28,796; semaphore-wait lines: 10,650 (together 85.8% of lines and 73.3% of characters). The last heartbeat count is 5000 (at least about 500 s at the 100 ms sleep interval). 28,791 of the SDL lines have event type 32769 (0x8001), consistent with the second registered user event (paint request), assuming registration starts at `SDL_EVENT_USER`. No SIGSYS or App Crash marker was found.

The console `native.toml`, read over FTP, is byte-identical to the local `RADAR-002/native-A.toml` control profile. The newest game log on the console is the 811-line Build 004 session already analysed, so the 20-minute Build 004 control run has not been recorded.

Status: Build 005 has NOT been installed or run on the console. Reduced log volume is expected from the source change but not yet measured, and no performance or stability effect is claimed. Other routine diagnostics (GNM present, gfx, Vulkan submit, pad probe, native frame) are unchanged.

## CRASH-004 — Build 004 control run ends in CE-34878-0: GPU-stall watchdog exit (2026-12-01)

The tester intended to run Build 004 (the installed binary hash was not verified on the console) with a `native.toml` byte-identical to the `RADAR-002/native-A.toml` control. The title closed with CE-34878-0 before the 20-minute target. One KLog receiver captured the event. The matching game log spans 459.7 s including startup.

### Evidence

- KLog: SIGSYS (12), thread `orbis`, reason 0xc. `BrF=0x047b73b0`; with load base 0x400000, ELF 0x043b73b0 in the Build 004 ELF is `_exit@plt`. `rdi=3`, `rbx=3`. The C library `_Exit` wrapper moves its argument through `ebx` into `_exit`.
- Source: the only `std::_Exit(3)` compiled for PS4 that we found is the frame-stall watchdog in `graphics_system.cpp` (the one in `rex_app.cpp` is Android-only). It fires when no native frame has made recording progress for `ps4_gpu_stall_exit_ms` (default 5000).
- The console guest trace contains `[PS4 gpu-stall] no native frame for 5626 ms; exiting before the GPU hang reaches SystemUI`, with last ring frames 9815/9816. The last game-log hitch is frame 9784.

This run therefore ended in a deliberate exit by the watchdog, which the console reports as SIGSYS. The upstream handoff (2026-11-03, LXXVI) describes the same signature.

### Earlier crashes reinterpreted

The same guest trace holds exactly two earlier `gpu-stall` entries. The file has no timestamps, so the matching below is by frame number.

| Watchdog entry | Last ring frame | Matching session | Last hitch in that game log |
|---|---:|---|---:|
| 5060 ms | 8449 | RADAR-002-A, CE-34878-0 without KLog | 8429 |
| 5083 ms | 1744 | CRASH-001 (Build 003) | 1744 |
| 5626 ms | 9816 | this Build 004 run | 9784 |

CRASH-001 had a different native signature (return address after `sceGnmSubmitDone`, branch inside libSceGnmDriver, not `_exit@plt`). The watchdog entry indicates that a stall of more than 5 s had also occurred in that session. The ordering of the watchdog decision and the SubmitDone fault is not established. The concurrency hypothesis behind CRASH-003 is therefore weaker; this run neither proves nor disproves any effect of the mutex.

### What is not established

The watchdog measures missing recording progress. It does not by itself show a GPU hang; a blocked or starved CPU thread would also trigger it. The ring command dump shows phase 0 in the inspected entries. The KLog lines have no timestamps, so presenter activity during the stall window cannot be dated. No allocation or device-lost cause was identified.

### Run metrics (not a 20-minute control)

35 audio gap reports after the first: 6,440 gaps, 44,845 ms silence, 57,218 submitted blocks, weighted callback mean 6.106 ms, maximum 1010.4 ms. First ten: 8,497 ms silence, mean 5.806 ms; last ten: 25,238 ms, 7.149 ms. 154 reported hitches, largest 2,809 ms (frame 3749). Last XMA sample: 11,099 ready, 901 opened on demand.

### Next

PERF-001 (Build 005) does not change the watchdog, and no effect on this failure is expected or claimed. Track stalls separately: record which render stage last progressed and report it to KLog before the exit, and timestamp KLog lines on the receiving host. Do not set `ps4_gpu_stall_exit_ms=0` casually: the watchdog exists to stop a real GPU hang from reaching SystemUI.

## PERF-001 — Build 005 first console run: watchdog exit again (2026-12-01)

Build 005 was installed from the validated package (installed binary hash not independently verified) with the same control `native.toml`. The title closed with CE-34878-0 after about 110 s from the first log line (game log 18:58:17 to 19:00:07 console clock, including loading). The run is too short to evaluate PERF-001; no performance, audio or stability conclusion is drawn.

- KLog (receiver-timestamped, host clock): SIGSYS 12, `rdi=3`, `rbx=3`, `BrF` at the `_exit@plt` of the Build 005 ELF (0x043b7230). Same signature as the Build 004 control run.
- Console guest trace: a fourth `[PS4 gpu-stall]` entry, 5767 ms, last ring frames 2305/2306 (1320 commands in the last one).
- KLog gap: the last routine lines (present/paint, frame 2277) are followed by about 6.4 s with only two present lines before the crash report. KLog timestamps are receive times and the console buffers output, so the exact stall start is not dated. Mesa budget and paint-request lines expected in that window did not appear. Whether the whole process or only some threads stalled is not established.
- The recorder-phase hitch at frame 2372 (about 1.1 s, recorder last frame 1154 ms) recurs in earlier runs at the same frame index. The Build 005 stall began near frames 2305-2306. A relation is a hypothesis only.
- PERF-001 effect on log volume: this capture holds 2,477 lines versus tens of thousands in Build 004. The volume reduction is confirmed; any performance effect remains unmeasured.

Next candidates: (a) config-only test with a longer `ps4_gpu_stall_exit_ms` to learn whether the stall recovers (risk: a real GPU hang may reach SystemUI); (b) a diagnostic build in which the watchdog thread prints per-second elapsed time and progress counters to KLog before exiting.

## PERF-002 — Build 006: stall diagnostics (2026-12-01)

Goal: learn what is stuck when the frame-stall watchdog fires (CRASH-004, Build 005 run). Behaviour is unchanged: the exit threshold (`ps4_gpu_stall_exit_ms`, default 5000) and the exit itself are as before. Build 006 = Build 005 + two diagnostic additions.

1. The watchdog thread prints `[PS4 gpu-stall] waiting N ms of LIMIT; ring last frame=... submission=... commands=...` to KLog once a second while a stall is longer than 1 s and shorter than the limit. The ring is read with `try_lock`; `ring busy` means the recorder held it. If these lines appear during a stall, the process and KLog output were alive.
2. New cvar `ps4_orbis_watchdog_s` (default 0 = off). When non-zero it sets `ORBIS_WATCHDOG` before the Vulkan instance is created. In the embedded driver, any value not starting with `0` turns on recording of lock holders, and the value is the report period in seconds (disassembly of the Build 005 ELF; not a documented interface). The driver then writes holder and sleeper reports to `/data/orbis-watchdog.txt` and to its own log. Recording lock holders may add overhead, so timing results from this run are not comparable with earlier runs.

Compile: one job, exit 0, no errors; 56 warning lines. `strings` shows the new message and cvar present and the Build 005 trace removals unchanged. Package: 27 game-free entries, 28 `[OK]`, staged EBOOT identical to the preserved one. Builds 004 and 005 re-verified.

| Artifact | SHA-256 |
|---|---|
| ELF | `8106ec0ccb9aec4a22cce875229be181d19e4882893514d87370177294c43d21` |
| EBOOT | `6a804bbc01f37dd01b7eadaf0f647f9f6ec4195457e534ba99fe5becc10c09ea` |
| PKG | `0e4f50527cea6586f1d2e6fb69b21bdea3792e0821b1c1624d8c9f8745832bac` |

Test plan (not executed): control config plus `ps4_orbis_watchdog_s = 1`, one KLog receiver with host timestamps, play to the same region (frames about 2300 to 2400). Collect the KLog, `/data/orbis-watchdog.txt` and the game log. No result yet; not installed on the console.

## PERF-002 — Build 006 first console run: 15.7 minutes without a watchdog exit (2026-12-01)

Setup: Build 006 installed from the validated package (installed binary hash not independently verified), control `native.toml` plus `ps4_orbis_watchdog_s = 1`, one KLog receiver with host timestamps. The game log spans 15 min 42 s from the first log line (including loading). The KLog ends with a requested close (`killReason=0`), no SIGSYS, no `[PS4 gpu-stall]` line and no new entry in the guest trace. The earlier exits (CRASH-004, Build 005) did not recur in this run. One run is not enough to call this a fix; the driver watchdog adds lock-holder recording, so timing may differ from earlier runs.

### Driver watchdog (`/data/orbis-watchdog.txt`, 976 lines, 1 s period)

- 14 reports say "no new submission since the last report", all before the first submission (loading/installer, 0 submissions). After the first submissions, every one of the 928 later reports shows new submissions (median 80 per second, minimum above 20 outside startup). No second without GPU submissions occurred during play.
- 74,378 submissions in total. Lock-holder lines appear for `orbis_submit_lock` (31 lines), and once each for `orbis_va_lock` and `orbis_retire_lock`, all with 0 waiting threads. No deadlock or sleeper report.
- The frame 2372 hitch (858 ms, shorter than the 1.1-1.2 s of earlier runs) did not produce a one-second gap in submissions at the driver.

### Run metrics (single run, not a matched comparison)

- Audio, 84 gap reports after the first: 31,523 gaps, 204,557 ms silence, 119,146 submitted blocks (75.6% of nominal), weighted callback mean 7.031 ms, maximum 898.1 ms. First ten reports: 8,711 ms silence, 91.3% nominal, mean 5.819 ms. Last ten: 28,642 ms, 71.4%, 7.464 ms. First half 68,111 ms vs second half 136,446 ms. The same late degradation appeared in the Build 004 sessions.
- Guest frame counter progress from hitch lines: about 24.3 frames/s in the first 5 minutes, about 19.5 frames/s afterwards (route and scene not controlled).
- Hitches (reported frames above 100 ms): 371; largest 1,151 ms (frame 16581), 915 ms (6689), 858 ms (2372). Hitches per 3-minute block rose from 39 to 94 over the first 15 minutes.
- Mesa budget windows (185): average busy cores 4.63 in the first third, 5.52 in the middle, 5.27 in the last; GPU wait 0 ms in every window. XMA pool at the end: 36,721 ready, 1,279 opened on demand (96.6% hits). Last memory sample: 170/384 MB textures, 818 MB direct-memory free extent, no pressure or allocation failures.
- KLog volume: 12,191 lines over about 15.7 minutes (about 13 per second) versus about 90 per second in the Build 004 capture.

### Reading

The run was CPU-heavy and never waited on the GPU. Whether the earlier 5.7 s stalls are rare, scene-dependent or influenced by the diagnostics is open. The console was restored to the control `native.toml` after the run. Suggested next: repeat Build 006 with the driver watchdog off (per-second KLog line stays) for at least 15 minutes to see whether the stall returns; separately investigate the time-dependent audio and frame-rate decline.

## PERF-002 — Build 006 repeat (driver watchdog off): exit after 20.5 minutes (2026-12-01)

Setup: Build 006, control `native.toml` (`ps4_orbis_watchdog_s` absent, so the driver watchdog was off), one host-timestamped KLog receiver. The game log spans 20 min 31 s. The title closed with CE-34878-0: same signature as the Build 004 and 005 exits (SIGSYS, `rdi=3`, `rbx=3`, `BrF` at `_exit@plt`), and a fifth `[PS4 gpu-stall]` entry in the guest trace (5132 ms). Together with the earlier entries, watchdog exits now occurred in 5 of the sessions analysed; the ring frames were 8449, 1744, 9816, 2305 and 25793, so the stall does not recur at a fixed frame.

### The new per-second lines

The KLog holds `[PS4 gpu-stall] waiting 1094/2105/3114/4123 ms of 5000; ring last frame=25793 submission=25797 commands=969`, one second apart in monotonic time. The watchdog thread therefore kept running, and the process was not frozen as a whole. The heartbeat thread also kept running (heartbeat count 12000 printed during the stall).

In the received stream, the last present/paint/scan-out lines are from host time 17:00:00.04 (frame 25782). No further `GNM present`, `Vulkan submit` or scan-out lines arrive until the stall lines at 17:00:05.67, although these lines normally appear many times per second. KLog lines are delivered to the receiver in bursts, and all lines of the stall window carry the same receive time, so exact timing inside the window is not established. The pattern indicates that the present/paint path was blocked together with the native frame recording, while other threads kept running. What it was blocked on (GPU, display flip, a driver lock) is not established: this run did not have the driver watchdog on.

### Time-dependent decline (same run, route not controlled)

- Audio gap reports in quarters of the run (113 reports after the first): silence 26.3 s, 55.1 s, 63.5 s, 81.9 s; nominal block coverage 94.2%, 80.3%, 77.3%, 71.8%; callback weighted mean 5.85, 6.62, 6.89, 7.42 ms.
- Guest frame counter progress (from hitch lines), per 5 minutes: 24.1, 21.7, 20.9, 18.7, 19.6 frames/s.
- Hitches above 100 ms: 501 in total; 65, 89, 134, 110, 90 per 4-minute block. Largest 1592 ms (frame 15352).
- Memory sample at frame 25500: 158/384 MB textures, no pressure or failures, 830 MB direct-memory free extent, 166 MB flexible-free. XMA pool at the end: 48,219 ready, 1,781 opened on demand (96.4% hits).
- The Build 006 run with the driver watchdog on (15.7 min) shows the same direction of decline. The Build 004 sessions did too.

Not established: the cause of the decline (CPU load growth, thermal behaviour of the console, accumulating state in the title, scene differences) and the cause of the stall.

Next candidates: (a) one run with the driver watchdog on and a longer exit threshold, to learn whether the stall recovers (risk: a real GPU or flip hang may need a console restart); (b) study the decline in the code (per-frame work that grows with session time).


## PERF-002 — GPU flight recorder was disabled in all our runs (2026-12-01)

At startup the title sets `REX_GPU_FLIGHT_TRACE_PATH` to a fixed file under `/data/LibertyRecomp/logs/`, and the recorder refuses to open a path that already exists (`[gpu-flight] disabled: File exists for exclusive trace path`; `GPU flight trace file unavailable` in the init log). A manual dump from an earlier session (reason `black-screen-frame-after-queue-submit`, last submission 2381, frame 2380; 65,536 retained events over about 2 s) was already at that path, so the recorder has been off in every run analysed here. The frame-stall watchdog calls `gpu_flight::Dump("ps4-native-frame-stall")` before exiting, so a run with the recorder enabled should name the last `present.acquire`, `present.submit`, `present.queue` and `fence.*` operations before a stall.

The old file was renamed on the console to `.old` (content verified identical to a local copy before the rename). No result yet; the next run is pending.

Presenter facts from the source: `vkAcquireNextImageKHR` uses a 50 ms timeout (`vulkan_present_acquire_timeout_ms`), so an unbounded wait there is unlikely. `vkQueuePresentKHR` has no timeout, and a semaphore wait in the output-image destructor uses an unbounded timeout. These are places to check against the recorder output, not findings.
