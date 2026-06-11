#pragma once

#include "marketmind/types.hpp"
#include <vector>
#include <cstddef>

namespace marketmind {

struct FeatureVector {
  Price     best_bid_price;
  Price     best_ask_price;
  Price     spread;
  double    mid_price;
  double    microprice;
  Quantity  bid_quantity_level_1;
  Quantity  ask_quantity_level_1;
  Quantity  bid_quantity_top_5;
  Quantity  ask_quantity_top_5;
  double    imbalance_level_1;
  double    imbalance_top_5;
  int64_t   book_depth_bid_levels;
  int64_t   book_depth_ask_levels;
  int32_t   event_type_encoded;
  int32_t   last_trade_direction;  // 1=UP, -1=DOWN, 0=NONE

  static std::vector<std::string> header();
  std::vector<double> to_vector() const;
};

class FeatureExtractor {
public:
  FeatureExtractor() = default;
  // TODO(0.3): full implementation
};

} // namespace marketmind
