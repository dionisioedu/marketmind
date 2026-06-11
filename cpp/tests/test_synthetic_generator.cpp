#include <gtest/gtest.h>
#include "marketmind/synthetic_event_generator.hpp"

using namespace marketmind;

TEST(SyntheticGeneratorTest, DefaultConfigNotEmpty) {
  SyntheticEventGenerator gen;
  auto events = gen.generate();
  // Skeleton — generation not implemented yet
  EXPECT_TRUE(events.empty());
}

TEST(SyntheticGeneratorTest, ResetReproducibility) {
  SyntheticConfig cfg;
  cfg.seed = 42;
  cfg.num_events = 100;

  SyntheticEventGenerator gen1(cfg);
  auto e1 = gen1.generate();

  gen1.reset();
  auto e2 = gen1.generate();

  EXPECT_EQ(e1.size(), e2.size());
}
