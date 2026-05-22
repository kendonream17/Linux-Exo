# Distributed Single-Model Audit

## How splitting works
- Placement: `src/nexus/master/placement.py` selects topology cycles, filters by memory, selects `MlxRing` or `MlxJaccl`, and creates an `Instance`.
- Shard assignment: `src/nexus/master/placement_utils.py` builds `PipelineShardMetadata`, `TensorShardMetadata`, or `CfgShardMetadata` and maps nodes to runner IDs.
- Worker planning: `src/nexus/worker/plan.py` creates runners, downloads assigned model shards, connects distributed groups, loads models, warms up, and routes generation tasks.
- Runner process: `src/nexus/worker/runner/bootstrap.py`, `runner.py`, and `supervisor.py` spawn per-shard processes and exchange tasks/events.
- Distributed backend: `src/nexus/worker/engines/mlx/utils_mlx.py` initializes MLX ring/JACCL groups and `auto_parallel.py` rewrites layers for pipeline or tensor parallelism.
- Network transport/control plane: `src/nexus/routing/*` plus Rust libp2p bindings under `rust/networking` and `rust/nexus_pyo3_bindings` move events/commands.
- Data plane: MLX distributed ring/JACCL handles tensor/layer communication; prefill disaggregation has an HTTP server under `src/nexus/worker/disaggregated`.
- Download/shards: `src/nexus/download/*`, `resources/inference_model_cards/*.toml`, and model card parsing provide model metadata and local storage.
- KV cache: `src/nexus/worker/engines/mlx/cache.py` and `generator/generate.py` manage prefix cache and pipeline prefill behavior.

## Answers
1. Yes. The current code truly splits one model across machines for MLX pipeline/ring and has tensor/JACCL code for supported models.
2. Core files: `master/placement.py`, `master/placement_utils.py`, `worker/plan.py`, `worker/runner/*`, `worker/engines/mlx/utils_mlx.py`, `worker/engines/mlx/auto_parallel.py`, `worker/engines/mlx/generator/*`, `shared/types/worker/shards.py`, `shared/types/worker/instances.py`, `shared/topology.py`, routing/Rust networking files.
3. Tied to MLX/macOS: MLX backend naming, JACCL/RDMA/Thunderbolt assumptions, MLX_METAL_FAST_SYNCH, macmon memory metrics, dashboard Mac Studio warnings.
4. Platform-neutral: placement algorithm shape, shard metadata, runner lifecycle, download coordination, event routing, API adapters.
5. Keep: pipeline shard assignment, worker plan lifecycle, libp2p routing, XDG path work, OpenAI/Ollama compatibility adapters.
6. Rewrite/delete for Ubuntu: macOS telemetry, Thunderbolt/RDMA UI/types, JACCL Linux gating, pyproject Darwin config, Xcode app/package flows.
7. Minimum viable Linux distributed inference path: two Ubuntu nodes, `mlx-cpu`, MlxRing Pipeline, TCP/libp2p connectivity, one small MLX model card, per-node model download, `ConnectToGroup`, `LoadModel`, warmup, one chat request.
8. Highest risk: MLX CPU/CUDA distributed runtime behavior on Ubuntu and Python 3.13/external wheel availability, not the control-plane architecture.
