# Validation campaign

These summaries use accepted operator receipts dated 2026-11-28. The gate IDs identify the underlying private evidence. The actual runtime source was [recorded by content digest](runtime.sha256). The following documentation changes carry that evidence forward.

| Phase | Evidence | Result |
|---|---|---|
| Reference foundation | C6–C8 | Alpha and Beta each passed exclusive managed GPU attachment, R580 Open 580.178.04, NVML 4096 MiB and 256-element CUDA checksum 34432 with context cleanup. |
| Reference recovery | C9–C11 | Bounded Beta GPU + Delta CPU concurrency, reboot readmission, native drivers and cooling restored. Primary DRM holders still required fresh admission for a subsequent boot. |
| P1 | Initial private release review | Standalone guides, signed-image verifier, seed builder and disposable fixtures reviewed. |
| P2 | Offline regression | Committed fixtures covered signed image, digest refusal, independent overlays, seed replay, provisioning guards and SSH enrollment. |
| P3 | A0–A5 | Admitted disposable L1, reproduced two sequential L2 lifecycles, parked L1 and audited the original lab. |

## Stops and verified corrections

| Gate | Observation | Verified correction |
|---|---|---|
| A0 | Available memory fell below the outer VM admission floor. | Read-only readmission passed before staging. The floor was a campaign guard. |
| A3-0 | Exit status 0 arrived without transfer or final receipt markers. | Guarded resume verified the exact archive and completed the missing stages. SSH stdin consumption was the leading explanation. |
| A3-1 | Ubuntu's older Sequoia CLI rejected the fixture invocation. | Fixture generation moved to GnuPG. The full suite passed on Archcraft 2.4.9 and Ubuntu 2.4.4, including signing subkeys and negative checks. |
| A3-2b | Residual swap and later aggregate pressure-counter equality blocked the first definition. | Read-only observations supported a narrower measured admission. Fresh admission preceded definition and boot. |
| A4-B / D1 | The stage required permanent root ownership. Inspection found the verified QEMU service owner, mode 0444 and unchanged digest. | The corrected operator check admitted either expected owner while retaining digest, type, permissions and path checks. |
| A4-B retries | The virsh output contained a valid domain name followed by an empty record. Sorting moved the empty record first, and Bash command substitution preserved the leading newline. The resulting string failed the exact inventory comparison. | Corrected normalization and failure reporting preceded B's successful lifecycle. |

## Nested resource and thermal evidence

![Available memory at selected physical and nested host checkpoints](../assets/charts/p3-memory.svg)

| Receipt | L0 CPU °C | AMD iGPU °C | NVIDIA GPU °C | Fan 1 / 2 RPM |
|---|---:|---:|---:|---:|
| A3-2c after A boot | 56.5 | 50 | — | 1085 / 1070 |
| A4-C after B shutdown | 56 | 49 | — | 1083 / 1090 |
| A5 final parked audit | 56 | 50 | 49 | 1070 / 1076 |

L0 and L1 use different memory pools. The snapshots show available memory at named observations. Workloads and caches may have changed between them. A5 ended with 42 MiB swap used and PSI averages of zero. Cumulative memory PSI totals increased after A4-C, so the averages do not establish a stall-free interval.

See [reference thermal and fan observations](MEASUREMENTS.md), [the P3 independence matrix](FRESH-HOST.md) and [the original foundation acceptance](ACCEPTANCE.md).
