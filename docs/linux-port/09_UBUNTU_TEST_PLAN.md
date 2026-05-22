# Ubuntu Test Plan

## 1. Clean Install Test
Purpose: prove install from source on Ubuntu 22.04 and 24.04.
Setup: clean VM/container with no repo cache.
Command: `sudo apt update && sudo apt install -y curl git build-essential pkg-config libssl-dev nodejs npm && curl -LsSf https://astral.sh/uv/install.sh | sh && uv python install 3.13 && uv sync --extra mlx-cpu --dev`.
Expected: dependencies install and `uv run nexus --help` works.
Failure symptoms: Python 3.13 unavailable, Rust binding build failure, Node too old, MLX wheel incompatible.
Relevant files: `pyproject.toml`, `uv.lock`, `rust/nexus_pyo3_bindings`, `README.md`.
7B/14B fixable: 14B for docs/dependency metadata; large model for backend build failures.

## 2. CPU-only Test
Purpose: validate Linux CPU main+worker and smallest model inference.
Setup: no NVIDIA GPU visible; dashboard built.
Command: `(cd dashboard && npm install && npm run build) && uv run nexus --offline` then create/load smallest local MLX model and send `curl http://localhost:52415/v1/chat/completions ...`.
Expected: API starts, worker reports Linux CPU, MlxRing/Pipeline selected, response streams.
Failure symptoms: MLX import/load error, model-card mismatch, memory placement failure.
Relevant files: `src/nexus/main.py`, `worker/engines/mlx/*`, `master/placement*`, `shared/models/model_cards.py`.
7B/14B fixable: 14B for config/tests; large for MLX runtime fixes.

## 3. NVIDIA CUDA Test
Purpose: verify CUDA profile and VRAM-aware placement.
Setup: Ubuntu host with supported NVIDIA driver.
Command: `nvidia-smi && uv sync --extra mlx-cuda13 --dev && uv run python -c "import mlx.core as mx; print(mx.default_device())"`.
Expected: MLX imports CUDA backend; worker reports GPU capability/VRAM after implementation.
Failure symptoms: missing `libcuda.so.1`, wheel ABI mismatch, no NVML, CPU fallback not explicit.
Relevant files: `pyproject.toml`, `python/parts.nix`, `utils/platform/linux.py`, `info_gatherer.py`.
7B/14B fixable: 14B for telemetry; large for backend CUDA failures.

## 4. Distributed Single-Model Test
Purpose: prove one model split across two workers.
Setup: two Ubuntu machines or two local processes with fixed bootstrap peers and open TCP ports.
Command: `uv run nexus --libp2p-port 52416` on main and `uv run nexus --bootstrap-peers <multiaddr> --libp2p-port 52417` on worker; create MlxRing Pipeline instance with min_nodes=2.
Expected: topology has both nodes, shard assignments split layers, runners connect group, one inference succeeds.
Failure symptoms: libp2p discovery failure, port conflict, MLX ring hostfile wrong, runner connect timeout, cache/prefill mismatch.
Relevant files: `routing/*`, `rust/networking`, `placement_utils.py`, `worker/plan.py`, `utils_mlx.py`.
7B/14B fixable: large model required for distributed failures.

## 5. API Compatibility Test
Purpose: keep OpenAI-compatible and Ollama-compatible API surfaces without Ollama backend.
Setup: API running with one loaded model.
Command: `curl /v1/models`, `curl /v1/chat/completions`, `curl /ollama/api/tags`, `curl /ollama/api/chat`.
Expected: schema-compatible responses; Ollama path routes to Nexus task generation.
Failure symptoms: wrong stream format, missing model metadata, task cancellation leak.
Relevant files: `src/nexus/api/main.py`, `api/adapters/*`, `api/types/*`.
7B/14B fixable: 14B recommended.

## 6. Packaging Test
Purpose: verify future `nexus-main` and `nexus-worker` deb packages.
Setup: clean Ubuntu VM.
Command: `sudo apt install ./nexus-common.deb ./nexus-main.deb ./nexus-worker.deb && systemctl start nexus-main && systemctl status nexus-main`.
Expected: service user, dirs, env files, logs, start/stop/enable/disable, uninstall preserves config/models.
Failure symptoms: permissions, missing env, wrong Python path, service cannot access GPU/model dirs.
Relevant files: future `packaging/debian/*`, `docs/linux-port/06_MAIN_WORKER_PACKAGE_PLAN.md`.
7B/14B fixable: 14B for packaging; large for service/backend integration.
