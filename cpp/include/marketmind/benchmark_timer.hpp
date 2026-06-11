#pragma once

#include <chrono>
#include <string>
#include <vector>

namespace marketmind {

struct TimerResult {
  std::string name;
  double      mean_us;
  double      p50_us;
  double      p95_us;
  double      p99_us;
  double      max_us;
  uint64_t    throughput_per_sec;
};

class BenchmarkTimer {
public:
  BenchmarkTimer() = default;

  template<typename F>
  TimerResult measure(const std::string& name, uint64_t item_count, F&& fn);

  // TODO(0.3): full implementation
};

} // namespace marketmind
