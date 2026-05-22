# Ubuntu Dependency Audit

## Current dependency facts
- `pyproject.toml` requires `Python ==3.13.*`. Ubuntu 22.04 ships Python 3.10, so system Python is not enough. Current docs rely on `uv python install 3.13`.
- `basedpyright` is configured with `pythonPlatform = "Darwin"`; Linux checks must override it and the config should be changed.
- Rust is required for `nexus-pyo3-bindings`; README asks for nightly. Verify whether stable can build, otherwise package a pinned toolchain.
- Dashboard requires Node/npm; README says Node 18+, but Ubuntu 22.04 apt Node is often too old depending source. Prefer NodeSource or packaged built assets.
- MLX CPU/CUDA wheels are pinned to custom GitHub artifacts and Python 3.13 manylinux wheels. This is a packaging blocker for conservative Ubuntu support.
- CUDA dependencies exist through `mlx-cuda12`, `mlx-cuda13`, PyTorch indexes, `nvidia-ml-py`, and Nix CUDA overlays. Runtime detection is incomplete.
- llama.cpp is not a current dependency. Ollama is not a runtime dependency.
- systemd packaging does not exist yet.
- Avahi/mDNS is not packaged explicitly; libp2p discovery behavior should be documented with firewall ports/bootstrap peers.

## Profile A — CPU-only
apt packages:
`sudo apt update && sudo apt install -y curl git build-essential pkg-config libssl-dev nodejs npm`

Python packages:
`uv python install 3.13 && uv sync --extra mlx-cpu --dev`

Runtime requirements:
Linux x86_64, TCP connectivity between nodes, enough RAM for selected model shards, writable XDG data/cache/config paths or `/var/lib/nexus` service dirs.

Test command:
`uv run basedpyright --pythonplatform Linux && uv run ruff check && uv run pytest src/nexus/shared src/nexus/utils src/nexus/api -m "not slow"`

## Profile B — NVIDIA CUDA
apt packages:
CPU profile plus `linux-headers-$(uname -r)`, NVIDIA driver package from Ubuntu/NVIDIA repository, optional `nvidia-cuda-toolkit` only if building native CUDA code locally.

Driver/toolkit assumptions:
`nvidia-smi` must work. For MLX-CUDA 13, driver must support CUDA 13 runtime. For CUDA 12 extra, driver must support CUDA 12. Validate exact minimum driver after selecting one CUDA line.

Python packages:
`uv python install 3.13 && uv sync --extra mlx-cuda13 --dev` or `mlx-cuda12` if explicitly supported.

Runtime requirements:
NVML available, `/dev/nvidia*` visible to service user, VRAM reporting implemented, backend can select CUDA device, fallback to CPU documented.

Test command:
`nvidia-smi && uv run python -c "import mlx.core as mx; print(mx.default_device())" && uv run pytest src/nexus/shared src/nexus/utils src/nexus/api -m "not slow"`
