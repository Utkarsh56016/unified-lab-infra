"""Verify one Canonical cloud image against a pinned OpenPGP primary signer."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile


def verify(image, manifest, signature, public_key, fingerprint):
    with tempfile.TemporaryDirectory(prefix="unified-gnupg-") as home:
        gpg = ["gpg", "--no-options", "--homedir", home, "--batch",
               "--no-autostart", "--no-auto-key-retrieve"]
        subprocess.run([*gpg, "--import", str(public_key)], check=True)
        result = subprocess.run(
            [*gpg, "--status-fd", "1", "--verify", str(signature), str(manifest)],
            check=True, stdout=subprocess.PIPE,
        )
        statuses = [line.split()[1:] for line in result.stdout.decode("ascii", errors="replace").splitlines()
                    if line.startswith("[GNUPG:] ")]
        signers = [fields for fields in statuses if fields[0] == "VALIDSIG"]
        invalid = {"EXPSIG", "EXPKEYSIG", "REVKEYSIG", "BADSIG", "ERRSIG", "KEYREVOKED"}
        if (len(signers) != 1 or len(signers[0]) != 11
                or signers[0][-1] != fingerprint
                or any(fields[0] in invalid for fields in statuses)):
            raise ValueError("Manifest signature does not match the admitted primary signer")

    entries = re.findall(r"^([0-9a-fA-F]{64}) [ *]"
                         + re.escape(image.name) + r"$",
                         manifest.read_text(encoding="utf-8"), flags=re.MULTILINE)
    if len(entries) != 1:
        raise ValueError("Image must have exactly one entry in signed SHA256SUMS")
    with image.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if digest != entries[0].lower():
        raise ValueError("Image checksum mismatch")

    info = json.loads(subprocess.check_output(
        ["qemu-img", "info", "--output=json", str(image)], text=True,
    ))
    if (info.get("format") != "qcow2" or info.get("backing-filename")
            or info.get("format-specific", {}).get("data", {}).get("data-file")):
        raise ValueError("Expected a self-contained qcow2 image")
    return digest, info["virtual-size"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("signature", type=Path)
    parser.add_argument("public_key", type=Path)
    parser.add_argument("primary_fingerprint")
    args = parser.parse_args()
    fingerprint = args.primary_fingerprint.upper()
    if not re.fullmatch(r"[0-9A-F]{40}", fingerprint):
        parser.error("Supply the full independently verified primary fingerprint")
    try:
        digest, size = verify(args.image.absolute(), args.manifest.absolute(),
                              args.signature.absolute(), args.public_key.absolute(),
                              fingerprint)
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError) as error:
        parser.exit(1, f"Image verification failed: {error}\n")
    print(f"SHA256={digest}\nVIRTUAL_SIZE_BYTES={size}")


if __name__ == "__main__":
    main()
