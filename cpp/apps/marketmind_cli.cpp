#include <iostream>
#include "marketmind/types.hpp"
#include "marketmind/order_book.hpp"

int main(int argc, char* argv[]) {
  std::cout << "MarketMind v" << MARKETMIND_VERSION << std::endl;
  std::cout << "C++20 Limit Order Book Engine" << std::endl;
  std::cout << "Status: skeleton (v0.1 — project initialization)" << std::endl;

  marketmind::OrderBook book;
  std::cout << "Order book initialized OK." << std::endl;

  return 0;
}
