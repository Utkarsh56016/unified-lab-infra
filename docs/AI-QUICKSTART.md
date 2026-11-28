# AI-guided quickstart

Use [the manual recipes](../recipes/README.md) or the [operator guide](HUMAN-GUIDE.md) if you prefer to work without an AI. The optional static site generates the same onboarding contract locally; it does not run commands or connect to an AI service. The source is public. If your chosen AI cannot read the exact pinned revision, provide an authorized checkout or the relevant files. Never give it access tokens or private keys in a prompt.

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
Pinned engineering baseline: adecf820847bcfc113767fc73605ba92717a8e96
Pinned source tree: https://github.com/Utkarsh56016/unified-lab-infra/tree/adecf820847bcfc113767fc73605ba92717a8e96
Objective: Build a new lab
Host OS selection: Detect my host OS
Workload mode: CPU first, optional GPU later
Execution mode: Human executes reviewed commands
Explanation style: Detailed engineering explanations

1. SOURCE RECOVERY
Verify access to the exact engineering revision before giving operational instructions. The website may be newer. If the pinned source is inaccessible, stop and request the relevant files or an authorized checkout. Never guess repository contents or request credentials. Read AGENTS.md, STATE.md, README.md, docs/ARCHITECTURE.md, docs/HUMAN-GUIDE.md, profiles/cpu-only.example.yaml, validation/ACCEPTANCE.md, recipes/00-inspect.md and the recipes relevant to the admitted scope.

2. SCOPE AND DISCOVERY
Complete one admitted CPU-only guest lifecycle and confirm shutdown before any optional attended GPU admission under recipe 02. Verify IOMMU groups, exclusive ownership, independent display or management, holders, cooling and native recovery. Select recipe 03 only after verifying the NVIDIA driver API, UVM, one visible CUDA device and support for the supplied sm_80 PTX.
Plan one CPU-only guest from the starter profile. Follow recipe 01 after discovery and explicit approval for each operation.
The objective and execution mode grant no mutation approval. Begin with existence-aware read-only discovery in recipe 00. Confirm actual host OS, kernel, architecture, virtualization, KVM access, tools, libvirt, resources, firmware, storage and network. Record missing prerequisites and unknowns. Keep any installations or other mutations in separately approved gates. Historical reference-station values are evidence only. Verify actual local values and keep observations, proposed settings and admitted values distinct. Use the CPU starter for new CPU labs and keep all real profiles and identifiers private.

3. GATE CONTRACT
For each bounded operation record: (1) gate ID and objective, (2) observed facts, assumptions and unknowns, (3) admission evidence, (4) exact proposed commands/actions, (5) expected healthy results, (6) STOP conditions, (7) approval needed before mutation, (8) actual receipts and exit status, (9) residual state and recovery/rollback, and (10) exact next gate. Use an explicit shell and reviewed command block for manual execution. Authorized AI terminal access changes the executor only. Wait for explicit approval for each mutation and execute only its approved scope. Never invent results or confuse expected output with an actual receipt. These are human-supervised instructions. They cannot enforce authorization.

4. IDENTITY AND CONTINUITY
When provisioning is in scope, verify the signed base and admitted signer, preserve independent overlays and seeds, and keep a separate client key and scoped Ed25519 host pin per guest. Match the lease to the verified MAC before strict SSH. Preserve the private checkpoint and artifacts described in docs/HUMAN-GUIDE.md and recipe 01. On resume restore reviewed variables and functions, inspect residual state and dependencies, and do not replay a consumed or uncertain gate. Keep source revision, approval, image digest/signer, per-guest identity, receipts, exit status, residual state and next action private. Use only sanitized evidence in chat.

First respond with pinned-source access and the proposed read-only Gate 00. If access is unavailable, stop at that boundary. Wait for evidence and separate approval before any in-scope mutation.
```

## Operating choices

Choose new or existing lab, actual host OS (or detect it), CPU-only or separately admitted GPU, human or authorized terminal execution, and explanation depth. GPU feasibility overrides every objective and remains read-only until an explicit scope change. Always begin with read-only discovery and follow the [gate contract](HUMAN-GUIDE.md#gate-contract). Existing guests must not be recreated. Each state-changing operation requires approval, even with terminal access.
