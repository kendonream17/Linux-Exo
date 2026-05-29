# nexus

Linux-only fork of nexus focused on running local AI workloads on Ubuntu. The
first compatibility milestone is reliable Ubuntu CPU operation: install from
source, build the dashboard, start the API, download/load a small
MLX-compatible model, send a request, and shut down cleanly.

## Current Linux Target

Tier 1 support is Ubuntu 22.04 LTS and newer on x86_64 with CPU inference.

Supported in this milestone:
- Ubuntu source install
- XDG config/data/cache paths
- Dashboard served by the Python API
- OpenAI-compatible API surface
- MLX CPU runtime via `mlx-cpu`
- Single-node CPU inference with small MLX-compatible models
- Socket/ring networking for validation

Not supported yet:
- Production CUDA or Vulkan inference
- Linux RDMA/JACCL placement
- Native Linux desktop packaging
- Windows support

## Quick Start On Ubuntu

Install system prerequisites:

```bash
sudo apt update
sudo apt install -y curl git build-essential nodejs npm
```

Install `uv`:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Install Rust nightly:

```bash
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
rustup toolchain install nightly
```

Get the source from the Nexus project site, then enter the repo:

```bash
cd nexus
```

Create the Python environment with the Linux CPU extra:

```bash
uv python install 3.13
uv sync --extra mlx-cpu --dev
```

Build the dashboard:

```bash
cd dashboard
npm install
npm run build
cd ..
```

Run nexus:

```bash
uv run nexus
```

The API and dashboard are served at:

```text
http://localhost:52415
```

For coordinator/API-only testing without a worker:

```bash
uv run nexus --no-worker --offline
```

## Linux File Locations

nexus follows the XDG Base Directory Specification on Linux:

| Data | Default |
| --- | --- |
| Config | `~/.config/nexus/` |
| Data | `~/.local/share/nexus/` |
| Cache | `~/.cache/nexus/` |
| Logs | `~/.cache/nexus/nexus_log/` |
| Models | `~/.local/share/nexus/models/` |
| Custom model cards | `~/.local/share/nexus/custom_model_cards/` |

Useful overrides:

| Environment Variable | Purpose |
| --- | --- |
| `NEXUS_HOME` | Put config/data/cache under one home-relative directory |
| `NEXUS_DEFAULT_MODELS_DIR` | Primary writable model directory |
| `NEXUS_MODELS_DIRS` | Additional writable model directories, colon-separated |
| `NEXUS_MODELS_READ_ONLY_DIRS` | Read-only model directories, colon-separated |
| `NEXUS_DASHBOARD_DIR` | Override dashboard build directory |
| `NEXUS_RESOURCES_DIR` | Override resources directory |
| `NEXUS_OFFLINE=true` | Avoid network checks and use local models only |

## Linux Troubleshooting

If the dashboard is missing, build it:

```bash
cd dashboard && npm install && npm run build && cd ..
```

This repository currently requires Python 3.13. Ubuntu 22.04's system Python is
not sufficient, so use `uv python install 3.13` until the dependency set is
validated on an older interpreter.

If Python dependencies fail, confirm that `uv` is using Python 3.13 and the CPU
extra:

```bash
uv run python --version
uv sync --extra mlx-cpu --dev
```

If model loading fails on Linux, start with a small MLX-compatible model and
confirm the environment was synced with `mlx-cpu`. CUDA/Vulkan wheels are not
part of the first supported milestone.

On Ubuntu hosts with `g++` 15+, MLX CPU JIT may fail during model load/warmup.
Install `g++-14` and start nexus with:

```bash
sudo apt install -y g++-14
CXX=g++-14 uv run nexus -v
```

Linux CPU startup now defaults to `NEXUS_SKIP_WARMUP=true` to avoid long warmup
stalls. To force warmup:

```bash
NEXUS_SKIP_WARMUP=false CXX=g++-14 uv run nexus -v
```

Linux API adapters also default to non-thinking responses and a small token
budget (`max_output_tokens=16`) when a client does not send `max_tokens`. For
faster UI responsiveness on CPU, keep `max_tokens` low (for example `8-32`).

## Local GGUF Workflow

Nexus is optimized for local GGUF models through llama.cpp:

1. Open **Models** in the dashboard.
2. Register an existing `.gguf` file or download one from a Hugging Face GGUF repo.
3. Use **Install llama.cpp** if `llama-server` is missing.
4. Pick a runtime preset, then start the model from the model row.
5. Open **Studio** to send a test prompt, compare models, and inspect latency/tokens per second.

Ubuntu's `llama.cpp` package may install `llama-server` without `rpc-server`.
Single-node GGUF inference only needs `llama-server`. Multi-node llama.cpp RPC
workers need `rpc-server`, which can be built from the Integrations page.

Runtime presets append llama-server arguments when Nexus launches the model:

| Preset | Purpose |
| --- | --- |
| Safe CPU | Conservative thread and context settings |
| Fast CPU | More CPU threads with moderate context |
| Large Context | Larger context window for longer prompts |
| Low Memory | Smaller batch and conservative CPU settings |
| Custom | Use only the custom args field |

First-run checklist:

- Python environment synced with `uv sync --extra mlx-cpu --dev`
- Dashboard built with `npm install && npm run build`
- `llama-server` installed and detected
- At least one GGUF model registered
- Model starts from the Models page
- A Studio prompt returns a response

If placement asks for RDMA/JACCL on Linux, use socket/ring placement instead.
RDMA/JACCL is disabled by default in the Linux CPU milestone.

## NVIDIA CUDA Preview

CUDA is a phase-2 validation target. Do not use it as the default install path
until the CPU ring path passes on Ubuntu 22.04 and 24.04.

Basic host checks:

```bash
nvidia-smi
uv sync --extra mlx-cuda13 --dev
uv run python -c "import mlx.core as mx; print(mx.default_device())"
```

If the MLX import fails, fall back to `uv sync --extra mlx-cpu --dev` and keep
the node on the CPU milestone. CUDA detection should be optional: CPU-only nodes
must still start and report `gpu_acceleration=false`.

## Development Checks

Run focused Linux checks:

```bash
uv run ruff check
uv run basedpyright --pythonplatform Linux
uv run pytest src/nexus/shared src/nexus/utils src/nexus/api -m "not slow"
```

Build the frontend:

```bash
cd dashboard && npm install && npm run build && cd ..
```

## Manual CPU Acceptance

The first Linux milestone is accepted when this works on Ubuntu 22.04 and 24.04:

1. `uv sync --extra mlx-cpu --dev`
2. `npm install && npm run build` inside `dashboard`
3. `uv run nexus`
4. Create an instance for a small MLX-compatible model
5. Send one chat completion request
6. Delete the instance cleanly

Acceptance smoke helper (run while nexus is already up):

```bash
uv run python scripts/linux_cpu_acceptance_smoke.py
```
