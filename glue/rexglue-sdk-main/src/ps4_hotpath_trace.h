#pragma once

// PERF-001 diagnostic experiment. Default off; set to 1 and rebuild to
// restore the original routine SDL and sampled wait traces. Error logging,
// GNM synchronization, actual waits, and event processing are unchanged.
#ifndef LIBERTY_PS4_HOTPATH_TRACE
#define LIBERTY_PS4_HOTPATH_TRACE 0
#endif
