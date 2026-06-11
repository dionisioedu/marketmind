#include "marketmind/book_side.hpp"

namespace marketmind {

void BookSide::add(Order order) {
  // TODO(0.2): insert order maintaining price-time priority
}

void BookSide::cancel(OrderId order_id) {
  // TODO(0.2): remove order by ID
}

void BookSide::execute(OrderId order_id, Quantity qty) {
  // TODO(0.2): reduce order quantity, remove if zero
}

std::optional<PriceLevel> BookSide::best_level() const {
  return std::nullopt;
}

std::vector<PriceLevel> BookSide::snapshot(Depth depth) const {
  return {};
}

Quantity BookSide::total_quantity_top_n(Depth depth) const {
  return 0;
}

int64_t BookSide::level_count() const {
  return 0;
}

bool BookSide::empty() const {
  return true;
}

void BookSide::reset() {
  // TODO(0.2): clear all state
}

} // namespace marketmind
