# Provision a CPU-only guest

Use a fresh Linux x86-64 KVM host or an authorized new lab namespace. For existing guests, use the [operator guide](../docs/HUMAN-GUIDE.md). Work through one guest first. Reserve RAM for the host and allow sparse overlays to grow up to their configured capacity.

## Host prerequisites

Complete [read-only discovery](00-inspect.md) first. Start with the [CPU-only profile](../profiles/cpu-only.example.yaml) and obtain separate approval for packages, services and network changes. The example XML assumes the network named `default`; verify it or review the exact XML preview command with the independently admitted network name before executing it.

Enable AMD-V or Intel VT-x in firmware. Install QEMU/KVM, system libvirt with its QEMU driver and NAT/DHCP support, OVMF, virt-install, Python 3.11+, GnuPG, curl, xorriso and OpenSSH client. For example, the Ubuntu host package set is:

```bash
sudo apt install qemu-system-x86 qemu-utils libvirt-daemon-system libvirt-clients \
  dnsmasq-base ovmf virtinst python3 gnupg curl ca-certificates xorriso \
  openssh-client iproute2 procps
```

Use the distro's libvirt service/socket setup and authorized operator account. System libvirt permissions provide substantial host access. Confirm `virt-host-validate qemu`, access to `/dev/kvm`, `virsh -c qemu:///system list --all`, UEFI capabilities, and `virsh -c qemu:///system net-info default`. IOMMU is needed for PCI passthrough. An IOMMU warning alone does not block a CPU-only VM. If the packaged default NAT is defined but inactive, inspect its subnet and routing first, then use `virsh -c qemu:///system net-start default` after approval. If undefined, follow your distro's libvirt network setup. Check host/VPN route overlap and read [the inventory procedure](00-inspect.md) before allocating storage.

Run each block in the same Bash session from the repository root. Continue only after that block exits successfully and you confirm its expected result. Use an authorized libvirt operator, sudo for the marked storage and preview operations, and GNU coreutils. Keep all generated artifacts in private staging and the lab's dedicated libvirt image directories.

## Session state and resume

