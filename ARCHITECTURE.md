# GW-CPP - Architecture

## Responsibilities

Reusable C++ numerical kernels and optional CPU, CUDA and ROCm backends.

Independent native library targets, reference CPU implementations and versioned Python bindings.

## Component boundary

Own dependency-light C++ CPU reference and accelerated numerical kernels. Detector physics belongs in scientific packages; use the common data contract at language boundaries.

The scientific or technical implementation owns its domain contracts and exposes tested interfaces. Data formats may vary by workload but shared schema versions, units, axes and provenance remain explicit. Native implementations use stable data interfaces and are independently validated. Release dependencies are versioned only when compatible artifacts exist; the initial integration contracts do not imply that dependencies have already been released.

## Dependencies

No required GW package dependencies are planned.

```mermaid
flowchart TD
  USER[User workflow] --> API[Public or local interface]
  API --> IMPL[GW-CPP implementation]
  IMPL --> OUT[GW-CPP results and diagnostics]


```

## Execution

C++20, CMake, pybind11; optional CUDA and ROCm. CPU execution is the reference path when applicable. Accelerator and distributed execution are tested independently when implemented. Lightweight fixtures support independent development and avoid unnecessary runtime coupling.

## Versioning

- Independent semantic-versioned releases.
- Version constraints and schema compatibility tests before adding runtime dependencies.
- Native bindings are optional until their platform builds and numerical checks pass.
- No circular dependency between implementation packages.
