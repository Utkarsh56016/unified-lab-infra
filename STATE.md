# Current state

## Accepted baseline — 2026-11-28

The existing station passed C11 after the C10 post-reboot GPU lifecycle. At that observation all three VMs were shut off, native NVIDIA/HDA ownership and automatic NBFC cooling restored, runtime NVML isolation active, base and VM definitions/SSH pins/NAT verified. Future GPU boot remained HOLD because the NVIDIA primary DRM node had desktop/session holders. Runtime isolation is ephemeral; verify it after any reboot.

No live state is inferred from this record. Do not repeat foundation tests just to start a new experiment. No workload stack was installed as part of the foundation. Read [acceptance](validation/ACCEPTANCE.md) for scope and limits.

**For a new experiment:** inspect fresh host and VM state, populate a verified local profile and admit only the required operation. Existing station: preserve definitions and overlays; do not provision. New station: start at [new lab provisioning](recipes/01-provision.md).

For each subsequent change record date, goal, exact source/profile, observed evidence, operator approval, exit/status, residual state, recovery and next action here or in a private local log. Update this file with sanitized checkpoint facts only.

## Historical P4 release review

[P3 reproduced the CPU workflow](validation/FRESH-HOST.md) with the runtime files in the [SHA-256 manifest](validation/runtime.sha256). Both nested guests and the outer VM
are parked. The disposable environment is retained privately. The final
scoped original lab audit passed. The [campaign report](validation/CAMPAIGN.md)
records the checks and limits.

Unified Lab is released publicly. See the [release review](validation/RELEASE-REVIEW.md) for historical QA and scope. New users begin with [read-only discovery](recipes/00-inspect.md) and a private local checkpoint.