Record the [private gate checkpoint](../docs/HUMAN-GUIDE.md#private-checkpoint-and-resume)
before leaving the Bash session. Values in the example blocks are proposals
until admitted. Run only one reviewed gate at a time, even where a recipe
section shows several actions. Preserve the original staging directory and
verification receipt through the lifecycle.

| Stage | Values and functions required |
|---|---|
| Download | Review `RELEASE_URL`, `SIGNING_KEY`, `FINGERPRINT` and `IMAGE`. Create `STAGE` only for a fresh attempt. |
| Base install | Existing `STAGE`, `IMAGE`, admitted `LAB_ROOT` and `BASE`, and the exact `verify_base_digest` function definition. |
| Guest files | Same base state plus `NEW_VM`, `RAM_MIB`, `VCPU`, `DISK_SIZE`, `CLIENT_KEY`, `GUEST_DIR`, `NEW_OVERLAY`, `NEW_SEED`, `NEW_XML`, and `require_unused_name`. |
| Preview, define and boot | Reuse the same reviewed names, paths and functions. Verify preview XML and current domain state before each separate operation. |
| SSH and shutdown | Console-derived `CONSOLE_HOST_KEY`, `KNOWN_HOSTS`, `CLIENT_KEY`, `VERIFIED_LEASE_IP`, `VERIFIED_LOOKUP`, `GUEST_USER` and verified `NEW_VM`. |

In a new Bash session manually re-enter the reviewed assignments and copy
just the required function definitions from the pinned recipe. Do not source
the profile or rerun whole blocks to recover variables. Treat local paths,
leases, identities, trust files and receipts as private. Before continuing,
recheck stage ownership/non-symlink paths, the image receipt and digest,
existing artifacts, exact inactive XML, domain state and backing dependencies
where safe. If a gate started or might have changed state, its approval is
consumed. Inspect residual state and review the smallest recovery action.
Create fresh staging only for a separately admitted fresh attempt.

## 1. Download and authenticate the base

Choose a dated [Canonical Noble release](https://cloud-images.ubuntu.com/releases/noble/) containing the amd64 image. Set `RELEASE_URL` to that exact HTTPS directory and `SIGNING_KEY` to an absolute path to the acquired Canonical public key. Verify the expected **full primary fingerprint** independently against Canonical's [verification guide](https://ubuntu.com/docs/public-images/public-images-how-to/verify-image-checksum/) and [key documentation](https://wiki.ubuntu.com/SecurityTeam/FAQ). The historical UEC fingerprint was `D2EB44626FDDC30B513D5BB71A5D6C4C7DB87C81`. Set `FINGERPRINT` to the value admitted for your chosen release. Obtain the corresponding public-key file using Canonical’s instructions and keep it separate from any private keyring.

```bash
STAGE=$(mktemp -d) || exit 1
IMAGE=ubuntu-24.04-server-cloudimg-amd64.img
(
  set -euo pipefail
  set -o noclobber
  test -d "${STAGE:?Create private staging first}"
  for name in "$IMAGE" SHA256SUMS SHA256SUMS.gpg; do
    test ! -e "$STAGE/$name" && test ! -L "$STAGE/$name" || exit 1
    curl --fail --silent --show-error --proto '=https' \
      --output "$STAGE/$name" "${RELEASE_URL%/}/$name"
  done
  receipt=$(python3 scripts/verify-image.py "$STAGE/$IMAGE" "$STAGE/SHA256SUMS" \
    "$STAGE/SHA256SUMS.gpg" "$SIGNING_KEY" "$FINGERPRINT")
  printf '%s\n' "$receipt" > "$STAGE/image.verified"
  printf '%s\n' "$receipt"
)
```

Expect SHA256 and virtual size. A signature, checksum or format failure blocks staging. Work in the private staging directory to keep files stable during verification. Record release, signer, digest and virtual size locally. The reference release and digest are in the [historical station profile](../profiles/station.example.yaml).

## 2. Prepare independent files

Use a dedicated libvirt-accessible local image location. The example uses a **new** root-owned directory under the system image path. Check the name is unused and the active libvirt storage/mandatory access-control policy permits these paths. On SELinux systems use the distro's libvirt labeling procedure. Avoid permissive global mode changes.

```bash
LAB_ROOT=/var/lib/libvirt/images/unified-lab-demo
BASE=$LAB_ROOT/noble-amd64.qcow2
verify_base_digest() {
  local digest
  digest=$(sed -n 's/^SHA256=//p' "${STAGE:?}/image.verified") || return 1
  [[ $digest =~ ^[0-9a-f]{64}$ && $BASE == /* ]] || return 1
  printf '%s  %s\n' "$digest" "$BASE" | sudo sha256sum --check --strict
}

(
  set -euo pipefail
  test -s "${STAGE:?}/image.verified"
  sudo mkdir -m 0755 -- "$LAB_ROOT"
  sudo install -o root -g root -m 0444 -- "$STAGE/$IMAGE" "$BASE"
  verify_base_digest
)
```

Expect the copied base to report `OK`. A missing receipt, failed copy or mismatched digest blocks all later stages. Keep any partial directory for inspection. Do not rerun installation into it. Verify QEMU has read access but cannot change the base. The base is never a VM's writable disk. For later guests reuse the admitted base and its private verification receipt. Set the same absolute `BASE` and keep `verify_base_digest` available. Keep it at the same absolute path while any overlay depends on it.

In P3, the base transitioned from root ownership to the verified QEMU service account, consistent with libvirt DAC management. Check the observed owner against the actual service identity, and verify the regular single-link file, controlled parent directories, mode 0444, current digest and QEMU read/no-write access. Treat unexpected ownership or other drift as a stop. Mode 0444 does not confer immutability.

Choose an unused domain name and **new** guest directory. Use a dedicated Ed25519 client key per guest. Keep the private key in private local storage with a backup plan. The seed embeds only the public key and configures a locked-password `labuser` with sudo for an isolated, trusted lab.

```bash
NEW_VM=lab-cpu
RAM_MIB=2048
VCPU=2
DISK_SIZE=30G
CLIENT_KEY=$STAGE/$NEW_VM-client
GUEST_DIR=$LAB_ROOT/$NEW_VM
NEW_OVERLAY=$GUEST_DIR/root.qcow2
NEW_SEED=$GUEST_DIR/seed.iso
NEW_XML=$STAGE/$NEW_VM.xml

require_unused_name() {
  local names
  names=$(virsh -c qemu:///system list --all --name) || return 1
  if [[ -z $NEW_VM || $'\n'$names$'\n' == *$'\n'"$NEW_VM"$'\n'* ]]; then
    printf 'Domain name is empty or already defined: %s\n' "$NEW_VM" >&2
    return 1
  fi
}

(
  set -euo pipefail
  require_unused_name
  verify_base_digest
  test ! -e "$CLIENT_KEY"
  test ! -L "$CLIENT_KEY"
  test ! -e "$CLIENT_KEY.pub"
  test ! -L "$CLIENT_KEY.pub"
  sudo mkdir -m 0755 -- "$GUEST_DIR"
  ssh-keygen -t ed25519 -f "$CLIENT_KEY" -C "$NEW_VM"
  python3 scripts/build-seed.py "$STAGE/$NEW_VM-seed" "$NEW_VM" "$CLIENT_KEY.pub"
  sudo qemu-img create -f qcow2 -F qcow2 -b "$BASE" "$NEW_OVERLAY" "$DISK_SIZE"
  sudo install -o root -g root -m 0444 -- "$STAGE/$NEW_VM-seed/seed.iso" "$NEW_SEED"
  sudo qemu-img info --backing-chain --output=json "$NEW_OVERLAY"
)
```

Expect exactly two qcow2 layers with the admitted base at the bottom. The requested capacity must be at least the base virtual size. A partial failure leaves a directory for inspection. Preserve any existing disk or identity and choose fresh paths for a new attempt. Ensure the libvirt QEMU process can write the overlay and read the seed using normal libvirt ownership/label management. Never set a shared writable mode.

## 3. Review XML and boot

Check `virsh -c qemu:///system list --all --name` for an exact name collision. Serialize guest creation to avoid races with another operator. Generate XML once into a fresh file. Virt-install needs metadata access to the staged disks and libvirt connection.

```bash
(
  set -euo pipefail
  set -o noclobber
  require_unused_name
  test ! -e "$NEW_XML"
  test ! -L "$NEW_XML"
  sudo virt-install --connect qemu:///system \
    --name "$NEW_VM" --memory "$RAM_MIB" --vcpus "$VCPU" \
    --machine q35 --boot uefi --osinfo generic \
    --import --disk "path=$NEW_OVERLAY,format=qcow2,bus=virtio" \
    --disk "path=$NEW_SEED,device=cdrom,readonly=on" \
    --network network=default,model=virtio \
    --graphics none --console pty,target_type=serial \
    --noautoconsole --print-xml --dry-run > "$NEW_XML"
)
```

Review memory/vCPUs, exact disk and seed, CPU-only XML, KVM guest type, serial console and NAT NIC. Libvirt may select the UEFI loader and allocate per-domain NVRAM when it defines or starts the guest. A shared writable NVRAM path blocks boot. Verify type, paths and independence with `dumpxml --inactive` after definition and first boot. With approval, recheck the base and name immediately before definition. Keep other libvirt writers out of this operation. The name check and define are separate calls.

```bash
(
  set -euo pipefail
  test -f "$NEW_XML"
  test ! -L "$NEW_XML"
  test -s "$NEW_XML"
  verify_base_digest
  require_unused_name
  virsh -c qemu:///system define --validate "$NEW_XML"
)
```

Verify the new definition and disabled autostart. If preview, definition or start fails, inspect the domain list, inactive XML and owned files before attempting recovery. A failed preview may leave an empty XML file. A failed start may have allocated NVRAM or started a domain. Preserve uncertain state and follow the [operator guide](../docs/HUMAN-GUIDE.md).

After resource and path checks, use `virsh -c qemu:///system start "$NEW_VM" --console` to attach to the first boot serial console. The seed emits `UNIFIED_LAB_HOST_KEY` followed by the public Ed25519 host key. Copy only the `ssh-ed25519 BASE64` fields, separated by one space, from that guest's console. If the marker is missed, inspect cloud-init output through a trusted guest console or use a fresh seed and guest under new-only paths. Do not disable host-key checks. Detach with Ctrl+].

## 4. Enroll SSH and verify the guest

Set `CONSOLE_HOST_KEY` to the two copied fields and `VERIFIED_LEASE_IP` to the current IPv4 lease for the exact MAC in the new domain XML. Use `virsh domifaddr "$NEW_VM" --source lease` with the system URI. Enroll the console key directly under the libvirt name in a new scoped trust file. Confirm that a pasted line begins with `ssh-ed25519` and contains just one key.

```bash
KNOWN_HOSTS=$STAGE/$NEW_VM-known_hosts
(
  set -euo pipefail
  umask 077
  set -o noclobber
  [[ $CONSOLE_HOST_KEY =~ ^ssh-ed25519[[:blank:]][A-Za-z0-9+/]+={0,2}$ ]]
  test ! -e "$KNOWN_HOSTS"
  test ! -L "$KNOWN_HOSTS"
  ssh-keygen -lf <(printf '%s %s\n' "$NEW_VM" "$CONSOLE_HOST_KEY")
  printf '%s %s\n' "$NEW_VM" "$CONSOLE_HOST_KEY" > "$KNOWN_HOSTS"
)
```

Use the [strict SSH command](00-inspect.md#strict-ssh) with `GUEST_USER=labuser` and `VERIFIED_LOOKUP=$NEW_VM`. If using a passphrase-protected client key, add that key to your SSH agent before using BatchMode. In the verified guest, check `cloud-init status --wait`, `hostnamectl --static`, `uname -r`, `lsblk` and `df -h /`. Confirm the expected guest hostname, initialized root disk and supported Ubuntu release. Compare machine IDs, cloud-init instance IDs, SSH fingerprints, XML UUIDs/MACs and NVRAM paths when adding another guest. Keep actual identifiers and files private. Store the key and scoped trust file durably before removing staging.

Shut down with `virsh -c qemu:///system shutdown "$NEW_VM"` and poll `domstate` to confirmed shut off. On ambiguous failure follow the [operator guide](../docs/HUMAN-GUIDE.md). Add GPU passthrough only after CPU validation and [separate hardware admission](02-gpu-operation.md).
