---
name: gw-cpp-domain-development
description: Develop and qualify GW-CPP interfaces and domain functionality.
---

# Domain development

Reusable C++ numerical kernels and optional CPU, CUDA and ROCm backends.

Read SPECIFICATIONS.md and ARCHITECTURE.md. Identify the interface and fixture affected by the task, implement the smallest complete change, test valid inputs and invalid boundaries, then document numerical or resource evidence when relevant. Run the repository checks in AGENTS.md.

## Domain workflow

Own dependency-light C++ CPU reference and accelerated numerical kernels. Detector physics belongs in scientific packages; use the common data contract at language boundaries.

Use the implementation checkpoint in TODO.md and its acceptance evidence in DEV_PLAN.md. Establish a minimal independent fixture, then implement the selected capability. For computational changes, measure precision, memory and runtime on representative inputs. Keep documentation and test status synchronized.
