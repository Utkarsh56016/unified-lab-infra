# Foundation acceptance — 2026-11-28

Scope: bounded local hardware validation on a single station. Results are sanitized summaries of operator receipts; not independent portability or hardware certification. No VM, host or network changes were made for this export.

| Stage | Disposition |
|---|---|
| R0/R1/R2 | Verified signed Canonical base, independent overlay/seed/NVRAM/identities and CPU-only boots; Alpha uplift |
| C1–C4 | Exclusive managed GPU/HDA passthrough and native recovery on both GPU VMs |
| C6/C7 | Alpha/Beta R580 Open 580.178.04, NVML 4096 MiB, idle thermal and return |
| C8 | Both CUDA driver-API smoke tests PASS: 256 uint32 +7, 1024 bytes, checksum 34432, context cleanup |
| C9-A | Exact base digest/DAC, independent definitions/backing chains/pins/NAT and disabled VM autostart |
| C9-B | Beta GPU + Delta CPU bounded concurrency, minimum host available RAM 6792 MiB, PSI avg10 0; peer ED25519 keyscan matched pins, not authenticated peer login |
| C10-A/B | Normal host reboot and persistent readmission PASS; runtime mask absent as expected |
| C10-C | STOP on zero RPM during restart; rollback initially unverified |
| C10-C-D1 | Native rollback healthy, positive RPM and original NVML coupling |
| C10-C-R1 | PASS: runtime mask restored; zero reading at 0.30s recovered, three positive and six strict samples, EC retained/no NVML/FDs |
| C10-D | PASS: final post-reboot Beta GPU lifecycle and native recovery; future GPU admission HOLD DRM |
| C11 | PASS: final read-only parked foundation and docs review |

C10-D: three pre-cool samples >=3500 RPM, scoped holder release, VFIO pair, strict SSH, guest RTX 52 C at 0% over three samples, graceful stop, native 615.78.08, auto fans and audio endpoints restored, base unchanged. C11: all three off, native display/IOMMU, isolated auto NBFC, no pending restart, native GPU 1/4096 MiB used and no reported compute processes, NVIDIA nodes and render clear; primary DRM held by desktop/session processes. Base 0444 QEMU-owned and exact digest twice, profiles and storage/pins/NAT passed. Available RAM 11897/15310 MiB, swap 0, memory PSI averages 0, disk 105 GiB free; final CPU55.5/iGPU50/RTX52 C, fans1070/1058 RPM. Exit 0; no VM start. Historical accepted parked state only.

## Limits

No sustained thermal load, continuous startup/shutdown GPU telemetry, hard watchdog, functional AV, authenticated peer login, Alpha+Delta or all-three tests. Dual GPU owners prohibited. Zero RPM physical cause unknown. Base read-only by convention, not hardened immutability. Runtime mask and graphical release workaround are not permanent fixes. New kernel/driver/hardware/workloads require fresh admission. The later [CPU path was reproduced in nested Ubuntu](FRESH-HOST.md) on the same physical hardware. No historical mutation launcher is included; C8 guest payload extracted unchanged, its host admission must be rebuilt.

## Provenance

The private engineering archive preserves the original receipt-to-commit mapping. The C8 guest payload is identified in the [runtime checksum manifest](runtime.sha256).
