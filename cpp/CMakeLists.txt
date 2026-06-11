cmake_minimum_required(VERSION 3.20)
project(marketmind VERSION 0.1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Version string for source code
add_compile_definitions(MARKETMIND_VERSION="${PROJECT_VERSION}")

# ── Options ──────────────────────────────────────────────────────────────────
option(BUILD_TESTS "Build unit tests" ON)
option(BUILD_BENCHMARKS "Build benchmarks" OFF)
option(BUILD_PYBIND "Build Python bindings" OFF)

# ── Dependencies ─────────────────────────────────────────────────────────────
include(FetchContent)

# GoogleTest
if(BUILD_TESTS)
  FetchContent_Declare(
    googletest
    GIT_REPOSITORY https://github.com/google/googletest.git
    GIT_TAG        v1.15.2
  )
  FetchContent_MakeAvailable(googletest)
  enable_testing()
endif()

# CLI args (cxxopts — header-only)
FetchContent_Declare(
  cxxopts
  GIT_REPOSITORY https://github.com/jarro2783/cxxopts.git
  GIT_TAG        v3.2.1
)
FetchContent_MakeAvailable(cxxopts)

# ── Library ──────────────────────────────────────────────────────────────────
set(LIB_SOURCES
  src/order.cpp
  src/event.cpp
  src/book_side.cpp
  src/order_book.cpp
  src/feature_extractor.cpp
  src/synthetic_event_generator.cpp
)

set(LIB_HEADERS
  include/marketmind/types.hpp
  include/marketmind/order.hpp
  include/marketmind/event.hpp
  include/marketmind/book_side.hpp
  include/marketmind/order_book.hpp
  include/marketmind/feature_extractor.hpp
  include/marketmind/synthetic_event_generator.hpp
  include/marketmind/benchmark_timer.hpp
)

add_library(marketmind_lib STATIC ${LIB_SOURCES})
target_include_directories(marketmind_lib PUBLIC include)
target_link_libraries(marketmind_lib PUBLIC cxxopts::cxxopts)

# ── CLI executable ───────────────────────────────────────────────────────────
add_executable(marketmind_cli apps/marketmind_cli.cpp)
target_link_libraries(marketmind_cli PRIVATE marketmind_lib)

# ── Benchmark executable ─────────────────────────────────────────────────────
add_executable(benchmark_order_book apps/benchmark_order_book.cpp)
target_link_libraries(benchmark_order_book PRIVATE marketmind_lib)

# ── Tests ────────────────────────────────────────────────────────────────────
if(BUILD_TESTS)
  add_executable(test_order_book tests/test_order_book.cpp)
  target_link_libraries(test_order_book PRIVATE marketmind_lib GTest::gtest GTest::gtest_main)

  add_executable(test_feature_extractor tests/test_feature_extractor.cpp)
  target_link_libraries(test_feature_extractor PRIVATE marketmind_lib GTest::gtest GTest::gtest_main)

  add_executable(test_synthetic_generator tests/test_synthetic_generator.cpp)
  target_link_libraries(test_synthetic_generator PRIVATE marketmind_lib GTest::gtest GTest::gtest_main)

  include(GoogleTest)
  gtest_discover_tests(test_order_book)
  gtest_discover_tests(test_feature_extractor)
  gtest_discover_tests(test_synthetic_generator)
endif()

# ── Python bindings ──────────────────────────────────────────────────────────
if(BUILD_PYBIND)
  FetchContent_Declare(
    pybind11
    GIT_REPOSITORY https://github.com/pybind/pybind11.git
    GIT_TAG        v2.13.6
  )
  FetchContent_MakeAvailable(pybind11)
  pybind11_add_module(marketmind_bindings bindings/pybind_module.cpp)
  target_link_libraries(marketmind_bindings PRIVATE marketmind_lib)
endif()
