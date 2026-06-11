#include <pybind11/pybind11.h>
#include "marketmind/types.hpp"
#include "marketmind/order_book.hpp"
#include "marketmind/synthetic_event_generator.hpp"

namespace py = pybind11;

PYBIND11_MODULE(marketmind_bindings, m) {
  m.doc() = "MarketMind C++ bindings";

  py::enum_<marketmind::Side>(m, "Side")
    .value("BID", marketmind::Side::BID)
    .value("ASK", marketmind::Side::ASK);

  py::class_<marketmind::OrderBook>(m, "OrderBook")
    .def(py::init<>());

  m.attr("__version__") = MARKETMIND_VERSION;
}
