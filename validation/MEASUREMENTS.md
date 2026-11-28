# Reference station measurements

The observations below come from the 2026-11-28 operator receipts identified in the [acceptance record](ACCEPTANCE.md). They describe one HP Victus station. The new provisioning walkthrough has separate offline verification.

## Cooling and GPU temperature

![Three paired fan readings from GPU handoff and native return](../assets/charts/reference-cooling.svg)

The [chart source data](cooling.csv) contains three snapshots. Recreate the SVG with `python3 validation/render-cooling.py` from the repository root. The chart shows observed RPM by phase. Elapsed time and ramp rate between snapshots are unknown.

| Receipt / phase | CPU °C | iGPU °C | RTX °C | Observation |
|---|---:|---:|---:|---|
| C10-D pre-handoff | — | — | — | Both fans met the chosen 3500 RPM pre-cool guard for three consecutive samples. Last pair 5431/5390 RPM. |
| C10-D Beta guest | — | — | 52 | Three idle samples at 0% GPU utilization. |
| C10-D settled native return | 51.875 | 46 | 46 | Automatic cooling restored, 1928/2000 RPM. |
| C11 parked audit | 55.5 | 50 | 52 | All guests off, 1070/1058 RPM. |

A restart during C10-C returned zero readings and stopped the operation. C10-C-D1 observed healthy native automatic cooling after rollback. C10-C-R1 recorded a zero-reading sample at 0.30 s, followed by positive readings and a settled six-sample check. Physical fan speed during that transition is unknown. The reference guard and the selected observation windows are operator test conditions. Sustained-load capacity remains unmeasured.

## Resource envelope and concurrency

| Receipt | Mode or point | Available host RAM | Other host evidence |
|---|---|---:|---|
| C9-B | Beta GPU + Delta CPU, minimum observed | 6792 MiB | Memory PSI avg10 0 |
| C11 | All parked | 11897 of 15310 MiB total | Swap used 0 MiB, memory PSI averages 0, 105 GiB free disk |

The observed Beta + Delta mode configured 4 vCPU and 6 GiB combined guest RAM. That is derived from the guest profiles. Available host memory is a kernel estimate that changes with current workloads and caches.

| Mode | Evidence |
|---|---|
| Alpha GPU or Beta GPU individually | Managed passthrough, driver/NVML, bounded CUDA and native return observed |
| Delta CPU alone | Independent CPU boot, storage and guest identity checks |
| Beta GPU + Delta CPU | Bounded concurrency observed, peer keyscan matched prior pins |
| Alpha GPU + Delta CPU, or all three | Unverified |
| Alpha GPU + Beta GPU | Prohibited. Both reference definitions claim the same PCI functions. |

## CUDA correctness

| Guest | Elements | Round-trip payload | First / last | Checksum | Context cleanup |
|---|---:|---:|---|---:|---|
| Alpha | 256 | 1024 bytes each direction | 7 / 262 | 34432 | PASS |
| Beta | 256 | 1024 bytes each direction | 7 / 262 | 34432 | PASS |

The kernel adds 7 to each unsigned integer from 0 through 255. The test checks every returned value. These are correctness observations for a bounded payload, with no throughput or latency measurement.
