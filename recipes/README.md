# Recipes

Human-reviewed procedures, not a controller. Never run these as a batch. All mutations require fresh admission and explicit approval. The CPU-first workflow passed in fresh nested Ubuntu on the reference machine. Other physical hosts and GPU portability remain unverified. Use only the section relevant to the goal.

- [00 Inspect](00-inspect.md) — read-only state, identity and SSH.
- [01 Provision](01-provision.md) — fresh stations only, one guest at a time.
- [02 GPU operation](02-gpu-operation.md) — attended PCI/cooling lifecycle and reboot recovery.
- [03 Smoke](03-smoke.md) — short guest-only CUDA check after GPU admission.
- [Guest smoke payload](cuda-smoke.py) — exact extracted C8 workload body; not a host launch script.

Existing lab users should not recreate disks, redefine domains or install drivers just to start an experiment.
