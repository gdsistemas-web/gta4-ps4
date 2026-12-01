# PR body for plastikman/gta4-ps4 (ps4-port) — documentation only

**Title:** docs(ps4): document a standalone Ubuntu 26.04 build and package reproduction

## Summary

Adds `ps4/UBUNTU-26.04-LOCAL-BUILD.md` and a link to it from `ps4/BUILD.md`. It records a community-tested local build recipe for the PS4 port without a pre-populated runner cache: public Orbis SDK bundle with its fingerprints, pinned DXC, local OpenOrbis stub generation, and an isolated OpenSSL 1.1 for the package tool.

## Testing performed

- Base: `d73f8f5` (`v0.0.1`). Host: Ubuntu 26.04 x86-64, i5-13420H, 8 GB RAM, one build job.
- ELF and EBOOT built, a 141 MiB PKG created, all 28 validator checks passed; the package script reported 27 game-free entries.
- Installed on a base PS4 (CUH-1004A, firmware 14.02, GoldHEN 2.4b18.14). The installer UI launched and completed with a legally obtained Xbox 360 copy plus TU8; the game reached the loading screen, the opening cutscene and interactive driving.

## Scope and limitations

Documentation only. No code, performance or compatibility claims. Procedure run on one host; the locally built PRX hashes differ from the upstream pins and are recorded with the supported override variables. No game data, updates, console firmware, packages or personal data are included.

Thank you for the work on this port. We can share sanitized base-PS4 test results separately if useful.
