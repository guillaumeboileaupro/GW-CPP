# GW-CPP

Reusable C++ numerical kernels and optional CPU, CUDA and ROCm backends.

## Scope

Independent native library targets, reference CPU implementations and versioned Python bindings.

## Development status

The initial native CPU library implements a checked numerical accumulation primitive. Python and GPU backends are development milestones.

## Technology

C++20, CMake, pybind11; optional CUDA and ROCm. Linux is the target platform. Software releases are distributed through GitHub Releases and applicable Python and Conda package channels.

## Dependencies

No required GW package dependencies are planned.

## Development

```bash
cmake -S . -B build && cmake --build build && ctest --test-dir build --output-on-failure
```

- [Requirements](SPECIFICATIONS.md)
- [Architecture](ARCHITECTURE.md)
- [Development plan](DEV_PLAN.md)
- [Tasks](TODO.md)
- [Validation](docs/VALIDATION.md)
- [User workflows](docs/USER_EXPERIENCE.md)

## Licence

GPL-3.0-only. See [LICENSE](LICENSE).
