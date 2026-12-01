## Summary

Documentation only. Adds `ps4/UBUNTU-26.04-LOCAL-BUILD.md` and a link from `ps4/BUILD.md`: a community-tested recipe for building and packaging the PS4 port on a standalone Ubuntu 26.04 host, without a pre-populated runner cache (public Orbis SDK bundle with fingerprints, pinned DXC, local OpenOrbis stubs, isolated OpenSSL 1.1 for the package tool).

## Testing performed

- Base `d73f8f5` (`v0.0.1`). Host: Ubuntu 26.04 x86-64, i5-13420H, 8 GB RAM, one build job.
- ELF and EBOOT built; 141 MiB PKG created; all 28 validator checks passed (27 game-free entries).
- Installed on a base PS4 (CUH-1004A, firmware 14.02, GoldHEN 2.4b18.14). Installer completed with a legally obtained Xbox 360 copy plus TU8. The game reached the opening cutscene and interactive driving.

## Base-PS4 observations (for context, not part of the diff)

These come from several sessions on one console, with local builds that add small experimental changes (see below). They are observations, not fixes, and runs were not matched scenes. Related: #5, #13.

- **Closing with CE-34878-0.** The guest trace holds five `[PS4 gpu-stall] no native frame for 5060-5767 ms` entries from the frame-stall watchdog, at frames 1744, 2305, 8449, 9816 and 25793 (matched to our sessions by frame number). In three of them (frames 2305, 9816, 25793) the KLog shows SIGSYS (reason 0xc) with the branch source at `_exit@plt` and `rdi=3`, which matches `std::_Exit(3)` in the watchdog. For the 1744 exit the KLog fault was at a `sceGnmSubmitDone` call instead, and for 8449 we had no KLog. The stall does not recur at a fixed frame, and one 15.7-minute session had no exit. During the last stall the watchdog thread and the GNM heartbeat kept running, but no present/paint lines were logged for more than 4 s. We did not establish whether the cause is the GPU, the display flip or a lock.
- **Flight recorder disabled by an old trace file.** The recorder opens its fixed path with `O_EXCL`. If a dump from an earlier session exists there, it logs `disabled: File exists` and stays off, so later stall dumps are never written. A unique path per run would avoid this. We renamed the old file on the console to enable it; results pending.
- **Decline over a session.** In a 20-minute run, audio block coverage fell from 94% to 72% across quarters of the session, guest frame progress from about 24 to 19 frames/s, and hitches above 100 ms stayed frequent. The process was CPU-bound (4.6 to 5.5 busy cores) with 0 ms GPU wait in every Mesa budget window. Texture memory stayed below budget with no allocation failures.
- **Audio counters.** As the source shows, submitted/callback counters are exchanged only in windows with gaps, so the first warning after clean windows accumulates earlier counts. Comparisons need to skip it.

## Local experiments (not proposed here)

Kept on our fork, `liberty-dev` branch under `docs/liberty-ps4/`, with the full test report. None is claimed to fix anything.

- XMA ready pool 3 to 8: pool misses went from 18.7% (stock, one session) to roughly 3.5-12% in later sessions (unmatched).
- `ps4_audio_thread_priority = 650` (config only): in one pair of unmatched windows, reported silence dropped by about 54%.
- Shared mutex around the explicit `sceGnmSubmitDone` calls: the first SIGSYS we symbolized was at `sceGnmSubmitDone`, but later watchdog evidence shows a 5 s stall already preceded it, so we make no claim about a race.
- Compile-time switch for per-event SDL and sampled wait traces: KLog volume fell from about 90 to 13-24 lines per second; no measured FPS effect.
- Default-off radar RGB blend probe (`010A010A` to `010A0001`): map tiles appear outside the circular mask, GPS route still missing. A diagnostic, not a fix.

## Scope and limitations

Single host and single console. Locally built PRX hashes differ from the upstream pins and are recorded with the documented override variables. No game data, title updates, firmware files, packages or personal data are included.

Thank you for the work on this port.
