<p align="center">
  <img src="assets/brand/unified-lab.png" alt="Unified Lab logo: two illustrated purple graphics cards" width="144" height="144">
</p>

<h1 align="center">Unified Lab</h1>

<p align="center"><strong>Reproducible Linux virtualization for systems and GPU infrastructure experiments.</strong></p>
<p align="center">KVM / QEMU · libvirt · QCOW2 · cloud-init · VFIO</p>
<p align="center">
  <a href="https://utkarsh56016.github.io/unified-lab-infra/">AI Onboarding Website</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#architecture">Architecture</a> ·
  <a href="#validation">Validation</a> ·
  <a href="#documentation">Documentation</a> ·
  <a href="LICENSE">MIT license</a>
</p>

---

Unified Lab is a documented, reproducible foundation for building independent Linux virtual machines on a single x86-64 host. It combines authenticated cloud images, copy-on-write disks, per-guest identities and standard libvirt networking, with an optional, supervised PCI passthrough path for GPU workloads.

It is intended for engineers who need a controlled environment to study Linux, networking, virtualization and AI infrastructure without repeatedly rebuilding the underlying laboratory. **It is not a new hypervisor, scheduler or orchestration framework.** The project uses existing infrastructure primitives directly and supplies small verification helpers, explicit operating procedures and measured validation evidence.

| Reference station | Reproduction | GPU correctness |
| --- | --- | --- |
| 3 independent VM profiles | 2 sequential nested KVM guest lifecycles | 2 separate CUDA smoke-test passes |
| One shared verified base | Fresh Ubuntu environment; same physical host | Exclusive GPU ownership; native recovery |

## Design principles

| Principle | Implementation |
| --- | --- |
| Minimal abstraction | QEMU/KVM executes guests; system libvirt manages their definitions and lifecycle. No custom VM daemon. |
| Verified inputs | Admit a Canonical signing key independently; verify the signed manifest, digest and image format before creating guests. |
| Independent guests | Separate QCOW2 overlays, NoCloud seeds, UEFI variables, UUIDs, MAC addresses and SSH identities. |
| Explicit trust | Enroll the guest's Ed25519 host key from its trusted serial console and match its current lease to its actual MAC. |
| Controlled hardware ownership | One admitted VM owns the GPU and associated audio function at a time; confirm native return and cooling recovery. |
| Evidence before mutation | Check prerequisites and current state, approve the operation, verify its outcome and stop on ambiguous evidence. |

## Architecture

The reference station uses an AMD iGPU for the host display and an RTX 3050 Laptop GPU for exclusive passthrough. Alpha and Beta can each use the discrete GPU, but never simultaneously. Delta is a CPU-only control guest.

```mermaid
flowchart TB
  host["Physical Linux host · AMD iGPU display"] --> libvirt["System libvirt · qemu:///system"]
  libvirt --> kvm["QEMU / KVM"]
  kvm --> a["Alpha · GPU-capable"]
  kvm --> b["Beta · GPU-capable"]
  kvm --> d["Delta · CPU-only"]
  rtx["Discrete RTX GPU + audio function"] -.->|"Exclusive managed VFIO handoff"| kvm
  nat["Default NAT · virbr0 · DHCP"] --- kvm
```

The GPU handoff above is optional and requires separate hardware admission. CPU-only operation does not require NVIDIA drivers, VFIO attachment or the reference laptop's cooling utilities.

### Shared base, independent state

```mermaid
flowchart TB
  a["Guest A"] --> oa["Writable overlay A"]
  b["Guest B"] --> ob["Writable overlay B"]
  oa -->|"Backing file"| base["Authenticated base · QCOW2 · read-only policy"]
  ob -->|"Backing file"| base
  a --- ia["Seed A + NVRAM A"]
  b --- ib["Seed B + NVRAM B"]
```

The overlay records guest writes; unchanged blocks are read from the backing image. Keep the base at its admitted absolute path while any overlay depends on it. Verify its digest, file type, ownership, mode and QEMU read/no-write access. Mode `0444` is a permission policy, not filesystem immutability. Sparse virtual disk capacity is not the same as allocated host storage.

Each NoCloud seed establishes a separate instance identity and authorized client public key. Fresh per-guest storage and firmware avoid reusing the state of an already booted image. NAT supplies connectivity, but **does not isolate guests from each other**.

[Read the complete architecture and trust flows →](docs/ARCHITECTURE.md)

## Reference profiles

