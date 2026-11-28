# Bounded guest CUDA smoke

Only after fresh GPU operation admission, verified guest identity/ABI/driver, fixed measured host cooling and thermal supervision. This payload is the exact historical C8 driver-API body extracted from the validated source (not the host mutation launcher). It requires Python 3, libcuda.so.1, one CUDA device compatible with PTX sm_80 and accessible NVIDIA UVM device. Admit these requirements before selecting the workload. The guest NVIDIA driver must expose every driver API entry point used by the payload and accept its PTX version and `sm_80` target on the visible device. Require one visible CUDA device and usable UVM. If any requirement is unsupported or unknown, retain CPU-only operation or separately review a hardware-appropriate validation plan. No CUDA toolkit or ML framework. Do not run on an unadmitted host GPU or on Delta.

In the admitted guest, confirm nvidia-smi and current temperature, accessible /dev/nvidia-uvm. Historical C8 loaded nvidia_uvm with guest sudo under separate approval if needed. Do not load modules on the host. Transfer only this source file via already verified SSH, or feed its exact bytes to guest Python. Run in the guest with bounded timeout:
```bash
timeout --kill-after=3s 25s /usr/bin/python3 -I -u cuda-smoke.py
```
Monitor host CPU/AMD/fans and guest RTX before/during/after; a process timeout is not a hardware watchdog. If timeout, thermal/ownership/identity failure or cleanup marker absent, STOP and inspect actual guest/host state; no blind retry.

Expected historical result:
```text
CUDA_DRIVER_API_VERSION=13000
CUDA_RESULT=PASS elements=256 bytes=1024 first=7 last=262 checksum=34432
CUDA_CONTEXT_DESTROYED=PASS
```
Driver API version is historical; verify actual admitted version rather than inventing it. Correctness requires exact output and context cleanup. This small compute/transfer is not a performance benchmark, sustained stress or general CUDA compatibility test. Gracefully shut down and verify native recovery per recipe 02.
