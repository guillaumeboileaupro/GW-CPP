# GW-CPP - Requirements

## Purpose

Reusable C++ numerical kernels and optional CPU, CUDA and ROCm backends.

## Deliverables

Independent native library targets, reference CPU implementations and versioned Python bindings.

## Functional requirements

### CPP-01 - Establish reference CPU kernels

Implement numerically controlled scalar and vector operations with explicit numerical precision and edge handling.

### CPP-02 - Add pybind11 bindings

Validate array shape, dtype, lifetime and error conversion; test copies and cross-language agreement.

### CPP-03 - Develop CUDA backend

Select kernels from measured hotspots; validate results against CPU references on NVIDIA hardware.

### CPP-04 - Develop ROCm backend

Qualify equivalent kernels on supported AMD hardware; preserve functional CPU fallback.

### CPP-05 - Benchmark and package Linux targets

Measure wall time, memory, throughput and accuracy before publishing native artifacts.

## Quality requirements

- Inputs, units, conventions and supported parameter domains are documented.
- Invalid inputs fail explicitly rather than producing ambiguous results.
- Public interfaces, configuration schemas and release compatibility are tested.
- Numerical claims require reproducible reference calculations and documented tolerances.
- Performance evidence includes elapsed time, memory use, data size and numerical agreement.
- Linux releases include installation and direct-use examples.

## Operational acceptance

The [implementation sequence](DEV_PLAN.md#implementation-sequence-and-acceptance) defines concrete, independently testable checkpoints for the functional requirements. The [backlog](TODO.md#implementation-checkpoints) tracks the corresponding implementation status.
