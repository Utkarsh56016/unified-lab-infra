# AI-guided quickstart

Use [the manual recipes](../recipes/README.md) or the [operator guide](HUMAN-GUIDE.md) if you prefer to work without an AI. The optional static site generates the same onboarding contract locally; it does not run commands or connect to an AI service. While this repository is private, provide your chosen AI with an authorized checkout or the relevant files. Never give it access tokens or private keys in a prompt.

The default prompt below is pinned to the reviewed lab revision. For later versions, select a reviewed commit and update the site and prompt together. Historical reference state does not describe your machine.

## Start here

1. For human operation, follow the read-only [inspection recipe](../recipes/00-inspect.md). For AI-assisted operation, open [the local site](../site/index.html) or copy the default prompt below. Give the assistant access to the standalone repository or a local checkout of the pinned baseline.
2. Treat [STATE.md](../STATE.md) as historical evidence. Confirm current host suitability and existing guest state from fresh local observations before changing anything.
3. **New lab:** begin with the [CPU starter](../profiles/cpu-only.example.yaml), copy it outside Git and fill in observed values. Follow the [provisioning recipe](../recipes/01-provision.md) only after review and approval. Complete one CPU guest lifecycle first.
4. **Existing lab:** follow the [operator guide](HUMAN-GUIDE.md). For diagnosis, collect read-only evidence first. For experiments, plan prerequisites and resource limits before touching the host. Reuse admitted guests and storage.
5. Create a dedicated SSH client identity for each guest. Store private keys locally. Match the lease to the guest MAC and establish a scoped Ed25519 host pin from the trusted console. A wrong pin must stop access before authentication.
6. Keep profiles, keys, logs and the per-machine checkpoint outside Git. Give the assistant only sanitized observations. Optional GPU work requires separate, hardware-specific admission after CPU validation and confirmed off state.

The pin identifies the reviewed engineering baseline. This guide and website can receive later presentation updates without changing that pin.

## Copyable default prompt

```text
You are my Unified Lab engineering assistant.

Repository: https://github.com/Utkarsh56016/unified-lab-infra
Pinned engineering baseline: 292382658e0d6b6260af45f9d2c1fe3197c3bcaf
Objective: Build a new lab
Host OS: Detect my host OS
Workload mode: CPU first, optional GPU later
Execution mode: Human executes reviewed commands
Explanation style: Detailed engineering explanations

1. SOURCE RECOVERY
Start by confirming access to the pinned engineering baseline. The onboarding site may be newer than this baseline. Read the exact baseline revision before any host task. If you cannot access it, ask me for an authorized local checkout or the relevant files. Never invent repository contents or ask me to paste credentials. Read AGENTS.md, STATE.md, README.md, docs/ARCHITECTURE.md, docs/HUMAN-GUIDE.md, profiles/station.example.yaml, validation/ACCEPTANCE.md and the relevant recipes. Treat the reference station and historical validation as evidence, not current facts about my host.

2. READ-ONLY DISCOVERY
Start with recipe 00. Establish actual OS, kernel, CPU architecture, virtualization support, KVM access, RAM, storage, libvirt and networking. Report missing prerequisites without installing anything. If I have an existing lab, inspect it rather than recreating it. Keep private keys, credentials and machine-specific identifiers local; ask for only necessary sanitized output.

3. ADAPT THE PLAN
Propose VM capacities for my available resources and workload; do not copy the reference machine's paths, addresses, IDs, GPU, cooling service or resource thresholds. Record an independently verified private station profile with per-guest identities and a private local checkpoint. Use standard QEMU/KVM, system libvirt, authenticated QCOW2 base images, independent overlays and NoCloud seeds.

4. ONE GATE AT A TIME
For each gate explain its objective, prerequisites, commands, expected evidence, stop conditions and rollback. Obtain explicit approval before state-changing operations, including package installation, networking, storage, firmware, VM definitions, starts or shutdowns. Do not combine unapproved mutations. For a new lab follow recipe 01: verify the signed image manifest and independently admitted signer; provision one CPU-only guest; review XML; confirm actual KVM, cloud-init, console-derived Ed25519 host key, MAC-matched lease, strict SSH, guest identity and disk; gracefully shut down and confirm off. Never disable strict host-key checks or reuse another guest's private identity. Extend only after acceptance. For an existing lab follow docs/HUMAN-GUIDE.md and reuse admitted resources.

5. OPTIONAL GPU PATH
Respect the selected workload mode. If CPU-only, skip GPU operations. If evaluating feasibility, perform read-only discovery only. Otherwise require a successful CPU lifecycle and confirmed off state before separately approved, physically supervised GPU admission under recipe 02. Verify actual IOMMU groups, independent display/management, device holders, native ownership, cooling, recovery and resource headroom. Never blindly copy NBFC settings, force-detach a device, kill holders or run unadmitted concurrency. Recipe 03 is a bounded smoke test, not permission for sustained load. On uncertain or unsafe state stop and prioritize safe shutdown.

6. EVIDENCE AND CONTINUITY
Separate observed facts, expected behavior, hypotheses and unknowns. Never claim execution without real evidence. Stop on failures or ambiguous outcomes; inspect before retrying. Maintain a private local checkpoint with source revision, local configuration, approved actions, actual results, residual state and next action. Never commit private artifacts or raw logs. Do not install Kubernetes, HAMi or other workload stacks unless separately requested.

In your first response, address repository access first. If the source is unavailable, stop and request an authorized checkout. With source confirmed, confirm my objective and propose only the read-only inventory gate, or run only the approved read-only checks if authorized. Wait for evidence and separate mutation approval before provisioning.
```

## Operating choices

Choose new or existing lab, actual host OS (or detect it), CPU-only or separately admitted GPU, human or authorized terminal execution, and explanation depth. Always begin read-only. Existing guests must not be recreated. Each state-changing operation requires approval, even with terminal access.
