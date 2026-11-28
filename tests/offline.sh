#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
for tool in python3 gpg gpgconf gpg-agent qemu-img ssh-keygen xorriso cloud-init; do
  command -v "$tool" >/dev/null || { printf 'Missing test dependency: %s\n' "$tool" >&2; exit 1; }
done
export LC_ALL=C
umask 077
tmp=$(mktemp -d)
export GNUPGHOME=$tmp/gpg
mkdir -m 700 "$GNUPGHOME"
cleanup() {
  local rc=$?
  gpgconf --homedir "$GNUPGHOME" --kill gpg-agent || rc=1
  chmod -R u+w -- "$tmp" || rc=1
  rm -rf -- "$tmp" || rc=1
  exit "$rc"
}
trap cleanup EXIT
gpg_fixture=(gpg --no-options --batch --pinentry-mode loopback --passphrase '')
"${gpg_fixture[@]}" --quick-generate-key \
  'Disposable Fixture <fixture@example.invalid>' rsa2048 cert 1d
fingerprint=$(gpg --batch --with-colons --list-keys |
  awk -F: '$1=="fpr" && !seen++ {print $10}')
[[ "$fingerprint" =~ ^[0-9A-F]{40}$ ]]
"${gpg_fixture[@]}" --quick-add-key "$fingerprint" rsa2048 sign 1d
signing_fingerprint=$(gpg --batch --with-colons --list-keys "$fingerprint" |
  awk -F: '$1=="sub" {subkey=1; next} subkey && $1=="fpr" {print $10; subkey=0}')
[[ "$signing_fingerprint" =~ ^[0-9A-F]{40}$ ]]
[[ "$signing_fingerprint" != "$fingerprint" ]]
gpg --no-options --batch --export "$fingerprint" > "$tmp/key.gpg"
test -s "$tmp/key.gpg"
qemu-img create -q -f qcow2 "$tmp/base.img" 1G
qemu-img create -q -f qcow2 -F qcow2 -b "$tmp/base.img" "$tmp/a.qcow2" 2G
qemu-img create -q -f qcow2 -F qcow2 -b "$tmp/base.img" "$tmp/b.qcow2" 3G
cd "$tmp"
sha256sum base.img a.qcow2 > sums
"${gpg_fixture[@]}" --local-user "$signing_fingerprint!" --output sums.gpg --detach-sign sums
validate() { python3 "$root/scripts/verify-image.py" "$1" sums sums.gpg key.gpg "$2"; }
reject() {
  local expected=$1
  shift
  if "$@" >"$tmp/rejection.log" 2>&1; then
    echo "Unexpected success: $*" >&2
    exit 1
  fi
  grep -Fq -- "$expected" "$tmp/rejection.log" || { cat "$tmp/rejection.log" >&2; exit 1; }
}
validate base.img "$fingerprint" | tee image-result
grep -q '^VIRTUAL_SIZE_BYTES=1073741824$' image-result
reject "does not match the admitted primary signer" validate base.img 0123456789ABCDEF0123456789ABCDEF01234567
reject "Expected a self-contained qcow2 image" validate a.qcow2 "$fingerprint"
cp base.img copy.img
reject "exactly one entry" validate copy.img "$fingerprint"
printf 'x' >> base.img
reject 'Image checksum mismatch' validate base.img "$fingerprint"
truncate -s -1 base.img
printf '\n' >> sums
reject 'BAD signature' validate base.img "$fingerprint"
echo 'SIGNATURE_CHECKS=PASS signer/subkey, wrong signer, backing, absent manifest name, modified image/manifest'
qemu-img info --backing-chain --output=json a.qcow2 > a.json
qemu-img info --backing-chain --output=json b.qcow2 > b.json
python3 - <<'PY'
import json
from pathlib import Path
for name, gib in (("a", 2), ("b", 3)):
    layers = json.loads(Path(f"{name}.json").read_text())
    assert len(layers) == 2
    assert layers[0]["virtual-size"] == gib * (1 << 30)
    assert Path(layers[1]["filename"]).resolve() == Path("base.img").resolve()
