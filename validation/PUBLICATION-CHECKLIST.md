# Publication privacy checklist

Run this review again against the exact proposed public head after the
owner approves publication. Keep raw findings private.

- [ ] Inventory remote branches and tags and reconcile them with a fresh mirror.
  Inspect every reachable object and path, annotated tag messages and tagger
  identities. Review release attachments, Actions artifacts and other uploaded
  assets separately from Git history.
- [ ] Inspect author and committer names and addresses on every reachable
  commit, plus commit messages, signature identities and tag metadata. The
  clean destination started from a sanitized root. Recheck the final history
  against the approved GitHub noreply identity. Keep historical history private.
- [ ] Inspect open and closed PRs, issue discussions, reviews, inline comments,
  attachments and bot output. Inspect wiki and release text if enabled. A
  Git tree scan cannot establish what those surfaces reveal.
- [ ] Review actual blob contents, including SVG text and metadata, chart
  source CSV, generated assets, examples, screenshots and file archives.
  Check for private paths, repo or service references, internal hostnames,
  route and addressing details, fingerprints, identifiers, secrets and raw
  logs. Remove sensitive material only through the approved remediation path.
- [ ] Confirm [MIT](../LICENSE) and applicable third-party notices in the final tree. Activate and verify [GitHub private vulnerability reporting](../SECURITY.md) at launch.
- [ ] Record the exact commit and reviewed refs, scanned surfaces, exceptions
  and owner decisions. Recheck after the final change and obtain explicit
  approval before changing visibility or merging the PR.
