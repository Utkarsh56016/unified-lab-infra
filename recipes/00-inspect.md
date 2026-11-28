# Read-only inspection

## CPU-only inventory

### Gate 00A — host and available tools

Run these read-only queries individually as the intended operator. Keep raw
output local. Missing commands or files mean missing prerequisites or unknown
state. Record the failure and continue only with independent checks.

```bash
uname -srm
if [ -r /etc/os-release ]; then cat /etc/os-release; fi
for tool in lscpu virsh virt-host-validate virt-install qemu-system-x86_64 qemu-img python3 gpg curl xorriso ssh ssh-keygen free df findmnt ip; do
  command -v "$tool" || printf 'MISSING %s\n' "$tool"
done
if command -v lscpu >/dev/null; then lscpu; fi
if [ -r /proc/cpuinfo ]; then grep -m1 -E '^flags[[:space:]]*:.*[[:space:]](vmx|svm)([[:space:]]|$)' /proc/cpuinfo; fi
if [ -c /dev/kvm ]; then
  ls -l /dev/kvm
  if [ -r /dev/kvm ] && [ -w /dev/kvm ]; then
    printf 'KVM node permits read and write for this operator\n'
  else
    printf 'KVM node access missing for this operator\n'
  fi
else
  printf 'KVM character device unavailable\n'
fi
if command -v free >/dev/null; then free -m; fi
if [ -r /proc/swaps ]; then cat /proc/swaps; fi
if [ -r /proc/pressure/memory ]; then cat /proc/pressure/memory; fi
if command -v df >/dev/null; then df -hT; fi
if command -v ip >/dev/null; then
  ip -br address
  ip -4 rule show
  ip -4 route show table all
  ip -6 route show table all
fi
```

Use the filesystem containing the proposed storage path or its existing parent.
CPU flags and file permissions alone cannot establish successful KVM execution.
The demonstrated path uses Linux x86-64, system QEMU/KVM and x86-64 UEFI
guests. Nested hosts require explicitly exposed KVM. Other architectures,
non-Linux hosts, restricted containers and other firmware or virtualization
stacks require separate adaptation and evidence. The Ubuntu package example
does not establish package compatibility across distributions.

### Gate 00B — libvirt and existing resources

Only if the client exists, check read-only access to the system URI. If the
connection fails, record the error. Keep service, permission and installation
changes for a separate approval. If it succeeds, use:

```bash
virsh --readonly -c qemu:///system list --all
virsh --readonly -c qemu:///system net-list --all
virsh --readonly -c qemu:///system pool-list --all
virsh --readonly -c qemu:///system domcapabilities --virttype kvm --arch x86_64 --machine q35
```

Check EFI loader/firmware support in domain capabilities. For the selected
network reported by inventory, inspect `net-info`, `net-dumpxml` and, when
active and offering DHCP, `net-dhcp-leases` with the same read-only connection.
Compare the actual subnet with host and VPN routes. An absent or inactive
`default` network is a finding. Select or approve a network separately.

For each existing guest inspect its state, inactive XML, disk sources and
dependencies. Use `qemu-img info --backing-chain --output=json OVERLAY` only
while the guest is off and the image has no writer. Verify owned paths, base
digest/permissions, overlay/seed/NVRAM independence and autostart. Record
unknowns where metadata is unavailable. Route a new lab to the separately
approved prerequisites in [recipe 01](01-provision.md) after recording discovery.

## Optional GPU inventory

Only when the chosen scope includes GPU discovery, inspect PCI and IOMMU groups read-only. Missing groups or inaccessible sysfs leave feasibility unknown. Use pciutils for `lspci -Dnnk`, psmisc for `fuser`, and the vendor driver tools for an admitted GPU. `sensors` from lm-sensors is optional where supported. On the Victus reference station only, inspect `nvidia-smi`, `nbfc status --json`, service properties and pending jobs. Resolve GPU/HDA driver symlinks and iommu_group/devices from actual PCI BDF; derive DRM and HDA nodes from sysfs. Root fuser -v on each exact character device (rc1 empty output means no reported holders, ambiguous output means stop); nvidia-smi process list alone is insufficient. Inspect service PID maps/fds for NVML and EC. No host nvidia-smi while GPU is detached.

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
