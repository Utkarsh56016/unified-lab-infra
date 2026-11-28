# Human operator guide

## Existing station

Read STATE.md and [read-only inventory](../recipes/00-inspect.md). Choose the required guest, not all three. Check actual inactive XML, storage topology, RAM/PSI/free disk, network and current host state. Do not provision the existing lab again.

Delta is CPU-only: after verified all-off admission, reviewed XML/backing/identity/NAT and explicit approval, start only Delta using `virsh -c qemu:///system start vm-delta`. For Alpha/Beta, ordinary start transfers the GPU; follow [GPU operation](../recipes/02-gpu-operation.md). A CPU-only Alpha/Beta run requires a separately reviewed reversible inactive XML copy with both hostdev entries removed and exact original XML restored after shutdown. Do not edit a live definition or lose the original.

Discover the lease and match MAC. Use strict SSH per [inventory](../recipes/00-inspect.md). Verify guest hostname, identity and kernel before workload operations. Shutdown normally using `virsh -c qemu:///system shutdown DOMAIN` (replace DOMAIN), poll domstate until actually shut off. If timeout or ownership ambiguous, inspect rather than force destroy. After GPU return verify both native drivers, native NVML, auto cooling, audio defaults/endpoints, XML and base; next GPU admission is distinct.

## Reboot / troubleshooting

Save work, verify all guests off and native cooling healthy, capture boot identity and state, explicitly approve normal reboot. After login recheck persistent definitions, NAT, SSH trust, kernel/driver, IOMMU/display and NBFC. Runtime /run mask is expected to disappear. If needed follow separate reviewed isolation restoration in [GPU operation](../recipes/02-gpu-operation.md); never blindly restart NBFC. Revalidate on version changes.

DRM hot-add holders: save work, normal graphical logout/login has released them in prior runs. Re-audit PCI-derived nodes and full invariants; if still held, stop. No process killing, rebind or reboot just to clear a parked host.

If cooling unsafe, prioritize normal shutdown over finishing a test. If PCI ownership or shutdown outcome uncertain retain elevated cooling where safe and inspect. Do not chain speculative fixes.

## New station or experiment

For new provisioning only, follow [recipe 01](../recipes/01-provision.md). Keep one authenticated base, per-instance overlays and independent identity. Do not modify the base. Review a local profile with verified paths, PCI identity, resource bounds and trust pins before operations.

For a new engineering experiment record its own purpose, scope, exact environment, resource/thermal constraints, network plan, success and recovery criteria. Workloads are outside the foundation scope. For a short already-admitted GPU smoke, see [recipe 03](../recipes/03-smoke.md). No uncontrolled long GPU workload is implied by the smoke result.

## Troubleshooting decisions

```mermaid
flowchart TB
  fault["Unexpected result"] --> phase{"Where did it occur?"}
  phase -->|"Before boot"| pre["Check memory, disk, XML, IOMMU and holders"]
  phase -->|"Guest startup"| guest["Check lease/MAC, console, SSH pin and module ABI"]
  phase -->|"GPU ownership or shutdown"| gpu["Check actual ownership and cooling"]
  pre --> hold["Hold operation while evidence is unresolved"]
  guest --> hold
  gpu --> heat{"Cooling unsafe?"}
  heat -->|"Yes"| off["Prioritize safe normal shutdown"]
  heat -->|"No"| inspect["Retain monitored cooling and inspect"]
```

| Symptom | Evidence to collect before a retry |
|---|---|
| Insufficient resources | Current `MemAvailable`, memory PSI, disk headroom and admitted concurrency. Start fewer guests or reduce a new profile after review. |
| No lease or SSH refusal | Match inactive XML MAC to DHCP lease and check guest console for cloud-init progress. A changed key requires independent verification. |
| PCI held before boot | Derive nodes from current PCI/sysfs and inspect exact descriptors. Preserve native state while ownership conflicts remain. |
| Guest module or NVML mismatch | Check guest PCI enumeration, running ABI, module vermagic and signing, then review guest package selection. CUDA stays on hold. |
| Shutdown exceeds the expected window | Inspect libvirt state, both PCI drivers and cooling. A shutdown request alone proves neither power-off nor native recovery. |