| Guest | vCPU | RAM | Virtual disk | Intended role |
| --- | ---: | ---: | ---: | --- |
| Alpha | 4 | 8 GiB | 64 GiB | Primary GPU experiment guest |
| Beta | 2 | 4 GiB | 40 GiB | Independent GPU experiment guest |
| Delta | 2 | 2 GiB | 30 GiB | CPU-only control / supporting guest |

These are configured capacities, not measured utilization. The observed hardware was an HP Victus with Ryzen 5 5600H (12 logical CPUs), nominal 16 GB RAM and RTX 3050 Laptop GPU (4096 MiB VRAM).

| Layer | Observed reference stack |
| --- | --- |
| Host | Archcraft Linux, kernel `7.2.11-arch1-1`, QEMU `11.1.2`, native NVIDIA `615.78.08` |
| Guest | Ubuntu `24.04.5`, kernel `6.8.0-147-generic`, UEFI / NoCloud |
| GPU guest | NVIDIA R580 Open `580.178.04`, NVML, CUDA Driver API |
| Fresh nested host | Ubuntu `24.04.5`, QEMU `8.2.2`, libvirt `10.0.0`, virt-install `4.1.0` |

These are historical observations, not package pins or current-version recommendations. Start with the [CPU-only profile](profiles/cpu-only.example.yaml) and record verified local capabilities privately.

## Quick start

Use the [AI onboarding guide](docs/AI-QUICKSTART.md) or open the [static website source](site/) locally. The manual path starts below.

**Start with one CPU-only guest.** Use a fresh or explicitly authorized host, and preserve existing VM definitions, storage and identities.

