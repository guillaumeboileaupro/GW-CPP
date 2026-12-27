# GW-CPP - Development plan

## 1. CPP-01 - Establish reference CPU kernels

Implement numerically controlled scalar and vector operations with explicit numerical precision and edge handling.

**Deliverable:** implementation, documented interface, reproducible tests and validation evidence for this capability.

**Completion:** unit and integration checks pass; any applicable numerical accuracy and resource measurements are recorded.

## 2. CPP-02 - Add pybind11 bindings

Validate array shape, dtype, lifetime and error conversion; test copies and cross-language agreement.

**Deliverable:** implementation, documented interface, reproducible tests and validation evidence for this capability.

**Completion:** unit and integration checks pass; any applicable numerical accuracy and resource measurements are recorded.

## 3. CPP-03 - Develop CUDA backend

Select kernels from measured hotspots; validate results against CPU references on NVIDIA hardware.

**Deliverable:** implementation, documented interface, reproducible tests and validation evidence for this capability.

**Completion:** unit and integration checks pass; any applicable numerical accuracy and resource measurements are recorded.

## 4. CPP-04 - Develop ROCm backend

Qualify equivalent kernels on supported AMD hardware; preserve functional CPU fallback.

**Deliverable:** implementation, documented interface, reproducible tests and validation evidence for this capability.

**Completion:** unit and integration checks pass; any applicable numerical accuracy and resource measurements are recorded.

## 5. CPP-05 - Benchmark and package Linux targets

Measure wall time, memory, throughput and accuracy before publishing native artifacts.

**Deliverable:** implementation, documented interface, reproducible tests and validation evidence for this capability.

**Completion:** unit and integration checks pass; any applicable numerical accuracy and resource measurements are recorded.

## Release sequence

1. Qualify the initial interface and independent synthetic fixtures.
2. Implement the domain-specific functionality and compare against documented references.
3. Integrate compatible dependency releases with contract tests.
4. Qualify Linux distribution artifacts and document limitations.
