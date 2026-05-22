# Final Linux Port Summary

Overall difficulty: high. The control plane is already close to Linux because routing, workers, API, XDG paths, and placement are mostly Python/Rust and platform-neutral. The product is still far from 100% Ubuntu-only because macOS app/package/CI/dashboard/telemetry and MLX-Metal assumptions remain.

Current closeness to Ubuntu support: moderate for Ubuntu CPU source install, weak for Ubuntu 22.04 packaging, weak for NVIDIA CUDA, and unproven for multi-node MLX ring on Linux.

Biggest Linux blockers:
- Python is pinned to 3.13 while Ubuntu 22.04 ships 3.10.
- `pyproject.toml` still defaults type checking to Darwin and uv includes Darwin.
- macOS app/DMG/Xcode/Homebrew CI remains.
- Dashboard has large Mac Studio/Thunderbolt/RDMA UI flows.
- Runtime telemetry still has macmon/Thunderbolt/rdma_ctl types.

Biggest CUDA blockers:
- MLX-CUDA wheels are custom external artifacts.
- Linux capability reporting marks GPU acceleration false.
- No verified NVML/VRAM placement path.
- No Ubuntu CUDA acceptance tests.

Biggest distributed single-model blockers:
- The real distributed implementation is MLX-specific.
- JACCL/Tensor path is tied to RDMA assumptions and disabled on Linux CPU.
- MlxRing over Linux sockets needs two-node validation.
- Failure recovery and prefill/cache behavior need Linux runtime tests.

macOS systems to delete:
`app/Nexus`, `packaging/dmg`, `.github/workflows/build-app.yml`, Apple SDK/Metal Nix files, macmon integration, Thunderbolt/rdma_ctl gatherers, macOS dashboard warnings, Xcode/Homebrew docs and just targets.

Recommended least-work backend path: keep existing MLX ring pipeline sharding for phase 1. It is the only implemented backend that preserves one model split across machines.

Ollama phase 1 suitability: not suitable as the core backend. The code implements Ollama-compatible API endpoints, not Ollama shard-level inference.

Tinygrad: not present; do not choose first.

llama.cpp: add later only if a shard-aware integration can map to Nexus placement/runner semantics. Current GGUF references are not enough.

PyTorch: mature CUDA foundation but no current sharded runner; defer until MLX-CUDA is proven insufficient.

Recommended package split: `nexus-common` for shared/routing/types, `nexus-main` for coordinator/API/dashboard/downloads, `nexus-worker` for shard runners and CPU/CUDA telemetry.

Estimated number of tasks: 50 generated now; expect 80-120 total after runtime failures are known.

First 20 tasks:
- TASK_0001: Remove macOS README legacy support section
- TASK_0002: Update platform support document for Linux-only scope
- TASK_0003: Delete Xcode build task from justfile
- TASK_0004: Switch basedpyright default platform to Linux
- TASK_0005: Remove Darwin uv environment marker
- TASK_0006: Decide Python version policy
- TASK_0007: Delete macOS app directory
- TASK_0008: Delete DMG packaging
- TASK_0009: Remove macOS app CI workflow
- TASK_0010: Make CI Linux-only
- TASK_0011: Remove Apple SDK Nix overlay
- TASK_0012: Remove macmon telemetry
- TASK_0013: Remove Thunderbolt types
- TASK_0014: Remove rdma_ctl macOS status
- TASK_0015: Remove macOS legacy platform module
- TASK_0016: Remove Darwin system info branches
- TASK_0017: Remove MLX_METAL_FAST_SYNCH branch
- TASK_0018: Rename MLX ring UI labels for Linux
- TASK_0019: Remove Mac Studio dashboard warnings
- TASK_0020: Add Linux CUDA capability reporting

Large-model-only tasks:
- TASK_0006: Decide Python version policy
- TASK_0011: Remove Apple SDK Nix overlay
- TASK_0019: Remove Mac Studio dashboard warnings
- TASK_0022: Audit MLX distributed hostfile generation for Linux sockets

Human review required:
- TASK_0001: Remove macOS README legacy support section
- TASK_0002: Update platform support document for Linux-only scope
- TASK_0003: Delete Xcode build task from justfile
- TASK_0004: Switch basedpyright default platform to Linux
- TASK_0005: Remove Darwin uv environment marker
- TASK_0006: Decide Python version policy
- TASK_0007: Delete macOS app directory
- TASK_0008: Delete DMG packaging
- TASK_0009: Remove macOS app CI workflow
- TASK_0010: Make CI Linux-only
- TASK_0011: Remove Apple SDK Nix overlay
- TASK_0012: Remove macmon telemetry
- TASK_0013: Remove Thunderbolt types
- TASK_0014: Remove rdma_ctl macOS status
- TASK_0015: Remove macOS legacy platform module
- TASK_0016: Remove Darwin system info branches
- TASK_0017: Remove MLX_METAL_FAST_SYNCH branch
- TASK_0019: Remove Mac Studio dashboard warnings
- TASK_0020: Add Linux CUDA capability reporting
- TASK_0022: Audit MLX distributed hostfile generation for Linux sockets
- TASK_0023: Add Ubuntu test for placement rejecting JACCL
- TASK_0024: Add two-node MlxRing placement unit test
- TASK_0029: Create Debian packaging skeleton for nexus-common
- TASK_0030: Create Debian packaging skeleton for nexus-main
- TASK_0031: Create Debian packaging skeleton for nexus-worker
- TASK_0032: Add nexus-main systemd unit
- TASK_0033: Add nexus-worker systemd unit
- TASK_0036: Add CUDA install doc section
- TASK_0040: Remove Darwin lockfile by regenerating uv.lock Linux-only
- TASK_0044: Validate MLX-CUDA import command in docs

Definition of done for 100% Ubuntu 22.04+ compatible:
- No source/docs/CI/package references to macOS/Darwin/Apple/Metal/MPS/CoreML/Xcode/Homebrew/launchd/DMG/app bundles except historical notes outside product docs.
- Clean source install on Ubuntu 22.04 and 24.04.
- `nexus-main` and `nexus-worker` packages install, start, stop, upgrade, and uninstall cleanly.
- CPU-only one-node and two-node MlxRing inference pass.
- NVIDIA CUDA profile reports GPU/VRAM and either runs MLX-CUDA shards or explicitly falls back with documented behavior.
- OpenAI API works; Ollama compatibility works as API compatibility only.
- Dashboard contains Linux node, CPU, CUDA, memory, network, and service status UI without Apple-specific assumptions.
