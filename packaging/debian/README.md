# Debian Packaging Skeleton

This directory defines the intended Ubuntu package split:

- `nexus-common`: shared directories and common runtime state.
- `nexus-main`: coordinator, dashboard/API, scheduling, and model placement.
- `nexus-worker`: worker service for Linux CPU/CUDA shard execution.

The files here are packaging skeletons, not a complete build system. A later task
must add package build rules, Python wheel installation, maintainer scripts, and
post-install validation.
