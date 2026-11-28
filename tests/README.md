# Offline regression

From the repository root run `bash tests/offline.sh`. Use Bash, GNU coreutils,
Python 3.11+, GnuPG with `gpg-agent` and `gpgconf` (loopback pinentry),
QEMU image utilities, OpenSSH client, xorriso and cloud-init with its schema CLI.
The suite uses disposable keys and sparse images under a new temporary directory.
It needs neither network access nor libvirt, root, KVM or a GPU.
The fixture uses a certification-only RSA primary key and a separate signing
subkey in a temporary GnuPG home. Cleanup stops that home's agent.

Expect `OFFLINE_REGRESSION=PASS`. Signature and digest rejection, unrelated
signer, missing filename and a signed overlay exercise different verifier
failure paths. The suite also checks two independent backing chains, ISO
contents and cloud-init schema, refusal to reuse a seed path, and preservation
of the SSH pin fingerprint. It also exercises the documented copy and name
guards using a mock domain list. These fixtures do not boot guests.
