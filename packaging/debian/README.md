# Debian Packaging Skeleton

This directory defines the intended Ubuntu package split:

- `exo-common`: shared directories and common runtime state.
- `exo-main`: coordinator, dashboard/API, scheduling, and model placement.
- `exo-worker`: worker service for Linux CPU/CUDA shard execution.

The files here are packaging skeletons, not a complete build system. A later task
must add package build rules, Python wheel installation, maintainer scripts, and
post-install validation.
