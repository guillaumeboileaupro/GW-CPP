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

## Implementation sequence and acceptance

Own dependency-light C++ CPU reference and accelerated numerical kernels. Detector physics belongs in scientific packages; use the common data contract at language boundaries.

Start with contracts and independently runnable synthetic fixtures. Implement model families in isolation; integrate only compatible interfaces. Run scientific reference comparisons separately from software checks.

| Checkpoint | Parent | Work | Acceptance evidence |
| --- | --- | --- | --- |
| CPP-01.1 | CPP-01 | Develop stable numerical primitives | Implement reduction, interpolation and matrix operations only for measured cross-domain use cases. Check zero, extreme scale, nonfinite and singular inputs. |
| CPP-02.1 | CPP-02 | Qualify array interoperability | Test complex/real dtypes, strides, byte counts, ownership and exceptions through pybind11. Record actual data copies. |
| CPP-03.1 | CPP-03 | Qualify CUDA memory and compute paths | Compare explicitly selected kernels against CPU references across chunk sizes and device memory limits; test fallback without GPU. |
| CPP-04.1 | CPP-04 | Qualify ROCm memory and compute paths | Validate equivalent mathematical contracts independently on AMD hardware. Record device and toolchain versions, accuracy and transfer cost. |

Record the exact test command, input/model versions, expected quantities and tolerance rationale in the validation documentation. Mark a checkpoint complete only when its required evidence exists.

## Native production gate

Rust-first production on Linux; independent C++20 scientific and CUDA/ROCm backends where justified. Python is a reference, notebook/CLI interface or framework-specific adapter, not the sole production engine. PyO3 binds Rust and pybind11 binds C++; common versioned data contracts, parallel CPU and distributed Slurm/HTCondor task design are required from the start. No unconditional CUDA dependency or silent backend fallback.

Own independent C++20 scientific kernels and optional CUDA/ROCm implementations; use pybind11 only for bindings. Maintain CPU parity, deterministic tolerances and explicit accelerator fallback.

1. Inventory validated reference kernels and boundary contracts.
2. Implement independent Rust production libraries and C++ scientific/GPU kernels by demonstrated need; expose safe PyO3/pybind11 adapters.
3. Compare against Python/reference physics using versioned constants, data, seeds and tolerances.
4. Measure parallel scaling, memory, deterministic CPU behavior and supported GPU/HPC execution through GW-Compute; preserve Linux-only qualification.

Python-only implementation is not production completion.
