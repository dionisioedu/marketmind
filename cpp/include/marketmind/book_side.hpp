#pragma once

#include "marketmind/types.hpp"
#include "marketmind/order.hpp"
#include <vector>
#include <optional>

namespace marketmind {

struct PriceLevel {
  Price     price;
  Quantity  total_quantity;
  int64_t   order_count;
};

class BookSide {
public:
  BookSide() = default;

  void add(Order order);
  void cancel(OrderId order_id);
  void execute(OrderId order_id, Quantity qty);

  [[nodiscard]] std::optional<PriceLevel> best_level() const;
  [[nodiscard]] std::vector<PriceLevel> snapshot(Depth depth) const;
  [[nodiscard]] Quantity total_quantity_top_n(Depth depth) const;
  [[nodiscard]] int64_t level_count() const;
  [[nodiscard]] bool empty() const;

  void reset();

private:
  // TODO(0.2): implementation
};

} // namespace marketmind
