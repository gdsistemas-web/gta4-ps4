#!/usr/bin/env python3
"""Local diagnostic only: serialize explicit PS4 GNM notifications, no driver changes."""
from pathlib import Path
import difflib

root = Path.home() / 'Projetos/LibertyPS4'
repo = root / 'gta4-ps4/glue/rexglue-sdk-main'
backup = root / 'experiments/CRASH-003'
paths = [Path('src/ui/windowed_app_context_sdl.cpp'), Path('src/ui/vulkan/vulkan_presenter.cpp')]
header = Path('src/ui/ps4_gnm_submit_lock.h')
header_text = '''#pragma once
#include <mutex>

namespace rex::ui {
// CRASH-003 diagnostic: serialize only the explicit GNM notification pairs.
// Do not hold this lock across Vulkan presentation, logging, or sleeps.
inline std::mutex& Ps4GnmSubmitMutex() {
  static std::mutex mutex;
  return mutex;
}
}  // namespace rex::ui
'''

def replace_once(s, old, new):
    if s.count(old) != 1:
        raise SystemExit(f'Expected exactly one source anchor: {old!r}; no files changed')
    return s.replace(old, new, 1)

if (repo / header).exists() or any((backup / p).exists() for p in paths):
    raise SystemExit('Probe or backup already exists. Inspect before reapplying.')
original = {p: (repo / p).read_text() for p in paths}
s, v = (original[p] for p in paths)
for p, source in original.items():
    if 'Ps4GnmSubmitMutex' in source:
        raise SystemExit(f'Already patched: {p}')

def insert_include(source, include):
    pos = source.find('#include ')
    if pos < 0:
        raise SystemExit('No include anchor; no files changed')
    return source[:pos] + '#include "' + include + '"\n' + source[pos:]

s = insert_include(s, 'ps4_gnm_submit_lock.h')
s = replace_once(s, '      const int32_t allowed = sceGnmAreSubmitsAllowed();',
    '      std::unique_lock<std::mutex> gnm_lock(::rex::ui::Ps4GnmSubmitMutex());\n      const int32_t allowed = sceGnmAreSubmitsAllowed();')
s = replace_once(s, '      ++submit_done_count;', '      gnm_lock.unlock();\n      ++submit_done_count;')
s = replace_once(s, '  const int32_t exit_result = sceGnmSubmitDone();', '''  const int32_t exit_result = [] {
    std::lock_guard<std::mutex> gnm_lock(::rex::ui::Ps4GnmSubmitMutex());
    return sceGnmSubmitDone();
  }();''')
v = insert_include(v, '../ps4_gnm_submit_lock.h')
v = replace_once(v, '  const int32_t ps4_present_allowed = sceGnmAreSubmitsAllowed();',
    '  std::unique_lock<std::mutex> gnm_lock(::rex::ui::Ps4GnmSubmitMutex());\n  const int32_t ps4_present_allowed = sceGnmAreSubmitsAllowed();')
v = replace_once(v, '  ++ps4_present_submit_done_count;', '  gnm_lock.unlock();\n  ++ps4_present_submit_done_count;')
modified = dict(zip(paths, (s, v)))
# Validate all anchors before any write. Preserve the exact pre-probe source.
for p in paths:
    out = backup / p
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes((repo / p).read_bytes())
patch = ''
for p in paths:
    patch += ''.join(difflib.unified_diff(original[p].splitlines(True), modified[p].splitlines(True), fromfile=f'a/{p}', tofile=f'b/{p}'))
patch += ''.join(difflib.unified_diff([], header_text.splitlines(True), fromfile='/dev/null', tofile=f'b/{header}'))
(backup / 'gnm-serialization.patch').write_text(patch)
for p in paths:
    (repo / p).write_text(modified[p])
(repo / header).write_text(header_text)
print(patch)
print('CRASH-003 diagnostic applied; not compiled or console tested.')
