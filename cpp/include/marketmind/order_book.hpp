#pragma once

#include "marketmind/types.hpp"
#include "marketmind/event.hpp"
#include "marketmind/book_side.hpp"
#include "marketmind/feature_extractor.hpp"
#include <span>
#include <optional>

namespace marketmind {

struct BookSnapshot {
  Timestamp timestamp_ns;
  Price     best_bid;
  Price     best_ask;
  Price     spread;
  double    mid_price;
  double    microprice;
  Quantity  bid_total_quantity_top_5;
  Quantity  ask_total_quantity_top_5;
  double    imbalance_top_1;
  double    imbalance_top_5;
  int64_t   bid_levels;
  int64_t   ask_levels;
};

struct OrderBookConfig {
  Depth     max_depth   = 5;
  bool      track_depth = true;
};

class OrderBook {
public:
  explicit OrderBook(OrderBookConfig config = {});

  EventResult                  apply_event(const MarketEvent& event);
  std::vector<EventResult>     apply_batch(std::span<const MarketEvent> events);

  [[nodiscard]] BookSnapshot   snapshot(Depth depth = 5) const;
  [[nodiscard]] FeatureVector  features(Depth depth = 5) const;

  [[nodiscard]] std::optional<PriceLevel> best_bid() const;
  [[nodiscard]] std::optional<PriceLevel> best_ask() const;

  void reset();

private:
  OrderBookConfig m_config;
  BookSide        m_bids;
  BookSide        m_asks;
  // TODO(0.2): order_id -> Order map for cancel/execute lookup
};

} // namespace marketmind
