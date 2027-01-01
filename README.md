# GW-CPP

Reusable C++ numerical kernels and optional CPU, CUDA and ROCm backends.

## Scope

Independent native library targets, reference CPU implementations and versioned Python bindings.

## Development status

The initial native CPU library implements a checked numerical accumulation primitive. Python and GPU backends are development milestones.

## Technology

Rust-first production on Linux; independent C++20 scientific and CUDA/ROCm backends where justified. Python is a reference, notebook/CLI interface or framework-specific adapter, not the sole production engine. PyO3 binds Rust and pybind11 binds C++; common versioned data contracts, parallel CPU and distributed Slurm/HTCondor task design are required from the start. No unconditional CUDA dependency or silent backend fallback.

Own independent C++20 scientific kernels and optional CUDA/ROCm implementations; use pybind11 only for bindings. Maintain CPU parity, deterministic tolerances and explicit accelerator fallback.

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
- [Notebook interface](docs/NOTEBOOK_INTERFACE.md)

## Licence

GPL-3.0-only. See [LICENSE](LICENSE).
