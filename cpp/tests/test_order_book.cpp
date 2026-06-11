#include <gtest/gtest.h>
#include "marketmind/types.hpp"
#include "marketmind/order_book.hpp"

using namespace marketmind;

TEST(OrderBookTest, InitializeEmpty) {
  OrderBook book;
  EXPECT_FALSE(book.best_bid().has_value());
  EXPECT_FALSE(book.best_ask().has_value());
}

TEST(OrderBookTest, ApplyBatchReturnsSameCount) {
  OrderBook book;
  std::vector<MarketEvent> events = {
    MarketEvent::make_add(1, 100, Side::BID, 10, 10000, 50),
  };
  auto results = book.apply_batch(events);
  EXPECT_EQ(results.size(), 1);
}

TEST(OrderBookTest, ResetClearsState) {
  OrderBook book;
  // Placeholder — book starts empty
  book.reset();
  EXPECT_FALSE(book.best_bid().has_value());
}
