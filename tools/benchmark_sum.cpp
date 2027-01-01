// SPDX-License-Identifier: GPL-3.0-only
// Command-line access to compensated_sum for reproducible benchmarks.
//
//   gw_cpp_benchmark --backends
//   gw_cpp_benchmark --backend cpu --input values.f64 [--repeat N]
//
// The input holds contiguous native-endian binary64 values. Output is JSON on
// stdout. Exit status: 0 success, 2 usage, 3 backend not available in this
// build, 4 input rejected. An unavailable backend is never replaced.
#include "gw/numeric.hpp"
#include <algorithm>
#include <bit>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <exception>
#include <fstream>
#include <iostream>
#include <iterator>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
std::vector<double> read_values(const std::string& path) {
    std::ifstream file(path, std::ios::binary | std::ios::ate);
    if (!file) throw std::runtime_error("cannot open input");
    const auto bytes = static_cast<std::size_t>(file.tellg());
    if (bytes % sizeof(double) != 0) throw std::runtime_error("input is not a binary64 array");
    std::vector<double> values(bytes / sizeof(double));
    file.seekg(0);
    file.read(reinterpret_cast<char*>(values.data()), static_cast<std::streamsize>(bytes));
    if (!file) throw std::runtime_error("cannot read input");
    return values;
}

int usage() {
    std::cerr << "usage: gw_cpp_benchmark --backends | --backend NAME --input FILE [--repeat N]\n";
    return 2;
}
}

int main(int argc, char** argv) {
    if (argc == 2 && std::string(argv[1]) == "--backends") {
        std::cout << "{\"cpu\": true, \"cuda\": false, \"rocm\": false}\n";
        return 0;
    }
    std::string backend, input;
    int repeat = 1;
    if (argc < 2 || argc % 2 == 0) return usage();
    for (int i = 1; i < argc; i += 2) {
        const std::string name = argv[i], value = argv[i + 1];
        if (name == "--backend") backend = value;
        else if (name == "--input") input = value;
        else if (name == "--repeat") {
            try { repeat = std::stoi(value); } catch (const std::exception&) { return usage(); }
        } else return usage();
    }
    if (backend.empty() || input.empty() || repeat < 1 || repeat > 1000) return usage();
    if (backend != "cpu") {
        std::cerr << "backend not available in this build: " << backend << '\n';
        return 3;
    }
    try {
        const auto values = read_values(input);
        std::vector<double> seconds;
        double result = 0.0;
        for (int i = 0; i < repeat; ++i) {
            const auto start = std::chrono::steady_clock::now();
            result = gw::compensated_sum(values);
            seconds.push_back(std::chrono::duration<double>(
                std::chrono::steady_clock::now() - start).count());
        }
        std::sort(seconds.begin(), seconds.end());
        std::printf("{\"backend\": \"cpu\", \"count\": %zu, \"result\": %.17g, "
                    "\"result_hex\": \"%016llx\", \"repeat\": %d, \"minimum_seconds\": %.9g, "
                    "\"median_seconds\": %.9g, \"compiler\": \"%s\"}\n",
                    values.size(), result,
                    static_cast<unsigned long long>(std::bit_cast<std::uint64_t>(result)), repeat,
                    seconds.front(), seconds[seconds.size() / 2], __VERSION__);
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "rejected: " << error.what() << '\n';
        return 4;
    }
}
