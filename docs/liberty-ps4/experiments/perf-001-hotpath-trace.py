#!/usr/bin/env python3
"""PERF-001: disable only routine SDL and sampled wait diagnostics on PS4.
Run from any directory. No build, no console writes. Back up before applying.
"""
from pathlib import Path
import difflib
import re
import shutil

ROOT = Path.home() / 'Projetos/LibertyPS4'
SRC = ROOT / 'gta4-ps4/glue/rexglue-sdk-main'
EXP = ROOT / 'experiments/PERF-001'
WAIT = 'src/core/threading_posix.cpp'
SDL = 'src/ui/windowed_app_context_sdl.cpp'
HEADER = 'src/ps4_hotpath_trace.h'
FLAG = 'LIBERTY_PS4_HOTPATH_TRACE'


def replace_once(source, old, new, label):
    if source.count(old) != 1:
        raise SystemExit(f'Unexpected anchor count for {label}: {source.count(old)}; no changes made.')
    return source.replace(old, new, 1)


def add_include(source):
    if '../ps4_hotpath_trace.h' in source:
        raise SystemExit('Trace header already included; no changes made.')
    m = re.search(r'^#include\s+[<"]', source, flags=re.M)
    if not m:
        raise SystemExit('No include anchor; no changes made.')
    return source[:m.start()] + '#include "../ps4_hotpath_trace.h"\n' + source[m.start():]


def make_changes(wait, sdl):
    for indent, stem, flag in [('    ', 'condition_wait', 'ps4_trace_condition_wait'),
                               ('  ', 'wait', 'ps4_trace_wait')]:
        start = f'{indent}static std::atomic<uint64_t> ps4_{stem}_trace_count{{0}};'
        end = (f'(ps4_{stem}_trace_index & 0x3FF) == 0;')
        pattern = re.escape(start) + r'\n[^;]+;\n[^;]+?' + re.escape(end)
        matches = list(re.finditer(pattern, wait))
        if len(matches) != 1 or f'const bool {flag} =' not in matches[0].group(0):
            raise SystemExit(f'Unexpected wait trace block: {stem}; no changes made.')
        block = matches[0].group(0)
        wait = replace_once(wait, block,
            f'#if {FLAG}\n{block}\n#else\n{indent}constexpr bool {flag} = false;\n#endif', stem)
    if 'gnm_lock' not in sdl or 'Ps4GnmSubmitMutex' not in sdl:
        raise SystemExit('Build 004 GNM synchronization not found; no changes made.')
    counter = '  unsigned sdl_event_count = 0;'
    sdl = replace_once(sdl, counter, f'#if {FLAG}\n{counter}\n#endif', 'SDL counter')
    event = '''      ++sdl_event_count;
      char event_line[128];
      const int event_length = std::snprintf(
          event_line, sizeof(event_line),
          "[PS4 SDL event enter] count=%u type=%u\\n", sdl_event_count,
          static_cast<unsigned>(event.type));
      if (event_length > 0) sceKernelDebugOutText(0, event_line);'''
    sdl = replace_once(sdl, event, f'#if {FLAG}\n{event}\n#endif', 'SDL event trace')
    header = f'''#pragma once

// PERF-001 diagnostic experiment. Default off; set to 1 and rebuild to
// restore the original routine SDL and sampled wait traces. Error logging,
// GNM synchronization, actual waits, and event processing are unchanged.
#ifndef {FLAG}
#define {FLAG} 0
#endif
'''
    return {WAIT: add_include(wait), SDL: add_include(sdl), HEADER: header}


def main():
    if (SRC / HEADER).exists() or (EXP / 'perf-001-hotpath-trace.patch').exists():
        raise SystemExit('PERF-001 already present; refusing to overwrite.')
    originals = {p: (SRC / p).read_text() for p in (WAIT, SDL)}
    changes = make_changes(originals[WAIT], originals[SDL])
    if any((EXP / (Path(p).name + '.original')).exists() for p in originals):
        raise SystemExit('Existing backup; refusing to overwrite.')
    patch = ''.join(''.join(difflib.unified_diff(originals.get(p, '').splitlines(True),
                        new.splitlines(True), fromfile='a/' + p if p in originals else '/dev/null',
                        tofile='b/' + p)) for p,new in changes.items())
    EXP.mkdir(parents=True, exist_ok=True)
    for p in originals:
        shutil.copy2(SRC / p, EXP / (Path(p).name + '.original'))
    (EXP / 'perf-001-hotpath-trace.patch').write_text(patch)
    for p,new in changes.items():
        (SRC / p).write_text(new)
    print(patch)
    print('PERF-001 applied (routine wait/SDL traces OFF). Not compiled or console tested.')


if __name__ == '__main__':
    main()
