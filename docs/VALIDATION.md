# Validation

The initial native CPU library implements a checked numerical accumulation primitive. Python and GPU backends are development milestones.

| Qualification | Evidence |
| --- | --- |
| Contract tests | Valid and invalid inputs, units, dimensions and schema compatibility. |
| Numerical checks | Explicit reference equations or calculations, independent fixtures and tolerances. |
| Integration | Versioned dependencies and reproducible end-to-end examples. |
| Performance | Input size, CPU/GPU model, wall time, peak memory, precision and scaling. |
| Release | Linux installation, artifact integrity and documented limitations. |

## Domain-specific checks

- CPP-01: Implement numerically controlled scalar and vector operations with explicit numerical precision and edge handling.
- CPP-02: Validate array shape, dtype, lifetime and error conversion; test copies and cross-language agreement.
- CPP-03: Select kernels from measured hotspots; validate results against CPU references on NVIDIA hardware.
- CPP-04: Qualify equivalent kernels on supported AMD hardware; preserve functional CPU fallback.
- CPP-05: Measure wall time, memory, throughput and accuracy before publishing native artifacts.

Scientific results and performance targets are not established by documentation or contract tests alone.
