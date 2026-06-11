#pragma once

#include <cstdint>
#include <string>

namespace marketmind {

enum class Side : uint8_t {
  BID = 0,
  ASK = 1
};

inline std::string to_string(Side side) {
  return side == Side::BID ? "BID" : "ASK";
}

enum class EventType : uint8_t {
  ADD = 0,
  CANCEL = 1,
  EXECUTE = 2,
  REPLACE = 3
};

inline std::string to_string(EventType type) {
  switch (type) {
    case EventType::ADD:     return "ADD";
    case EventType::CANCEL:  return "CANCEL";
    case EventType::EXECUTE: return "EXECUTE";
    case EventType::REPLACE: return "REPLACE";
    default:                 return "UNKNOWN";
  }
}

enum class EventStatus : uint8_t {
  Ok = 0,
  DuplicateOrderId,
  OrderNotFound,
  InvalidPrice,
  InvalidQuantity,
  InvalidSide,
  BookInvariantViolation
};

inline std::string to_string(EventStatus status) {
  switch (status) {
    case EventStatus::Ok:                     return "Ok";
    case EventStatus::DuplicateOrderId:        return "DuplicateOrderId";
    case EventStatus::OrderNotFound:           return "OrderNotFound";
    case EventStatus::InvalidPrice:            return "InvalidPrice";
    case EventStatus::InvalidQuantity:         return "InvalidQuantity";
    case EventStatus::InvalidSide:             return "InvalidSide";
    case EventStatus::BookInvariantViolation:  return "BookInvariantViolation";
    default:                                   return "Unknown";
  }
}

using Price     = int64_t;
using Quantity  = int64_t;
using Timestamp = uint64_t;
using OrderId   = uint64_t;
using EventId   = uint64_t;
using Depth     = std::size_t;

} // namespace marketmind
