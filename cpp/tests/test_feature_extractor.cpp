#include <gtest/gtest.h>
#include "marketmind/feature_extractor.hpp"

using namespace marketmind;

TEST(FeatureExtractorTest, HeaderHasExpectedFields) {
  auto hdr = FeatureVector::header();
  EXPECT_EQ(hdr.size(), 15);
  EXPECT_EQ(hdr[0], "best_bid_price");
  EXPECT_EQ(hdr[1], "best_ask_price");
}

TEST(FeatureExtractorTest, ToVectorReturnsCorrectSize) {
  FeatureVector fv{};
  auto vec = fv.to_vector();
  EXPECT_EQ(vec.size(), 15);
}
