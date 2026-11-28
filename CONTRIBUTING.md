# Contributing

Use a private review branch until the owner opens the repository. Keep changes focused on standard libvirt tools, readable scripts and documented procedures. Include the exact host/guest versions, expected behavior and sanitized evidence for any new portability or hardware claim.

For provisioning or fixture changes, run [the offline regression](tests/README.md). For figures, follow the [regeneration commands](docs/VISUALS.md). For a patch, check Python and shell syntax, walk the affected path with disposable files, and confirm Markdown links and diagram rendering. Describe hardware steps you actually ran and list any skipped checks. Keep raw host logs, personal identifiers, keys, guest disks and seed media out of commits. Do not include historical host mutation launchers.

The project uses the [MIT License](LICENSE). Submit only material you have permission to contribute and retain any applicable third-party notices.
