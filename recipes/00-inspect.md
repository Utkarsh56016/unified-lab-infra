# Read-only inspection

## CPU-only inventory

Use system libvirt, QEMU image tools, Bash, GNU coreutils, procps and iproute2. Run commands individually on the intended host. These print local sensitive identifiers; do not commit raw output. Tool errors, unexpected state or missing data are STOP/UNKNOWN, not permission to fix automatically.

```bash
uname -r
cat /proc/sys/kernel/random/boot_id
virsh -c qemu:///system list --all
virsh -c qemu:///system net-info default
virsh -c qemu:///system net-dhcp-leases default
free -m
cat /proc/pressure/memory
df -hT
ip -4 rule show
ip -4 route show table all
```

For each exact domain, inspect `virsh -c qemu:///system dumpxml --inactive DOMAIN`, dominfo, and the specific overlay with `qemu-img info --backing-chain --output=json OVERLAY` **only while off and no writer exists**. Inspect base ownership, mode, controlled parents and SHA256; verify distinct overlay/seed/NVRAM files and exact backing chain. No repair, write or snapshot commands. Verify no VM autostart and actual default network.

## Optional GPU inventory

Use pciutils for `lspci -Dnnk`, psmisc for `fuser`, and the vendor driver tools for an admitted GPU. `sensors` from lm-sensors is optional where supported. On the Victus reference station only, inspect `nvidia-smi`, `nbfc status --json`, service properties and pending jobs. Resolve GPU/HDA driver symlinks and iommu_group/devices from actual PCI BDF; derive DRM and HDA nodes from sysfs. Root fuser -v on each exact character device (rc1 empty output means no reported holders, ambiguous output means stop); nvidia-smi process list alone is insufficient. Inspect service PID maps/fds for NVML and EC. No host nvidia-smi while GPU is detached.

## Strict SSH

Obtain current lease with `virsh -c qemu:///system domifaddr DOMAIN --source lease`, match observed domain MAC. For the existing guest verify the scoped known_hosts ED25519 key against previously independently enrolled fingerprint using `ssh-keygen -F LOOKUP -f KNOWN_HOSTS` and fingerprint the returned key with ssh-keygen -lf (SHA256). Reject marked/conflicting entries, missing pin or mismatch. Do not enroll from keyscan alone. On first provision compare guest console public host key fingerprint before trusting a network key.

With reviewed actual variables (no defaults), connect:
```bash
ssh -F /dev/null -i "$CLIENT_KEY" \
  -o IdentitiesOnly=yes -o BatchMode=yes -o StrictHostKeyChecking=yes \
  -o HostKeyAlgorithms=ssh-ed25519 -o GlobalKnownHostsFile=/dev/null \
  -o UserKnownHostsFile="$KNOWN_HOSTS" -o HostKeyAlias="$VERIFIED_LOOKUP" \
  "$GUEST_USER@$VERIFIED_LEASE_IP"
```

Confirm guest hostname, machine identity, kernel and expected workload mode. Historical lease or copied machine ID is not authorization.
