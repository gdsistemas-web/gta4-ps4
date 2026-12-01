#pragma once
#include <mutex>

namespace rex::ui {
// CRASH-003 diagnostic: serialize only the explicit GNM notification pairs.
// Do not hold this lock across Vulkan presentation, logging, or sleeps.
inline std::mutex& Ps4GnmSubmitMutex() {
  static std::mutex mutex;
  return mutex;
}
}  // namespace rex::ui
