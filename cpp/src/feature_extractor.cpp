#include "marketmind/feature_extractor.hpp"

namespace marketmind {

std::vector<std::string> FeatureVector::header() {
  return {
    "best_bid_price", "best_ask_price", "spread", "mid_price", "microprice",
    "bid_quantity_level_1", "ask_quantity_level_1",
    "bid_quantity_top_5", "ask_quantity_top_5",
    "imbalance_level_1", "imbalance_top_5",
    "book_depth_bid_levels", "book_depth_ask_levels",
    "event_type_encoded", "last_trade_direction"
  };
}

std::vector<double> FeatureVector::to_vector() const {
  return {
    static_cast<double>(best_bid_price),
    static_cast<double>(best_ask_price),
    static_cast<double>(spread),
    mid_price,
    microprice,
    static_cast<double>(bid_quantity_level_1),
    static_cast<double>(ask_quantity_level_1),
    static_cast<double>(bid_quantity_top_5),
    static_cast<double>(ask_quantity_top_5),
    imbalance_level_1,
    imbalance_top_5,
    static_cast<double>(book_depth_bid_levels),
    static_cast<double>(book_depth_ask_levels),
    static_cast<double>(event_type_encoded),
    static_cast<double>(last_trade_direction)
  };
}

} // namespace marketmind