PY
sha256sum -c <(head -n 1 sums)
echo 'BACKING_CHAINS=PASS two independent overlays'
ssh-keygen -q -t ed25519 -N '' -f client
python3 "$root/scripts/build-seed.py" seed-a fixture-a client.pub
python3 "$root/scripts/build-seed.py" seed-b fixture-b client.pub
for name in seed-a seed-b; do
  xorriso -osirrox on -indev "$name/seed.iso" -extract / "$name-extracted" >"$name.log" 2>&1
  grep -qi 'cidata' "$name.log"
  diff "$name/user-data" "$name-extracted/user-data"
  diff "$name/meta-data" "$name-extracted/meta-data"
  cloud-init schema --config-file "$name-extracted/user-data"
  test "$(find "$name-extracted" -type f | wc -l)" -eq 2
done
test "$(head -n 1 seed-a/meta-data)" != "$(head -n 1 seed-b/meta-data)"
sha256sum seed-a/seed.iso > seed.sha
reject "File exists" python3 "$root/scripts/build-seed.py" seed-a fixture-a client.pub
sha256sum -c seed.sha
reject "lowercase DNS label" python3 "$root/scripts/build-seed.py" bad-host 'bad/host' client.pub
reject "one OpenSSH Ed25519 public key" python3 "$root/scripts/build-seed.py" bad-key fixture client
test ! -e bad-host
test ! -e bad-key
echo 'SEED_CHECKS=PASS ISO extraction, schema, unique IDs, replay, invalid name/key'
# Extract the exact documented guards and enrollment block.
python3 - "$root/recipes/01-provision.md" <<'PYFIXTURE'
import re
import sys
from pathlib import Path
text = Path(sys.argv[1]).read_text()
guards = re.findall(r"^(?:verify_base_digest|require_unused_name)\(\) \{\n.*?^}", text, re.M | re.S)
assert len(guards) == 2
Path("guards").write_text("\n".join(guards) + "\n")
block = next(section for section in text.split("```bash\n") if section.startswith("KNOWN_HOSTS="))
Path("enroll").write_text(block.split("```", 1)[0])
PYFIXTURE

source ./guards
sudo() { "$@"; }
virsh() { test "${LIST_EXIT:-0}" -eq 0 && printf '%s\n' "${DOMAIN_NAMES:-}"; }
STAGE=$tmp
BASE=$tmp/base.img
NEW_VM=fixture-a
require_unused_name
reject 'already defined' env DOMAIN_NAMES=fixture-a bash -c '
  source ./guards
  virsh() { printf "%s\n" "$DOMAIN_NAMES"; }
  NEW_VM=fixture-a
  require_unused_name
'
if LIST_EXIT=1 require_unused_name; then exit 1; fi
digest=$(sha256sum "$BASE")
printf 'SHA256=%s\n' "${digest%% *}" > image.verified
verify_base_digest
printf 'x' >> "$BASE"
reject 'FAILED' verify_base_digest
truncate -s -1 "$BASE"
echo PROVISIONING_GUARDS=PASS

read -r alg key _ <client.pub
CONSOLE_HOST_KEY="$alg $key"
export STAGE NEW_VM CONSOLE_HOST_KEY
bash ./enroll
KNOWN_HOSTS=$STAGE/$NEW_VM-known_hosts
ssh-keygen -lf "$KNOWN_HOSTS" | awk '{print $2}' > trust-fingerprint
ssh-keygen -lf client.pub | awk '{print $2}' | diff trust-fingerprint -
digest=$(sha256sum "$KNOWN_HOSTS")
if bash ./enroll; then exit 1; fi
test "$(sha256sum "$KNOWN_HOSTS")" = "$digest"
if NEW_VM=bad CONSOLE_HOST_KEY="ssh-ed25519 corrupt" bash ./enroll; then exit 1; fi
test ! -e "$STAGE/bad-known_hosts"
echo 'SSH_TRUST_FORMAT=PASS exact enrollment, invalid key and replay'
echo OFFLINE_REGRESSION=PASS
