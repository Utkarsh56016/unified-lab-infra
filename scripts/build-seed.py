"""Build a NoCloud ISO in a new private directory."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import uuid


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="new directory, existing parent")
    parser.add_argument("hostname")
    parser.add_argument("ed25519_public_key", type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z](?:[a-z0-9-]{0,61}[a-z0-9])?", args.hostname):
        parser.error("Use a lowercase DNS label starting with a letter")
    try:
        lines = args.ed25519_public_key.read_text(encoding="utf-8").splitlines()
        fields = lines[0].split() if len(lines) == 1 else []
        if len(fields) < 2 or fields[0] != "ssh-ed25519":
            raise ValueError("Expected one OpenSSH Ed25519 public key")
        subprocess.run(["ssh-keygen", "-lf", str(args.ed25519_public_key.absolute())],
                       check=True, stdout=subprocess.DEVNULL)
        key = " ".join(fields[:2])
        os.umask(0o077)
        directory = args.directory.absolute()
        directory.mkdir(mode=0o700)
        user_data = {
            "hostname": args.hostname,
            "manage_etc_hosts": True,
            "ssh_pwauth": False,
            "disable_root": True,
            "ssh_deletekeys": True,
            "ssh_genkeytypes": ["ed25519"],
            "users": [{"name": "labuser", "groups": ["sudo"], "shell": "/bin/bash",
                       "lock_passwd": True, "sudo": "ALL=(ALL) NOPASSWD:ALL",
                       "ssh_authorized_keys": [key]}],
            # Display only the public host key for out-of-band enrollment.
            "ssh": {"emit_keys_to_console": False},
            "runcmd": [
                ["/bin/sh", "-c",
                 "{ printf '\\nUNIFIED_LAB_HOST_KEY\\n'; "
                 "cat /etc/ssh/ssh_host_ed25519_key.pub; } > /dev/console"],
            ],
        }
        (directory / "user-data").write_text(
            "#cloud-config\n" + json.dumps(user_data, indent=2) + "\n", encoding="utf-8",
        )
        (directory / "meta-data").write_text(
            f"instance-id: iid-{uuid.uuid4()}\nlocal-hostname: {args.hostname}\n",
            encoding="utf-8",
        )
        subprocess.run(
            ["xorriso", "-as", "mkisofs", "-V", "CIDATA", "-J", "-r",
             "-o", "seed.iso", "user-data", "meta-data"],
            cwd=directory, check=True,
        )
    except (OSError, subprocess.CalledProcessError, ValueError) as error:
        parser.exit(1, f"Seed build failed: {error}\n")
    print(directory / "seed.iso")


if __name__ == "__main__":
    main()
