# Notebook interface

This page lists the GW-CPP interfaces that scientific notebooks can use, the evidence available for them and what remains unqualified. Notebooks call these functions; they do not reimplement them.

## Installation

GW-CPP has no published release. Pin a full commit SHA and record it with the notebook output:

```bash
git clone https://github.com/guillaumeboileaupro/GW-CPP.git && cd GW-CPP
git checkout <commit>
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build
```

A C++20 compiler and CMake 3.20 are required. Python 3.8 or later runs the evidence script and needs no package.

## Reproducible evidence

```bash
python scripts/notebook_evidence.py results/gw-cpp --seed 20270101
```

The command creates a new directory, prints the evidence and exits with status 1 if a check fails. It needs no network, about one second and 2 MB of disk. `--program` selects another build and `--backend` another backend.

| File | Content |
| --- | --- |
| `evidence.json` | Configuration, seed, compiler, available backends, check values with limits, file digests; schema `gw-cpp/sum-evidence/1` |
| `results.json` | For each input: native result (decimal and bits), exact sum rounded to binary64, absolute error, error bound and the error of a plain sum |
| `timing.json` | Minimum and median time over 25 repetitions; it changes between runs and has no digest |
| `inputs/*.f64` | The input arrays as contiguous binary64 values in the byte order given in `evidence.json` |

| Check | Limit | Meaning |
| --- | --- | --- |
| Error over bound, for each input | 1 | The absolute error stays below 2u\|S\| + 2 n^2 u^2 sum\|x\|, with u = 2^-53 |
| Inputs passed by a plain sum | 3 of 6 | The inputs are hard enough that an uncompensated sum fails |
| Invalid inputs accepted | 0 | NaN, infinity and overflow are rejected |
| Unavailable backends accepted | 0 | A missing backend gives an error, never a CPU result |

The reference sum uses exact integer arithmetic and shares no code with the C++ library. `evidence.json` and `results.json` are identical between runs in the same environment. Compiler and CPU can change the last digits and the timings. 

## Supported interfaces

| Interface | Input | Output |
| --- | --- | --- |
| `gw::compensated_sum` in `gw/numeric.hpp` | `std::span<const double>`, finite values | Compensated sum in the unit of the input; `std::invalid_argument` or `std::overflow_error` otherwise |
| `gw_cpp_benchmark --backends` | None | JSON object with the availability of `cpu`, `cuda` and `rocm` |
| `gw_cpp_benchmark --backend cpu --input FILE [--repeat N]` | binary64 file | JSON with result, bits, count, times and compiler. Exit status 2 for usage, 3 for an unavailable backend, 4 for rejected input |

The sum has no physical unit or convention of its own. It is sequential, so the result depends only on the values and their order, not on a thread count.

**Accelerators.** No CUDA or ROCm kernel exists. Both backends are reported as unavailable. A future accelerator profile must use the same inputs and limits, name the device, driver and compiler, and be requested explicitly.

## Qualification status and blockers

The evidence level is **numerical fixture**. Timings describe one small kernel on the machine that ran the command. They are not performance targets or comparisons between languages. All inputs are generated under GPL-3.0-only; no external data are used.

| Open item | Consequence for notebooks |
| --- | --- |
| CPP-01.1, more kernels | Only the compensated sum is available |
| CPP-02.1, pybind11 bindings | No Python module; use the program and its JSON output |
| CPP-03.1, CPP-04.1, CUDA and ROCm | No accelerator result or parity evidence |
| CPP-05, packaging | Pin commits; no binary is published |
