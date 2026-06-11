#pragma once

#include "marketmind/types.hpp"
#include <optional>

namespace marketmind {

struct MarketEvent {
  EventId     event_id;
  Timestamp   timestamp_ns;
  EventType   type;
  Side        side;
  OrderId     order_id;
  Price       price;
  Quantity    quantity;
  std::optional<Price>    new_price;
  std::optional<Quantity> new_quantity;

  static MarketEvent make_add(EventId event_id, Timestamp ts, Side side,
                               OrderId oid, Price price, Quantity qty) {
    return {event_id, ts, EventType::ADD, side, oid, price, qty, {}, {}};
  }

  static MarketEvent make_cancel(EventId event_id, Timestamp ts, Side side, OrderId oid) {
    return {event_id, ts, EventType::CANCEL, side, oid, 0, 0, {}, {}};
  }

  static MarketEvent make_execute(EventId event_id, Timestamp ts, Side side,
                                   OrderId oid, Quantity qty) {
    return {event_id, ts, EventType::EXECUTE, side, oid, 0, qty, {}, {}};
  }
};

struct EventResult {
  EventStatus  status;
  EventId      event_id;
  std::string  message;
};

} // namespace marketmind
