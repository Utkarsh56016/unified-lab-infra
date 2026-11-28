# Architecture

Observed station: HP Victus, Ryzen 5 5600H (12 logical CPUs), nominal 16 GB RAM, AMD integrated display GPU, RTX 3050 Laptop GPU (4096 MiB). Archcraft host kernel 7.2.11-arch1-1, native NVIDIA 615.78.08, NBFC-Linux 0.5.4; Ubuntu 24.04.5 guests, validated kernel 6.8.0-147-generic and GPU guests R580 Open 580.178.04. These are observations, not current package recommendations.

## Compatibility

| Configuration | Support |
|---|---|
| HP Victus / Archcraft / RTX 3050 reference station | Bounded foundation observed. See [acceptance](../validation/ACCEPTANCE.md) for exact limits. |
| x86-64 Linux with KVM, UEFI and system libvirt | Documented CPU-only path. Reproduced in fresh nested Ubuntu on the reference laptop. Independent physical-hardware validation remains open. |
| Other GPU passthrough hosts | Hardware-specific admission required. Establish a working host display or management path, IOMMU grouping, cooling and device recovery. |
| Other guest architectures, firmware modes, network topologies or multi-guest GPU configurations | Unverified. Treat them as separate experiments. |
| No KVM, mixed IOMMU group with a host-critical device, no safe GPU recovery path, or two guests claiming the same PCI functions | Outside the applicable path. Use CPU-only when the blocker affects only GPU passthrough. |

## Storage and identities

```mermaid
flowchart TB
  base["Authenticated read-only qcow2 base"]
  a["Alpha writable overlay"] -->|"Backs onto"| base
  b["Beta writable overlay"] -->|"Backs onto"| base
  d["Delta writable overlay"] -->|"Backs onto"| base
  a --> ai["Alpha guest · private seed + NVRAM"]
  b --> bi["Beta guest · private seed + NVRAM"]
  d --> di["Delta guest · private seed + NVRAM"]
```

Base exact verified SHA256 04e8f2461a16a44e78a370284471f29616cdd9baf1893df25807b71f985b6c94 (Canonical released 20261017). Mode 0444 plus controlled parent directories, exact digest and QEMU read/not-write checks. P3 observed the base owner transition from root to the verified QEMU service account, consistent with libvirt DAC management. Mode 0444, the digest and read/no-write checks still passed. The owner can change permissions, so filesystem immutability requires other controls. Each guest has its own libvirt UUID, MAC, cloud-init instance ID, machine ID, SSH host keys, disk and UEFI NVRAM. Do not clone booted guest identities. Sparse virtual capacity is not consumed physical space.

## Network and SSH

```mermaid
flowchart TB
  outside["Upstream network"] <-->|"Guest egress via host NAT"| bridge["Libvirt NAT bridge · virbr0"]
  host["Host SSH client"] -->|"Direct SSH on bridge subnet"| bridge
  dhcp["Libvirt DHCP service"] -->|"Lease by guest MAC"| bridge
  bridge <--> tap["Per-guest tap + virtio NIC"]
  tap <--> guest["Guest IPv4 address"]
```


System libvirt qemu:///system; validated default NAT virbr0, 192.168.122.1/24 with DHCP, network persistent/active/autostart; VM autostart disabled. Revalidate routes and any VPN policy routing; avoid overlaps (e.g. 192.168.0.0/16 covers the default NAT). NAT does not isolate guests from each other. Never expose passwordless sudo to an untrusted network.

Resolve a fresh lease by actual VM MAC; historical IP is not proof of destination. Use a dedicated client key, a scoped known_hosts file, exact verified ED25519 fingerprint and strict SSH options. Existing Delta used an older IP-shaped lookup label; preserve the verified lookup locally until explicitly normalized. No trust-on-keyscan alone.

## GPU ownership

```mermaid
stateDiagram-v2
  [*] --> Native
  Native --> Admission: Fresh host checks
  Admission --> Hold: Holder, cooling or topology conflict
  Hold --> Admission: New evidence
  Admission --> Guest: Attended managed VFIO transfer
  Guest --> Validate: Guest driver, NVML and CUDA smoke
  Guest --> Return: Graceful shutdown requested
  Validate --> Return: Graceful shutdown requested
  Return --> Native: Confirm off, native drivers and auto cooling
  Return --> Inspect: Ownership or cooling uncertain
  Inspect --> Native: Native recovery verified
  Native --> Hold: Primary DRM held after hot return
```


