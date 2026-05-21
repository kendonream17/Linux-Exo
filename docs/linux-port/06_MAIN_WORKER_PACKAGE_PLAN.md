# Main / Worker Package Plan

## Package: `exo-common`
Purpose: shared Python/Rust libraries, protocol/state models, routing bindings, model-card parsing.
Binaries: none.
Python modules: `exo.shared`, `exo.routing`, `exo.download` common helpers, `exo.utils` minus daemon entry wrappers.
Config: `/etc/exo/config.toml` schema docs; user config in `~/.config/exo/config.toml`.
Dependencies: Python runtime, pydantic, anyio, Rust libp2p bindings, psutil, huggingface-hub.
Data/cache: `/var/lib/exo/`, `/var/cache/exo/`, user XDG equivalents.

## Package: `exo-main`
Purpose: coordinator, API, dashboard, cluster management, placement, downloads; may run without local inference.
Binaries: `/usr/bin/exo-main`, optional `/usr/bin/exo` wrapper.
Entry points: `exo.main:main` with `--no-worker --force-master` defaults or a new explicit coordinator entry point.
Modules: `exo.api`, `exo.master`, `exo.routing`, `exo.download`, shared modules.
Config: `/etc/exo/main.toml`, `/etc/default/exo-main`.
Systemd: `exo-main.service` running as `exo` user, `Restart=on-failure`, env file `/etc/default/exo-main`.
Logs: journald plus `/var/log/exo/main.log` if file logging is enabled.
Data dirs: `/var/lib/exo/state`, `/var/lib/exo/custom_model_cards`.
Cache dirs: `/var/cache/exo/downloads`, `/var/cache/exo/traces`.
Model dirs: default `/var/lib/exo/models`, read-only override via `EXO_MODELS_READ_ONLY_DIRS`.
Dependencies: `exo-common`, FastAPI/Hypercorn, dashboard static assets, libp2p binding.
Postinstall: create `exo` system user, create `/etc/exo`, `/var/lib/exo`, `/var/cache/exo`, `/var/log/exo`, install dashboard assets, do not start service automatically without explicit admin action.
Uninstall: stop/disable service; preserve `/etc/exo` and `/var/lib/exo/models` unless purge.

## Package: `exo-worker`
Purpose: worker daemon running CPU/CUDA shards, reporting RAM/VRAM, connecting to coordinator.
Binaries: `/usr/bin/exo-worker`.
Entry points: `exo.main:main` with `--no-api` and bootstrap/main address defaults, or new worker entry point.
Modules: `exo.worker`, backend selected modules, shared/routing/download modules.
Config: `/etc/exo/worker.toml`, `/etc/default/exo-worker`.
Systemd: `exo-worker.service`, `After=network-online.target`, optional `nvidia-persistenced.service` ordering for CUDA profile.
Logs: journald plus `/var/log/exo/worker.log` and `/var/log/exo/runner/*.log`.
Data/cache/model dirs: same base as main, with writable model cache at `/var/lib/exo/models` and `/var/cache/exo` for transient data.
Dependencies CPU profile: `exo-common`, `mlx-cpu`, psutil, Rust networking binding.
Dependencies CUDA profile: CPU profile plus `mlx-cuda-13` or selected CUDA backend, `nvidia-ml-py`, NVIDIA driver, CUDA runtime libraries.
Postinstall: create directories and user; install but do not enable until coordinator address configured.
Uninstall: stop/disable service; preserve models/config on remove, delete only on purge.
