# Main / Worker Package Plan

## Package: `nexus-common`
Purpose: shared Python/Rust libraries, protocol/state models, routing bindings, model-card parsing.
Binaries: none.
Python modules: `nexus.shared`, `nexus.routing`, `nexus.download` common helpers, `nexus.utils` minus daemon entry wrappers.
Config: `/etc/nexus/config.toml` schema docs; user config in `~/.config/nexus/config.toml`.
Dependencies: Python runtime, pydantic, anyio, Rust libp2p bindings, psutil, huggingface-hub.
Data/cache: `/var/lib/nexus/`, `/var/cache/nexus/`, user XDG equivalents.

## Package: `nexus-main`
Purpose: coordinator, API, dashboard, cluster management, placement, downloads; may run without local inference.
Binaries: `/usr/bin/nexus-main`, optional `/usr/bin/nexus` wrapper.
Entry points: `nexus.main:main` with `--no-worker --force-master` defaults or a new explicit coordinator entry point.
Modules: `nexus.api`, `nexus.master`, `nexus.routing`, `nexus.download`, shared modules.
Config: `/etc/nexus/main.toml`, `/etc/default/nexus-main`.
Systemd: `nexus-main.service` running as `nexus` user, `Restart=on-failure`, env file `/etc/default/nexus-main`.
Logs: journald plus `/var/log/nexus/main.log` if file logging is enabled.
Data dirs: `/var/lib/nexus/state`, `/var/lib/nexus/custom_model_cards`.
Cache dirs: `/var/cache/nexus/downloads`, `/var/cache/nexus/traces`.
Model dirs: default `/var/lib/nexus/models`, read-only override via `NEXUS_MODELS_READ_ONLY_DIRS`.
Dependencies: `nexus-common`, FastAPI/Hypercorn, dashboard static assets, libp2p binding.
Postinstall: create `nexus` system user, create `/etc/nexus`, `/var/lib/nexus`, `/var/cache/nexus`, `/var/log/nexus`, install dashboard assets, do not start service automatically without explicit admin action.
Uninstall: stop/disable service; preserve `/etc/nexus` and `/var/lib/nexus/models` unless purge.

## Package: `nexus-worker`
Purpose: worker daemon running CPU/CUDA shards, reporting RAM/VRAM, connecting to coordinator.
Binaries: `/usr/bin/nexus-worker`.
Entry points: `nexus.main:main` with `--no-api` and bootstrap/main address defaults, or new worker entry point.
Modules: `nexus.worker`, backend selected modules, shared/routing/download modules.
Config: `/etc/nexus/worker.toml`, `/etc/default/nexus-worker`.
Systemd: `nexus-worker.service`, `After=network-online.target`, optional `nvidia-persistenced.service` ordering for CUDA profile.
Logs: journald plus `/var/log/nexus/worker.log` and `/var/log/nexus/runner/*.log`.
Data/cache/model dirs: same base as main, with writable model cache at `/var/lib/nexus/models` and `/var/cache/nexus` for transient data.
Dependencies CPU profile: `nexus-common`, `mlx-cpu`, psutil, Rust networking binding.
Dependencies CUDA profile: CPU profile plus `mlx-cuda-13` or selected CUDA backend, `nvidia-ml-py`, NVIDIA driver, CUDA runtime libraries.
Postinstall: create directories and user; install but do not enable until coordinator address configured.
Uninstall: stop/disable service; preserve models/config on remove, delete only on purge.
