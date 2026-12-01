#!/usr/bin/env python3
"""Local diagnostic patch for the PS4 radar RGB blend. Run from LibertyPS4."""
from pathlib import Path
import difflib

root = Path.home() / 'Projetos/LibertyPS4'
rel = 'glue/rexglue-sdk-main/src/graphics/gta4_native/graphics_system.cpp'
src = root / 'gta4-ps4' / rel
exp = root / 'experiments/RADAR-002'
exp.mkdir(parents=True, exist_ok=True)
backup = exp / 'graphics_system.original.cpp'
patch = exp / 'radar-rgb-probe.patch'
original = src.read_bytes()
old = original.decode('utf-8')
a = 'REXCVAR_DEFINE_BOOL(ps5_hud_trace, false, "PS5",'
b = '  key.blend_enable_mask = NativeBlendEnableMask(key.blend_controls, active_color_target_mask);'
if 'ps4_radar_rgb_probe' in old or backup.exists():
    raise SystemExit('Probe or backup already exists; inspect before proceeding.')
if old.count(a) != 1 or old.count(b) != 1:
    raise SystemExit('Source anchors do not match uniquely. No source change made.')
new = old.replace(a, '''#if REX_PLATFORM_PS4
REXCVAR_DEFINE_BOOL(ps4_radar_rgb_probe, false, "GTA IV/Diagnostics",
                    "Temporary PS4 radar RGB overwrite probe; not a shipping fix");
#endif
''' + a, 1)
new = new.replace(b, '''#if REX_PLATFORM_PS4
  // RADAR-002: narrow signature of the observed 1080p radar tile draws.
  // Not a general radar fix; intentionally bypass the RGB destination alpha.
  if (REXCVAR_GET(ps4_radar_rgb_probe) && user_pointer &&
      (active_color_target_mask & 1u) &&
      NativeColorWriteMaskForTarget(fixed_function_state.color_write_mask, 0) == 7u &&
      NativeColorWriteMaskForTarget(key.color_write_mask, 0) == 7u &&
      key.blend_controls[0] == 0x010A010Au &&
      std::bit_cast<float>(fixed_function_state.viewport_bits[0]) == 92.0f &&
      std::bit_cast<float>(fixed_function_state.viewport_bits[1]) == 804.0f &&
      std::bit_cast<float>(fixed_function_state.viewport_bits[2]) == 231.0f &&
      std::bit_cast<float>(fixed_function_state.viewport_bits[3]) == 227.0f) {
    key.blend_controls[0] = 0x010A0001u;
    static std::atomic<bool> probe_logged{false};
    if (!probe_logged.exchange(true, std::memory_order_relaxed)) {
      REXLOG_WARN("[RADAR-002] PS4 radar RGB probe: 010A010A -> 010A0001");
    }
  }
#endif
''' + b, 1)
backup.write_bytes(original)
patch.write_text(''.join(difflib.unified_diff(old.splitlines(keepends=True), new.splitlines(keepends=True), fromfile='a/'+rel, tofile='b/'+rel)), encoding='utf-8')
src.write_bytes(new.encode('utf-8'))
print('Local diagnostic patch applied. Not compiled or tested.')
print(patch.read_text())
