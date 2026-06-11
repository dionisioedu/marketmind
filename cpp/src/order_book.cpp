#include "marketmind/order_book.hpp"
#include <algorithm>

namespace marketmind {

OrderBook::OrderBook(OrderBookConfig config)
  : m_config(std::move(config)) {}

EventResult OrderBook::apply_event(const MarketEvent& event) {
  // TODO(0.2): full implementation
  return EventResult{EventStatus::Ok, event.event_id, "accepted"};
}

std::vector<EventResult> OrderBook::apply_batch(std::span<const MarketEvent> events) {
  std::vector<EventResult> results;
  results.reserve(events.size());
  for (const auto& ev : events) {
    results.push_back(apply_event(ev));
  }
  return results;
}

BookSnapshot OrderBook::snapshot(Depth depth) const {
  BookSnapshot snap{};
  snap.timestamp_ns = 0;
  return snap;
}

FeatureVector OrderBook::features(Depth depth) const {
  FeatureVector fv{};
  return fv;
}

std::optional<PriceLevel> OrderBook::best_bid() const {
  return m_bids.best_level();
}

std::optional<PriceLevel> OrderBook::best_ask() const {
  return m_asks.best_level();
}

void OrderBook::reset() {
  m_bids.reset();
  m_asks.reset();
}

} // namespace marketmind
