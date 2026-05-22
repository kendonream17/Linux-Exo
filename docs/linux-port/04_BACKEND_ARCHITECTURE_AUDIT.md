# Backend Architecture Audit

## Answers
1. Inference engines today: `MlxBuilder`/MLX-LM text engine under `src/nexus/worker/engines/mlx/`, mflux image engine under `src/nexus/worker/engines/image/`, and API adapters including OpenAI/Claude/Ollama compatibility. There is no tinygrad backend and no llama.cpp runner.
2. macOS-only engines: the legacy Apple Silicon MLX-Metal expectation, Swift app integration, macmon telemetry, JACCL/RDMA-over-Thunderbolt operational path. The MLX code itself now has Linux wheel options but remains MLX-centric.
3. Ubuntu CPU: `mlx-cpu` extra and MLX ring path are intended to run on Linux CPU, but require Python 3.13 and external MLX wheels; validate with small MLX-compatible models.
4. NVIDIA CUDA: `mlx-cuda12` and `mlx-cuda13` extras exist, `python/parts.nix` has CUDA overlays, and `nvidia-ml-py` is declared for CUDA extras. Runtime GPU capability reporting is still hard-coded false for Linux.
5. Sharded/tensor/distributed: MLX ring supports pipeline-style distributed model split; MLX JACCL supports tensor sharding but is disabled for Linux CPU and tied to RDMA assumptions.
6. Single-machine only: API adapters and image generation paths are mostly single-runner oriented; Ollama compatibility is API shape only, not Ollama execution.
7. Requires MLX: all current text sharded inference.
8. Requires tinygrad: none found.
9. Requires PyTorch: dependency exists for torch/torchvision/torchaudio and image/vision conversion, but no PyTorch sharded text backend exists.
10. Requires llama.cpp/GGUF: no runner; downloader can notice `.gguf`, and some model-card comments cite llama.cpp docs.
11. Requires Ollama: no backend requires Ollama; only compatibility endpoints/types/adapters.
12. Least work for one model across Linux machines: preserve MLX ring pipeline sharding, remove macOS assumptions, validate `mlx-cpu` on Ubuntu, then validate MLX-CUDA only after CPU ring works.
13. Most reliable Ubuntu 22.04+: MLX CPU is least invasive but Python 3.13 and external wheels are blockers. A pure PyTorch backend might be more familiar but would require implementing sharded runner semantics.
14. Most realistic NVIDIA CUDA: MLX-CUDA is already wired in dependencies, but practical risk is high because wheels are external and less mature than PyTorch. PyTorch CUDA is mature but absent as a sharded backend.
15. Phase 1: MLX CPU ring pipeline, Linux-only cleanup, Ubuntu tests.
16. Phase 2: MLX-CUDA validation with NVML telemetry and CUDA placement.
17. Reject for now: Ollama as core backend; llama.cpp as immediate core backend; tinygrad because not present; MLX-CUDA as phase 1 default; PyTorch distributed rewrite until MLX path is proven insufficient.

## Explicit Comparison
- Existing tinygrad path: not present. Choosing tinygrad would be a new backend project.
- Existing MLX path: real, sharded, integrated with runner lifecycle, placement, model cards, download, API. It is the only path preserving one-model-across-many-machines with least work.
- MLX-CUDA: present through `mlx-cuda-12/13` extras and Nix overlays. Practical but unstable until tested on Ubuntu 22.04/24.04 with NVIDIA drivers.
- PyTorch: dependency only. Mature CUDA base, but implementing Nexus's pipeline/tensor runner, cache, serialization, and model-card sharding would be substantial.
- llama.cpp: no implementation. GGUF detection alone is not distributed sharding. Add later only if llama.cpp RPC/partitioning can map cleanly to Nexus runner shards.
- Ollama: API compatibility only. It runs whole models per process and does not satisfy shard-level distributed single-model inference in this code.

## Recommendation
Keep MLX for phase 1 despite the awkward Linux story, because replacing it loses the existing distributed sharding architecture. Make Linux CPU/ring boring and testable first; then try MLX-CUDA. Only consider PyTorch or llama.cpp after measuring whether MLX-CUDA is a dead end.
