// SPDX-License-Identifier: GPL-3.0-only
#include "gw/numeric.hpp"
#include <array>
#include <cmath>
#include <iostream>
#include <limits>
#include <stdexcept>

int main() {
    const std::array<double, 3> values = {1e16, 1.0, -1e16};
    if (std::abs(gw::compensated_sum(values) - 1.0) > 1e-12) {
        std::cerr << "Cancellation test failed\n";
        return 1;
    }
    const std::array<double, 1> invalid = {std::numeric_limits<double>::quiet_NaN()};
    try {
        static_cast<void>(gw::compensated_sum(invalid));
        return 2;
    } catch (const std::invalid_argument&) {
        return 0;
    }
}
