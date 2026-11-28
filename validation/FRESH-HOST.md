# Fresh Ubuntu reproduction

**P3 passed on 2026-11-28.** The tested runtime files are identified by the [SHA-256 manifest](runtime.sha256). Exact Git provenance is retained in the private engineering archive.

A disposable Ubuntu 24.04.5 VM (L1) ran under standalone QEMU/KVM on the original Archcraft laptop (L0). System libvirt inside L1 ran two CPU-only Ubuntu guests (L2), one at a time. This reproduced the workflow in a fresh nested environment on the same machine. Independent physical-hardware and nested GPU validation remain open.

| Layer | Observed versions |
|---|---|
| L0 Archcraft | Linux 7.2.11-arch1-1, QEMU 11.1.2, GnuPG 2.4.9 |
| L1 Ubuntu 24.04.5 | Linux 6.8.0-147-generic, QEMU 8.2.2, libvirt 10.0.0, virtinst 4.1.0, OVMF 2024.02, GnuPG 2.4.4, cloud-init 26.2 |
| L2 Ubuntu 24.04.5 | Linux 6.8.0-147-generic, actual KVM confirmed for A and B |

## Guest independence

Each guest had 2 vCPUs, 2 GiB RAM and a 30 GiB virtual disk. A was shut off before B booted.

| Check | Guest A | Guest B | Comparison |
|---|---|---|---|
| KVM, Secure Boot, NoCloud | Passed | Passed | Separate attended boots |
| Overlay, NoCloud ISO, UEFI NVRAM | Verified | Verified | Distinct, with one common backing base |
| Libvirt UUID and NIC MAC | Verified | Verified | Distinct |
| Cloud-init instance and OS machine IDs | Verified | Verified | Distinct |
| Ed25519 host pin and client key | Verified | Verified | Distinct |
| MAC-matched DHCP, authenticated SSH, wrong-pin refusal | Passed | Passed | Wrong pin rejected before authentication |
| Graceful shutdown | Confirmed off | Confirmed off | Both parked, autostart disabled |

## Final disposition

The signed Noble base digest matched before and after the lifecycles. The disposable outer Ubuntu VM shut down gracefully, its QEMU process exited and the loopback SSH port was released. The powered-off reproduction environment is retained privately. No artifacts were deleted.

Original Alpha, Beta and Delta remained off with exact baseline XML, distinct storage and correct backing chains. The original base digest and native GPU ownership passed the final audit. Full byte equality of the three original writable overlays was unmeasured.

For a separately approved repeat, use a disposable environment with working KVM, independent storage and NAT. Follow [CPU provisioning](../recipes/01-provision.md) sequentially and [the observed campaign gates](CAMPAIGN.md). Stop on uncertain ownership, failed authentication or ambiguous power state. Preserve partial artifacts and keep identifiers, keys and raw console evidence private.
