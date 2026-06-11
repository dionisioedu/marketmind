#pragma once

#include "marketmind/types.hpp"

namespace marketmind {

struct Order {
  OrderId   order_id;
  Side      side;
  Price     price;
  Quantity  quantity;
  Timestamp timestamp_ns;

  bool is_bid()    const { return side == Side::BID; }
  bool is_ask()    const { return side == Side::ASK; }
  bool is_active() const { return quantity > 0; }
};

} // namespace marketmind
