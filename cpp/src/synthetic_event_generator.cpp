#include "marketmind/synthetic_event_generator.hpp"

namespace marketmind {

SyntheticEventGenerator::SyntheticEventGenerator(SyntheticConfig config)
  : m_config(std::move(config)), m_rng_state(m_config.seed) {}

std::vector<MarketEvent> SyntheticEventGenerator::generate() {
  // TODO(0.2): generate deterministic event stream
  return {};
}

void SyntheticEventGenerator::reset() {
  m_rng_state = m_config.seed;
}

} // namespace marketmind
