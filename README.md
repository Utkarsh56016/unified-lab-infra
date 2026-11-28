# Unified Lab

**A reproducible Linux virtualization lab with optional GPU passthrough.**

Build independent Ubuntu guests from one authenticated base image. Each guest gets its own writable overlay, cloud-init seed and UEFI variables. Unified Lab uses QEMU/KVM, libvirt and standard image tools directly. The repository provides procedures, small verification helpers and evidence from the reference station and a fresh Ubuntu reproduction.

## Reference architecture

```mermaid
flowchart TB
  host["Archcraft Linux · AMD iGPU drives the display"] --> kvm["KVM · QEMU guests managed by system libvirt"]
  kvm --> a["Alpha · GPU-capable"]
  kvm --> b["Beta · GPU-capable"]
  kvm --> d["Delta · CPU-only"]
  rtx["One discrete RTX GPU + audio function"] -.->|"Single admitted owner: Alpha or Beta"| kvm
```

[Storage, provisioning, networking and ownership diagrams](docs/ARCHITECTURE.md)

## Quick start

1. Check x86-64 KVM, system libvirt, UEFI, host resources and NAT against the [prerequisites](recipes/01-provision.md#host-prerequisites).
2. Follow the [CPU-only walkthrough](recipes/01-provision.md) to authenticate the image, build a NoCloud seed and review the domain XML.
3. Boot one guest, enroll its console-verified SSH key and check cloud-init, storage and graceful shutdown.
4. For a GPU workload, review [PCI admission and attended recovery](recipes/02-gpu-operation.md) before changing the domain. Run the [CUDA smoke test](recipes/03-smoke.md) only inside an admitted GPU guest.

For an existing installation, start with the [operator guide](docs/HUMAN-GUIDE.md) and [current repository checkpoint](STATE.md).

## GPU ownership

The host normally owns the discrete GPU. An attended start transfers its GPU
and audio PCI functions to one guest through VFIO. After graceful shutdown,
check that the guest is off, both devices returned to native drivers, and host
cooling recovered. Desktop DRM holders can block the next GPU start even after
a successful return. [Admission and recovery](recipes/02-gpu-operation.md)

## Reference profiles

| Guest | vCPU | RAM | Virtual disk | Role |
|---|---:|---:|---:|---|
| Alpha | 4 | 8 GiB | 64 GiB | Primary GPU guest |
| Beta | 2 | 4 GiB | 40 GiB | Independent GPU guest |
| Delta | 2 | 2 GiB | 30 GiB | CPU-only control |

These are configured capacities. Reserve host RAM and disk for overlay growth. Two sequential CPU-only guests completed the workflow in a fresh nested Ubuntu environment on this same physical host. PCI passthrough requires hardware-specific IOMMU, display, device-holder, driver, reset and cooling checks.

## What passed

The reference station was an HP Victus running Archcraft, with a Ryzen 5 5600H and RTX 3050 Laptop GPU.

| Validation | Observed result |
|---|---|
| Fresh Ubuntu reproduction | Two sequential nested KVM boots, isolated guest identities, strict SSH and wrong-pin rejection, graceful shutdown, and matching verified base digest. |
| Original lab integrity | All three VMs parked with exact baseline XML, accepted storage topology and native physical GPU ownership. Original writable overlay byte equality was unmeasured. |
| GPU handoff and CUDA | Alpha and Beta passed separately. The 256-element driver-API check returned checksum **34432** and cleaned up the context in both guests. |
| Bounded concurrency | Beta GPU + Delta CPU, with **6792 MiB** minimum observed available host memory. |
| Reboot and recovery | Beta passed the post-reboot GPU lifecycle. Native recovery passed. Desktop DRM holders put the next GPU start on hold. |

![Reference station fan speeds before handoff, after native return and at the final parked audit](assets/charts/reference-cooling.svg)

The fan chart shows three snapshots from the reference GPU lifecycle and final audit. The elapsed time between readings is unknown.
[Sustained load and other concurrency modes remain unverified.](validation/MEASUREMENTS.md)

[Read the campaign report](validation/CAMPAIGN.md) for the tested commit, evidence gates and resource recovery.

## Scope and documentation

- [Architecture](docs/ARCHITECTURE.md) covers storage, networking and GPU ownership.
- [Operator guide](docs/HUMAN-GUIDE.md) covers daily operation and troubleshooting.
- [Example station profile](profiles/station.example.yaml) shows which values to record locally.
- [Agent instructions](AGENTS.md) cover review, approval and checkpointing.
- [Contributing](CONTRIBUTING.md) and [private security reporting](SECURITY.md).
- [Offline regression](tests/README.md), [nested reproduction receipt](validation/FRESH-HOST.md) and [release review](validation/RELEASE-REVIEW.md).

Project-owned source, documentation and figures are available under the [MIT License](LICENSE). External dependencies retain their own terms.
