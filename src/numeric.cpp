// SPDX-License-Identifier: GPL-3.0-only
#include "gw/numeric.hpp"
#include <cmath>
#include <stdexcept>

namespace gw {
double compensated_sum(std::span<const double> values) {
    double sum = 0.0;
    double correction = 0.0;
    for (double value : values) {
        if (!std::isfinite(value)) {
            throw std::invalid_argument("values must be finite");
        }
        const double next = sum + value;
        if (!std::isfinite(next)) {
            throw std::overflow_error("sum overflow");
        }
        if (std::abs(sum) >= std::abs(value)) {
            correction += (sum - next) + value;
        } else {
            correction += (value - next) + sum;
        }
        sum = next;
    }
    const double result = sum + correction;
    if (!std::isfinite(result)) {
        throw std::overflow_error("sum overflow");
    }
    return result;
}
}
