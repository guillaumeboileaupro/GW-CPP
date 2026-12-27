// SPDX-License-Identifier: GPL-3.0-only
#pragma once

#include <span>

namespace gw {
// Return a compensated sum; non-finite inputs are rejected.
double compensated_sum(std::span<const double> values);
}
