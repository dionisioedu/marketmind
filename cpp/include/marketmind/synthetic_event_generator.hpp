#pragma once

#include "marketmind/types.hpp"
#include "marketmind/event.hpp"
#include <vector>
#include <cstdint>

namespace marketmind {

struct SyntheticConfig {
  uint64_t  seed           = 42;
  int64_t   base_price     = 10000;   // ticks (100.00 if tick=0.01)
  int64_t   price_range    = 500;     // ticks
  int64_t   tick_size      = 1;
  int64_t   max_qty        = 1000;
  uint64_t  num_events     = 100000;
  double    add_prob       = 0.45;
  double    cancel_prob    = 0.25;
  double    execute_prob   = 0.30;
};

class SyntheticEventGenerator {
public:
  explicit SyntheticEventGenerator(SyntheticConfig config = {});

  std::vector<MarketEvent> generate();
  void reset();

private:
  SyntheticConfig m_config;
  uint64_t        m_rng_state;
  // TODO(0.2): full implementation
};

} // namespace marketmind
