# Attended GPU lifecycle

This is a human-reviewed procedure, not a runnable launch script. Historical source was hardware- and boot-specific. Do not replay it, substitute stale PIDs or skip checks. Requires physical supervision, one approved GPU owner and a fresh verified profile. No continuous hard watchdog was established.

## Hardware admission and guest preparation

Start with a verified CPU-only guest. On the host, establish the potential display and audio PCI functions with `lspci -Dnnk`. Resolve their `iommu_group` and enumerate the complete group under sysfs. Every member needs an explicit disposition. Hold if the group includes an unrelated device needed by the host. Confirm the host has a usable display or management path independent of the passthrough GPU. Check firmware/IOMMU support, device reset and native reattach feasibility, and cooling behavior without native NVIDIA access. Read [libvirt's PCI host-device documentation](https://libvirt.org/formatdomain.html#host-device-assignment).

While the guest is off, save its inactive XML privately and prepare a candidate copy. Preserve its UUID, firmware, storage, network and guest identity. Add one managed PCI hostdev entry per admitted function under `<devices>`. Use the confirmed host BDF split into domain, bus, slot and function. The example attributes are deliberate placeholders.

```xml
<hostdev mode="subsystem" type="pci" managed="yes">
  <source><address domain="0xDDDD" bus="0xBB" slot="0xSS" function="0xF"/></source>
</hostdev>
```

Review the exact XML delta and run `virt-xml-validate` if available. After approval, define the reviewed XML with `virsh -c qemu:///system define --validate CANDIDATE.xml` and inspect the resulting inactive definition. The approved original XML provides rollback after confirmed power-off and native ownership recovery. Keep VM autostart disabled.

Choose an Ubuntu driver package supported by the actual GPU and guest kernel ABI. Review the distro recommendation, Secure Boot signing status and package simulation before installing. Compare the installed module version and vermagic to the booted kernel. Driver installation or reboot during GPU ownership requires its own supervised test window and cooling plan. A failed module or NVML check blocks CUDA. The validated reference combination was R580 Open 580.178.04 with 6.8.0-147-generic.

## Reference station procedure

The remaining NBFC, EC, NVML and graphical-session steps apply to the tested HP Victus/Archcraft station. For other hardware, establish a cooling and recovery procedure for that machine before attempting passthrough. Keep external displays or services that require the passthrough GPU out of the admitted session, and stop on any device holder or unclear ownership. A CPU-only lab can run without this procedure.

### Native admission

All guests off (unless separately approved Beta+Delta concurrency). Verify original XML/backing/base, SSH pin, available RAM and PSI, NAT, native NVIDIA/HDA pair, exact two-function IOMMU group, AMD panel connected and NVIDIA displays disconnected. Historical available RAM guards: Alpha >=10240 MiB, Beta >=6144 MiB; check fresh pressure too. Derive actual BDFs/DRM and audio nodes from PCI, never hardcode card numbers. CPU/AMD <70 C, RTX <65 C, both RPM positive are historical test guards, not rated limits.

Confirm NBFC model/service/PID, both fans auto and noncritical, EC FD retained, no NVIDIA FDs/NVML maps, exact verified runtime drop-in and config/unit/library hashes, no pending service job. If native NBFC has NVML holders, separately restore isolation below. If DRM held, normal graphical logout/login after saving work, then repeat admission; no force.

### Approved handoff

After explicit approval, capture prior active audio units/defaults and original XML, then for the verified NBFC model use `nbfc set -s 100`. Check both targets fixed 100, three consecutive samples both >=3500 RPM, temperatures within guards. Stop only the previously active PipeWire/WirePlumber units needed to release audio (historical set pipewire-pulse.socket, pipewire.socket, pipewire-pulse.service, wireplumber.service, pipewire.service). Verify every scoped NVIDIA, PCI-derived DRM and HDA character device holder clear using root fuser. Recheck current state and thermal conditions immediately before one managed libvirt start; if ambiguous, stop, retain cooling and inspect. Do not invoke native nvidia-smi after detachment.

Verify both functions bound to vfio-pci and only admitted guest running. Strict SSH to current verified lease; check expected identity, guest NVIDIA module/ABI, GPU/VRAM and thermal readings. Monitor host CPU/AMD/fans and guest RTX; preserve fixed measured cooling until native return. For a bounded smoke follow recipe 03. No unrestricted long workload. If temperatures unsafe, stop and prioritize safe shutdown.

### Return and recovery

Request graceful guest shutdown and poll state to confirmed off; historical bound 90 seconds, not proof of safe forced stop. Verify native pair and native NVML, then `nbfc set -a` after confirming cooling service still expected. Restore previously active audio units and defaults, confirm auto/noncritical, positive RPM and settled temperatures, XML and base unchanged. Endpoint enumeration is not functional AV testing. Record native recovery and future GPU boot admission separately. If ambiguous ownership or recovery failure retain elevated cooling where safe; manual inspection, no force destroy/rebind/kill, no blind restart. If unsafe cooling prioritize normal host shutdown.

### Reboot and runtime isolation

Normal reboot only with all guests off, native cooling healthy, saved work and explicit approval. Capture boot ID before; after login verify changed boot ID, kernel/driver/library, native pair/display, persistent XML/storage/SSH/NAT and current service. Runtime isolation under /run disappears by design.

On the observed host, the service-only systemd drop-in had contents:
```ini
[Service]
InaccessiblePaths=/REPLACE_WITH_VERIFIED_RESOLVED_NVML_LIBRARY
```
Use only a separately reviewed dedicated runtime drop-in under /run/systemd/system/nbfc_service.service.d, no preexisting conflicting drop-ins, exact root-controlled path/bytes and owner. Before any restart, verify same boot/native/all-off, thermal/RPM, actual resolved NVML library/hash, config/unit hashes, current PID, EC and baseline NVML/FD ownership; explicit approval. Daemon-reload and one attended monitored restart. Historical transition had zero reading at 0.30s then recovery; 8-second transition-only zero grace and nominal 15-second deadline, unchanged temperature guards, three positive RPM samples after restart success then six strict steady-state samples. These were chosen bounds, not hard watchdogs. Verify new PID/model/auto/noncritical/EC, no NVML maps or NVIDIA FDs, exact drop-in and fresh holder audit. If uncertain do not chain another restart; inspect cooling/job/override state and safely recover only owned unchanged file with fresh evidence. Never restart NBFC during guest GPU ownership, never mask globally or replay failed firmware handback.
