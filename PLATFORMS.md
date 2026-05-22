# Nexus Linux-First Platform Support

This fork is being reoriented around Linux compatibility, with Ubuntu CPU
inference as the first supported milestone.

## Tier 1 - Tested And Maintained

Ubuntu CPU Support
- Ubuntu 24.04 LTS on x86_64
- Source install with `uv`, Rust nightly, and Node 18+
- MLX CPU extra: `uv sync --extra mlx-cpu --dev`
- Single-node CPU inference is the primary acceptance path
- Socket/ring networking is available for validation, but multi-node CPU
  performance is not the first milestone

## Tier 2 - Experimental

Linux CPU Support Beyond Ubuntu
- Ubuntu 22.04 LTS
- Other Debian-based distributions
- Nix Linux builds on x86_64 and aarch64

Linux CUDA Support
- NVIDIA CUDA extras exist in packaging metadata
- Not a supported runtime path until CI/manual acceptance coverage exists

## Legacy / Quarantined

Apple Silicon macOS
- Existing MLX/Metal path remains in the tree for reference and secondary use
- Native app, DMG packaging, Thunderbolt Bridge, RDMA over Thunderbolt, and
  `rdma_ctl` flows are legacy macOS-specific paths
- These paths should not be part of the default Linux developer workflow

## Unsupported For This Milestone

- Linux CUDA production support
- Linux Vulkan support
- Linux RDMA/JACCL placement
- Windows CPU or CUDA support
- Native Linux desktop packaging