1. Check hardware virtualization, `/dev/kvm`, system libvirt, UEFI, available memory and disk, and NAT/VPN route overlap. Follow the [host prerequisites](recipes/01-provision.md#host-prerequisites) and [read-only inventory](recipes/00-inspect.md).
2. Download a dated Ubuntu Noble image and signed manifest. Verify the independently admitted primary signer, unique manifest entry, SHA-256 and standalone QCOW2 format.
3. Install the admitted base in a dedicated directory. Create a fresh overlay and a per-guest NoCloud ISO using the seed helper. Review the `virt-install --print-xml --dry-run` output before defining the domain.
4. Define and boot the guest after review. Verify cloud-init, console-bound SSH trust, hostname, disk and firmware state. Gracefully shut down and confirm it is off before adding another guest or preparing GPU attachment.

The [CPU provisioning walkthrough](recipes/01-provision.md) contains the exact commands and expected checks. For an existing installation, use the [operator guide](docs/HUMAN-GUIDE.md) instead of provisioning again.

### Offline verification

From the repository root, with the [test prerequisites](tests/README.md) installed:

```bash
sha256sum -c validation/runtime.sha256
bash tests/offline.sh
```

The regression creates disposable signing keys, sparse images and seed media. It exercises valid and invalid signatures, digest rejection, independent backing chains, seed schema and replay refusal, provisioning guards and SSH pin formatting. It requires neither a GPU, KVM, libvirt, root privileges nor network access. Expected suite result: `OFFLINE_REGRESSION=PASS`.

### Optional GPU path

After CPU validation and confirmed shutdown, follow the [attended GPU lifecycle](recipes/02-gpu-operation.md). Verify IOMMU group membership, host display independence, native drivers, current device holders, reset/recovery feasibility and cooling. Review the inactive XML before adding the managed PCI functions. On the reference station, an NBFC service-local NVML isolation procedure preserves embedded-controller fan access while releasing GPU descriptors; this is not a universal laptop cooling solution.

On an admitted GPU guest, the [CUDA smoke test](recipes/03-smoke.md) checks the actual driver API. Gracefully shut down, confirm the guest is off, verify native NVIDIA/HDA ownership and restore automatic cooling. Native recovery is not automatic approval for another GPU boot: desktop DRM holders can reappear.

## Validation

The accepted reference foundation and fresh-environment reproduction are documented as sanitized operator evidence dated November 28, 2026. They establish bounded correctness, not production certification or a sustained-load benchmark.

| Validation area | Observed result | Evidence |
| --- | --- | --- |
| Image and storage trust | Authenticated base; independent backing chains; digest unchanged | [Acceptance](validation/ACCEPTANCE.md) |
| Exclusive GPU transfer | Alpha and Beta separately passed managed passthrough, NVML and native recovery | [Acceptance](validation/ACCEPTANCE.md) |
| CUDA correctness | 256 unsigned integers, +7 per element, checksum **34432**, context cleanup in both guests | [Measurements](validation/MEASUREMENTS.md#cuda-correctness) |
| Bounded concurrency | Beta GPU + Delta CPU; minimum observed available host RAM **6792 MiB** | [Measurements](validation/MEASUREMENTS.md#resource-envelope-and-concurrency) |
| Reboot and recovery | Post-reboot Beta lifecycle passed; next GPU admission remained HOLD for DRM holders | [Acceptance](validation/ACCEPTANCE.md) |
| Offline regression | Passed on Archcraft and Ubuntu 24.04.5 at the recorded runtime source | [Campaign](validation/CAMPAIGN.md) |
| Fresh nested reproduction | Two sequential KVM boots, isolated identities, strict SSH, wrong-pin rejection and graceful shutdown | [Fresh-host receipt](validation/FRESH-HOST.md) |
| Original lab audit | Three original VMs off; exact baseline XML, accepted storage topology and native GPU ownership | [Fresh-host receipt](validation/FRESH-HOST.md#final-disposition) |

### Fresh-environment reproduction

A disposable Ubuntu L1 VM ran under standalone QEMU/KVM on the physical Archcraft L0. System libvirt inside L1 provisioned two independent CPU-only L2 guests (each 2 vCPU, 2 GiB RAM and 30 GiB virtual disk). Guest A was confirmed off before B booted. Both passed console-key trust, wrong-host-pin rejection before authentication, runtime identity and storage independence, and graceful shutdown. The outer VM shut down normally and the original lab passed its scoped integrity audit.

![Available memory at selected physical and nested host checkpoints](assets/charts/p3-memory.svg)

*MemAvailable snapshots from distinct L0 and L1 memory pools; not continuous performance measurements. Other workloads and caches may change between readings.*

### Hardware recovery evidence

![Reference station fan speeds before GPU handoff, after native return and at the final parked audit](assets/charts/reference-cooling.svg)

*Three observed fan-speed pairs from the reference GPU lifecycle and parked audit. Elapsed time between samples is unknown. These values are neither fan ramp rates nor hardware limits.*

The [campaign report](validation/CAMPAIGN.md) includes the actual stops and verified corrections, including fixture portability, libvirt DAC ownership and domain inventory parsing. Chart [source data and renderers](docs/VISUALS.md) are versioned with the documentation. Runtime file bytes are bound by the [SHA-256 manifest](validation/runtime.sha256).

## Scope and safety

- The fresh Ubuntu reproduction ran on the same physical laptop using nested KVM; independent physical-hardware portability and nested GPU operation remain unverified.
- Only bounded Beta GPU + Delta CPU concurrency was observed. Alpha + Delta and all-three modes are untested; simultaneous Alpha/Beta GPU ownership is prohibited.
- No sustained GPU throughput, latency or thermal-load benchmark, production watchdog or functional AV certification was established. Original writable-overlay byte equality was unmeasured.
- The reference GPU/thermal procedure is hardware-specific. Revalidate actual host state for each new operation; stop on uncertain ownership, failed trust or unsafe cooling. Keep VM autostart disabled.
- Kubernetes, HAMi, container runtimes and workload-specific stacks are not installed by this foundation. They are potential downstream experiments, not delivered features.

## Documentation

| Start here | What it covers |
| --- | --- |
| [Architecture](docs/ARCHITECTURE.md) | Storage, networking, trust, GPU ownership and evidence gates |
| [Operator guide](docs/HUMAN-GUIDE.md) | Daily use, admission, troubleshooting and recovery |
| [Recipes](recipes/README.md) | Read-only inspection, CPU provisioning, GPU lifecycle, CUDA smoke test |
| [CPU starter](profiles/cpu-only.example.yaml) · [Historical station](profiles/station.example.yaml) | Plan one CPU guest and consult reference evidence |
| [Validation campaign](validation/CAMPAIGN.md) | Sanitized receipts, failure analysis and reproduction |
| [Foundation acceptance](validation/ACCEPTANCE.md) | Reference hardware evidence and limitations |
| [Offline regression](tests/README.md) | Test requirements and coverage |
| [Visual conventions](docs/VISUALS.md) | Logo, editable diagrams and chart regeneration |
| [Operator checkpoint](STATE.md) / [Agent instructions](AGENTS.md) | Historical baseline, safe continuation and review boundaries |

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) for narrowly scoped changes, reproducible evidence and offline checks. Use the [security reporting policy](SECURITY.md) for vulnerabilities; never publish keys, raw host logs or private identifiers.

Project-owned source, documentation and figures are available under the [MIT License](LICENSE). External dependencies retain their own terms.
