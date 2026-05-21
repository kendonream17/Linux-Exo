# Task Index

| Task ID | Title | Files modified | Severity | Difficulty | Recommended model size | Depends on | Human review required | Purpose |
|---|---|---|---|---|---|---|---|---|
| TASK_0001 | Remove macOS README legacy support section | `README.md` | HIGH | easy | 7B | None | True | Strip legacy macOS product language from README and make Ubuntu 22.04+ target explicit |
| TASK_0002 | Update platform support document for Linux-only scope | `PLATFORMS.md` | HIGH | easy | 7B | None | True | Rewrite PLATFORMS.md to remove Apple legacy support and set Ubuntu 22.04+ policy |
| TASK_0003 | Delete Xcode build task from justfile | `justfile` | HIGH | easy | 7B | None | True | Remove build-app target and add Linux source check/package placeholders |
| TASK_0004 | Switch basedpyright default platform to Linux | `pyproject.toml` | BLOCKER | easy | 7B | None | True | Change pyproject basedpyright pythonPlatform from Darwin to Linux |
| TASK_0005 | Remove Darwin uv environment marker | `pyproject.toml` | BLOCKER | medium | 14B | TASK_0004 | True | Remove Darwin from tool.uv environments and source markers where not needed |
| TASK_0006 | Decide Python version policy | `pyproject.toml`, `README.md` | BLOCKER | hard | large | TASK_0005 | True | Document and optionally relax Python requirement for Ubuntu 22.04 or keep uv-managed 3.13 |
| TASK_0007 | Delete macOS app directory | `app/EXO` | BLOCKER | easy | 7B | TASK_0006 | True | Remove app/EXO after confirming no reusable Linux logic |
| TASK_0008 | Delete DMG packaging directory only | `packaging/dmg` | BLOCKER | easy | 7B | TASK_0003 | True | Delete `packaging/dmg` and do not touch CI or justfile in this task. |
| TASK_0009 | Remove macOS app CI workflow | `.github/workflows/build-app.yml` | BLOCKER | easy | 7B | TASK_0008 | True | Delete `.github/workflows/build-app.yml` after DMG packaging is removed. |
| TASK_0010 | Make CI Linux-only | `.github/workflows/pipeline.yml` | HIGH | medium | 14B | TASK_0009 | True | Remove macOS matrix and Metal package build from pipeline |
| TASK_0011 | Remove Apple SDK Nix overlay | `flake.nix`, `python/parts.nix`, `nix/apple-sdk-overlay.nix`, `nix/metal-toolchain.nix` | HIGH | hard | large | TASK_0010 | True | Delete apple SDK/Metal Nix imports and packages |
| TASK_0012 | Remove macmon telemetry | `src/exo/utils/info_gatherer/macmon.py`, `src/exo/utils/info_gatherer/info_gatherer.py` | HIGH | medium | 14B | TASK_0011 | True | Delete macmon module and fallback branches |
| TASK_0013 | Remove Thunderbolt types | `src/exo/shared/types/thunderbolt.py`, `src/exo/utils/info_gatherer/info_gatherer.py` | HIGH | medium | 14B | TASK_0012 | True | Delete Thunderbolt-specific shared type usage |
| TASK_0014 | Remove rdma_ctl macOS status | `src/exo/utils/info_gatherer/info_gatherer.py`, `src/exo/shared/types/profiling.py` | HIGH | medium | 14B | TASK_0013 | True | Strip RdmaCtlStatus gatherer and events until Linux RDMA exists |
| TASK_0015 | Remove macOS legacy platform module | `src/exo/utils/platform/macos_legacy.py`, `src/exo/shared/types/profiling.py` | HIGH | medium | 14B | TASK_0014 | True | Delete macos_legacy.py and platform enum value |
| TASK_0016 | Remove Darwin system info branches | `src/exo/utils/info_gatherer/system_info.py` | HIGH | medium | 14B | TASK_0015 | True | Make system_info.py Linux-only using hostname/os-release/proc |
| TASK_0017 | Remove MLX_METAL_FAST_SYNCH branch | `src/exo/worker/runner/bootstrap.py` | HIGH | easy | 7B | TASK_0016 | True | Delete Darwin Metal env handling in runner bootstrap |
| TASK_0018 | Rename non-warning dashboard MLX/Mac labels | `dashboard/src/routes/+page.svelte` | MEDIUM | hard | large | TASK_0017 | True | In `dashboard/src/routes/+page.svelte`, only rename obvious non-warning labels such as `Your Mac`, simulated `Mac Studio`, and user-facing `MLX Ring` wording to Linux/socket wording. Do not delete warning blocks in this task. |
| TASK_0019 | Remove Mac Studio dashboard warnings | `dashboard/src/routes/+page.svelte` | HIGH | hard | large | TASK_0018 | True | Delete macOS mismatch, Thunderbolt Bridge, TB5 RDMA, and Mac Studio en2 warning logic/UI from `dashboard/src/routes/+page.svelte` after the simple label pass. |
| TASK_0020 | Add Linux CUDA capability reporting design and implementation | `src/exo/utils/platform/linux.py`, `src/exo/utils/info_gatherer/info_gatherer.py` | HIGH | hard | large | TASK_0014, TASK_0016 | True | Implement conservative NVIDIA/NVML detection in Linux platform/info gatherer without changing backend selection or requiring CUDA on CPU-only installs. |
| TASK_0021 | Audit MlxBuilder Linux import failure messages | `src/exo/worker/engines/mlx/builder.py` | MEDIUM | easy | 7B | None | False | Focused task for `src/exo/worker/engines/mlx/builder.py` |
| TASK_0022 | Audit MLX distributed hostfile generation for Linux sockets | `src/exo/worker/engines/mlx/utils_mlx.py` | HIGH | hard | large | None | True | Audit and, only if necessary, patch MLX ring hostfile generation for Linux TCP sockets while preserving one-model-across-many-machines pipeline sharding. |
| TASK_0023 | Add Ubuntu test for placement rejecting JACCL | `src/exo/master/tests/test_placement.py` | HIGH | medium | 14B | TASK_0014 | True | Add or update Ubuntu-focused tests proving Linux placement rejects MlxJaccl/RDMA when Linux CPU capability is present. |
| TASK_0024 | Add two-node MlxRing placement unit test | `src/exo/master/tests/test_placement_utils.py` | HIGH | medium | 14B | TASK_0023 | True | Add a focused two-node MlxRing Pipeline placement test that verifies shard assignments and host lists for Linux socket distribution. |
| TASK_0025 | Add Linux XDG constants tests | `src/exo/shared/tests/test_xdg_paths.py` | MEDIUM | easy | 7B | None | False | Focused task for `src/exo/shared/tests/test_xdg_paths.py` |
| TASK_0026 | Add worker capability tests for Linux CPU | `src/exo/shared/tests/test_platform_capabilities.py` | MEDIUM | easy | 7B | None | False | Focused task for `src/exo/shared/tests/test_platform_capabilities.py` |
| TASK_0027 | Document Ollama API compatibility only | `docs/api.md` | LOW | easy | 7B | None | False | Focused task for `docs/api.md` |
| TASK_0028 | Remove macOS references from CONTRIBUTING | `CONTRIBUTING.md` | LOW | easy | 7B | None | False | Focused task for `CONTRIBUTING.md` |
| TASK_0029 | Create Debian packaging skeleton for exo-common | `packaging/debian/exo-common` | HIGH | medium | 14B | TASK_0006 | True | Create the smallest Debian packaging skeleton for `exo-common`; include only metadata/control structure, no service units. |
| TASK_0030 | Create Debian packaging skeleton for exo-main | `packaging/debian/exo-main` | HIGH | medium | 14B | TASK_0029 | True | Create the smallest Debian packaging skeleton for `exo-main`, depending on the common package skeleton. |
| TASK_0031 | Create Debian packaging skeleton for exo-worker | `packaging/debian/exo-worker` | HIGH | medium | 14B | TASK_0029 | True | Create the smallest Debian packaging skeleton for `exo-worker`, depending on the common package skeleton. |
| TASK_0032 | Add exo-main systemd unit | `packaging/debian/exo-main/lib/systemd/system/exo-main.service` | HIGH | medium | 14B | TASK_0030 | True | Add an `exo-main.service` systemd unit only after the exo-main packaging skeleton exists. |
| TASK_0033 | Add exo-worker systemd unit | `packaging/debian/exo-worker/lib/systemd/system/exo-worker.service` | HIGH | medium | 14B | TASK_0031 | True | Add an `exo-worker.service` systemd unit only after the exo-worker packaging skeleton exists. |
| TASK_0034 | Add /etc/default env files | `packaging/debian` | MEDIUM | medium | 14B | TASK_0030, TASK_0031 | True | Add `/etc/default/exo-main` and `/etc/default/exo-worker` packaging files after both package skeletons exist. |
| TASK_0035 | Add Linux firewall/port docs | `README.md` | MEDIUM | easy | 7B | TASK_0001 | False | Focused task for `README.md` |
| TASK_0036 | Add CUDA install doc section | `README.md` | HIGH | medium | 14B | TASK_0020 | True | Focused task for `README.md` |
| TASK_0037 | Add CPU-only smoke test command | `src/exo/tests/test_linux_smoke.py` | MEDIUM | easy | 7B | None | False | Focused task for `src/exo/tests/test_linux_smoke.py` |
| TASK_0038 | Audit download GGUF handling and reject unsupported llama.cpp backend | `src/exo/download/download_utils.py` | MEDIUM | medium | 14B | None | True | Audit GGUF handling and document/reject unsupported llama.cpp execution without changing Exo backend selection. |
| TASK_0039 | Add backend selection documentation | `docs/architecture.md` | MEDIUM | medium | 14B | None | False | Focused task for `docs/architecture.md` |
| TASK_0040 | Remove Darwin lockfile by regenerating uv.lock Linux-only | `uv.lock` | HIGH | hard | large | TASK_0005 | True | Focused task for `uv.lock` |
| TASK_0041 | Remove Swift formatter config | `.swift-format` | LOW | easy | 7B | None | False | Focused task for `.swift-format` |
| TASK_0042 | Remove .mlx_typings Metal stubs if unused | `.mlx_typings/mlx/core/metal/__init__.pyi` | LOW | easy | 7B | None | False | Focused task for `.mlx_typings/mlx/core/metal/__init__.pyi` |
| TASK_0043 | Add NVML optional dependency tests after CUDA reporting | `pyproject.toml` | MEDIUM | medium | 14B | TASK_0020 | True | Add tests or metadata checks for optional NVML/CUDA dependency behavior after Linux CUDA capability reporting exists. |
| TASK_0044 | Validate MLX-CUDA import command in docs | `README.md` | HIGH | medium | 14B | TASK_0020 | True | Focused task for `README.md` |
| TASK_0045 | Add bootstrap peer systemd examples | `docs/linux-port/06_MAIN_WORKER_PACKAGE_PLAN.md` | LOW | easy | 7B | None | False | Focused task for `docs/linux-port/06_MAIN_WORKER_PACKAGE_PLAN.md` |
| TASK_0046 | Audit routing ports for static service deployment | `src/exo/routing/router.py` | MEDIUM | medium | 14B | None | False | Focused task for `src/exo/routing/router.py` |
| TASK_0047 | Audit Rust libp2p Linux build dependencies | `rust/exo_pyo3_bindings/Cargo.toml` | MEDIUM | medium | 14B | None | False | Focused task for `rust/exo_pyo3_bindings/Cargo.toml` |
| TASK_0048 | Audit Rust pidfile behavior for systemd | `rust/exo_pyo3_bindings/src/pidfile.rs` | MEDIUM | medium | 14B | None | False | Focused task for `rust/exo_pyo3_bindings/src/pidfile.rs` |
| TASK_0049 | Replace macOS model names in dashboard hero/demo | `dashboard/src/routes/+page.svelte` | MEDIUM | hard | large | TASK_0019 | True | Focused task for `dashboard/src/routes/+page.svelte` |
| TASK_0050 | Add Linux node GPU display fields | `dashboard/src/lib/stores/app.svelte.ts` | MEDIUM | medium | 14B | TASK_0020, TASK_0019 | True | Focused task for `dashboard/src/lib/stores/app.svelte.ts` |
