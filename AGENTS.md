# AI operator instructions

Read STATE.md first, then README.md, docs/ARCHITECTURE.md, docs/HUMAN-GUIDE.md, validation/ACCEPTANCE.md and the relevant recipe. Retrieve live host evidence before proposing or performing a change. The example profile and historical acceptance are not live facts.

For each operation follow the [gate contract and private checkpoint](docs/HUMAN-GUIDE.md#gate-contract). GPU feasibility mode permits read-only assessment across the entire session.

Use observed fact / inference / hypothesis / unknown distinctions. Minimize changes; capture exact before-state and rollback; obtain explicit approval for physical host, firmware, PCI, cooling and VM lifecycle mutations; do not repeat consumed operations. For shell packets use explicit Bash with reviewed environment, quoted heredocs and exit receipts. Never claim host execution without actual operator output. Source review and syntax checking do not establish hardware safety.

Scope: plain libvirt/QEMU/cloud-init/SSH. Do not install project stacks unless separately requested. Preserve base and existing identities; no bulk deletion, forced VM destroy, PCI force-rebind, blind key enrollment, permanent fan redesign or firmware handback replay. Alpha and Beta's normal definitions transfer the same GPU pair; never run both together. No untested concurrency or sustained GPU workloads without separate admission. No NBFC restart while a guest owns the GPU. Physically supervised GPU operations only; unsafe cooling takes priority over experiment completion.

Before GPU boot establish current boot/kernel/driver, actual PCI/IOMMU/display, native ownership, cooling and service isolation, root holder audit, exact VM XML/backing, pinned SSH, NAT and resources. Native recovery PASS and next GPU admission HOLD are separate. If DRM held, normal graphical logout/login only when needed, then re-audit; no forced process teardown. If mutation outcome ambiguous, stop and inspect actual state, no blind retry. Do not hardcode old PIDs, machine IDs, device node numbers or leases.

Keep local profiles, private keys, raw logs, original XML, seeds, tokens and machine-specific identifiers outside Git. Record sanitized evidence and remaining unknowns; never publish secrets. No parent repository access or previous chat needed for operating this repository.

For documentation or script changes, use disposable files and offline checks. Record historical station evidence separately from tests of the current checkout. Use the [release review](validation/RELEASE-REVIEW.md) for publication status.
