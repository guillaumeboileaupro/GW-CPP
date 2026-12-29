# GW-CPP - Backlog

- [ ] **CPP-01 - Establish reference CPU kernels**: Implement numerically controlled scalar and vector operations with explicit numerical precision and edge handling.
- [ ] **CPP-02 - Add pybind11 bindings**: Validate array shape, dtype, lifetime and error conversion; test copies and cross-language agreement.
- [ ] **CPP-03 - Develop CUDA backend**: Select kernels from measured hotspots; validate results against CPU references on NVIDIA hardware.
- [ ] **CPP-04 - Develop ROCm backend**: Qualify equivalent kernels on supported AMD hardware; preserve functional CPU fallback.
- [ ] **CPP-05 - Benchmark and package Linux targets**: Measure wall time, memory, throughput and accuracy before publishing native artifacts.

## Implementation checkpoints

Complete these checkpoints within their parent tasks; keep the parent open until its acceptance checks are satisfied.

- [ ] **CPP-01.1 - Develop stable numerical primitives**: Implement reduction, interpolation and matrix operations only for measured cross-domain use cases. Check zero, extreme scale, nonfinite and singular inputs.
- [ ] **CPP-02.1 - Qualify array interoperability**: Test complex/real dtypes, strides, byte counts, ownership and exceptions through pybind11. Record actual data copies.
- [ ] **CPP-03.1 - Qualify CUDA memory and compute paths**: Compare explicitly selected kernels against CPU references across chunk sizes and device memory limits; test fallback without GPU.
- [ ] **CPP-04.1 - Qualify ROCm memory and compute paths**: Validate equivalent mathematical contracts independently on AMD hardware. Record device and toolchain versions, accuracy and transfer cost.

## Observation and spectral qualification checkpoints

- [ ] Compare CPU complex spectral reductions and any required GPU kernels against the direct DFT/Parseval reference for odd/even lengths, physical-scale amplitudes and phase; preserve unit metadata at bindings.
- [ ] Benchmark only profiled hot paths using bounded small records; qualify CUDA and ROCm independently and report unavailable hardware rather than claiming backend equivalence.

## Next integrated scientific milestones (2026-12-29)

- [ ] **CPP-01.2**: Profile the retarded LISA harmonic and broadband link-response paths before kernel selection. If justified, compare batched finite-arm sinc/complex carrier and delay-prefix reductions against Python static endpoint and moving-orbit references, including near-collinear, transfer-zero and tiny-amplitude cases.
- [ ] **CPP-03.2 / CPP-04.2**: Benchmark independently supported accelerators on the same bounded frequency/sky/segment chunks; report host-device bytes, synchronization, peak memory and errors against CPU, not throughput obtained by reducing physical precision.

## Native-first architecture correction

- [ ] **Native production gate**: Own independent C++20 scientific kernels and optional CUDA/ROCm implementations; use pybind11 only for bindings. Maintain CPU parity, deterministic tolerances and explicit accelerator fallback. Record owned native API, shared data schema, independent scientific parity, Linux build, parallel CPU and bounded-memory measurements. Qualify CUDA/ROCm and distributed execution by workload; do not close this gate on documentation or Python-only tests.
- [ ] **Constants and configuration gate**: Audit all physical literals and consume versioned GW-Constants where applicable; retain explicit configuration, reference fixtures and historical parameter sets; test unit and binary64 parity.