Native: host NVIDIA VGA bound to nvidia; HDA bound to snd_hda_intel; AMD drives internal panel. Observed NVIDIA pair IDs 10de:25a2 and 10de:2291 in one exact two-function IOMMU group. Derive current BDFs from fresh evidence, not this document. Managed libvirt hostdev transfers both functions to vfio-pci for one guest. Host RTX metrics unavailable while detached; guest NVML gives RTX temperature after SSH readiness.

NBFC controls shared physical fans via the EC. NVML mapping inside NBFC can hold GPU descriptors even if nvidia-smi reports no compute process. A runtime service-local mask of the exact resolved NVML library released those descriptors while retaining EC access. Fixed measured fan operation is required during passthrough; verify native ownership and restore automatic control after graceful guest shutdown. Desktop DRM holders can reappear during hot return; node numbers can change. See [GPU operation](../recipes/02-gpu-operation.md).

Supported observed modes: Alpha alone, Beta alone, Delta alone, bounded Beta GPU + Delta CPU. Alpha+Delta and all-three untested; never simultaneous GPU owners. No sustained load or hardware-wide certification.

## Verified provisioning

```mermaid
flowchart TB
  manifest["Dated image and signed manifest"] --> check["Admit signer, digest and qcow2 format"]
  check --> base["Copy and recheck base digest"]
  base --> overlay["Create overlay"]
  seed["Generate unique NoCloud ISO"] --> xml["Dry-run XML preview"]
  overlay --> xml
  xml --> define["Review and define"]
  define --> boot["Boot CPU-only and validate guest"]
  boot --> park["Graceful shutdown · confirm guest off"]
  park -.->|"Optional · separate approval"| gpu["Admit GPU and review inactive hostdev definition"]
  gpu --> vfio["Attended cold start · managed VFIO handoff"]
```

## SSH trust

```mermaid
flowchart TB
  console["Trusted serial console"] --> pin["Scoped Ed25519 host pin"]
  mac["Domain MAC + DHCP lease"] --> dst["Current guest endpoint"]
  pin --> strict["Strict SSH"]
  dst --> strict
  strict -->|"Correct pin"| auth["Authenticate with dedicated client key"]
  strict -->|"Wrong pin"| refuse["Reject before authentication"]
```

## Reference cooling safeguards

These steps describe the Victus campaign. CPU-only operation uses no NBFC or NVIDIA utilities.

```mermaid
flowchart TB
  native["Native GPU · EC fans automatic"] --> admission["Verify temperatures, holders and cooling control"]
  admission -->|"Admitted"| fans["Apply reference fixed cooling and verify RPM"]
  admission -->|"Conflicting or missing evidence"| hold["Hold before handoff"]
  fans --> guest["Pass through GPU · observe guest and host"]
  guest --> off["Graceful shutdown"]
  off --> return["Verify native drivers and restore automatic cooling"]
  off -->|"State uncertain"| hold2["Inspect ownership and cooling before proceeding"]
```

## Nested reproduction

```mermaid
flowchart TB
  l0["L0 Archcraft · original lab parked"] --> l1["L1 fresh Ubuntu · standalone QEMU/KVM + user NAT"]
  l1 --> stack["L1 system libvirt, independent NAT and verified base"]
  stack --> a["L2 Guest A · boot, verify and park"]
  a -->|"A confirmed off before B boots"| b["L2 Guest B · boot, verify and park"]
  stack -.->|"Same base, independent paths"| b
  b --> park["Park L1 · audit original L0"]
```

## Evidence gates

```mermaid
flowchart TB
  intake["Admit source and environment"] --> gate{"Required evidence present?"}
  gate -->|"Yes"| window["Execute one approved gate"]
  gate -->|"No"| stop["Stop and preserve state"]
  window --> outcome{"Result and final state verified?"}
  outcome -->|"Yes"| next["Record receipt and admit next gate"]
  outcome -->|"No"| stop
  stop --> inspect["Diagnose with read-only evidence"]
  inspect --> gate
```

Solid arrows describe flow or transition. Dashed arrows mark optional paths or supporting relationships. Edge labels give the exception or condition. See the [campaign findings](../validation/CAMPAIGN.md) and [visual conventions](VISUALS.md).
