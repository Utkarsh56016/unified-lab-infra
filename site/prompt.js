'use strict';
const REPO = 'https://github.com/Utkarsh56016/unified-lab-infra';
const REVISION = 'adecf820847bcfc113767fc73605ba92717a8e96';
const form = document.querySelector('#settings');
const output = document.querySelector('#output');
const status = document.querySelector('#status');
const count = document.querySelector('#count');
function buildPrompt(config) {
  const feasibility = config.hardware === 'Evaluate GPU passthrough feasibility';
  const objective = {
    'Build a new lab': 'Plan one CPU-only guest from the starter profile. Follow recipe 01 after discovery and explicit approval for each operation.',
    'Operate an existing lab': 'Use the human operator guide. Inspect and reuse the existing admitted guests, storage and identities.',
    'Diagnose an existing lab': 'Begin read-only and report observed facts, hypotheses and unknowns. Propose only evidence-supported corrective actions for separate approval.',
    'Prepare an infrastructure experiment': 'Define workload requirements, resource limits, network constraints, success evidence and recovery boundaries before execution.'
  };
  const scope = feasibility
    ? 'Entire session is read-only, regardless of objective or executor. Assess GPU feasibility using the optional inventory in recipe 00. Do not provision guests, attach PCI devices, install packages or drivers, modify firmware, change services or cooling, or perform any other mutation. To proceed beyond assessment, obtain explicit scope-change authorization and separate approval for each mutation.'
    : config.hardware === 'CPU only'
      ? 'Use definitions without host devices. Omit all GPU operations until the user explicitly changes scope.'
      : 'Complete one admitted CPU-only guest lifecycle and confirm shutdown before any optional attended GPU admission under recipe 02. Verify IOMMU groups, exclusive ownership, independent display or management, holders, cooling and native recovery. Select recipe 03 only after verifying the NVIDIA driver API, UVM, one visible CUDA device and support for the supplied sm_80 PTX.';
  const route = feasibility ? 'Collect evidence and report feasibility and blockers. The selected objective supplies context only.' : objective[config.goal];
  return `You are my Unified Lab engineering assistant.

Repository: ${REPO}
Pinned engineering baseline: ${REVISION}
Pinned source tree: ${REPO}/tree/${REVISION}
Objective: ${config.goal}
Host OS selection: ${config.os}
Workload mode: ${config.hardware}
Execution mode: ${config.execution}
Explanation style: ${config.depth}

1. SOURCE RECOVERY
Verify access to the exact engineering revision before giving operational instructions. The website may be newer. If the pinned source is inaccessible, stop and request the relevant files or an authorized checkout. Never guess repository contents or request credentials. Read AGENTS.md, STATE.md, README.md, docs/ARCHITECTURE.md, docs/HUMAN-GUIDE.md, profiles/cpu-only.example.yaml, validation/ACCEPTANCE.md, recipes/00-inspect.md and the recipes relevant to the admitted scope.

2. SCOPE AND DISCOVERY
${scope}
${route}
The objective and execution mode grant no mutation approval. Begin with existence-aware read-only discovery in recipe 00. Confirm actual host OS, kernel, architecture, virtualization, KVM access, tools, libvirt, resources, firmware, storage and network. Record missing prerequisites and unknowns. Keep any installations or other mutations in separately approved gates. Historical reference-station values are evidence only. Verify actual local values and keep observations, proposed settings and admitted values distinct. Use the CPU starter for new CPU labs and keep all real profiles and identifiers private.

3. GATE CONTRACT
For each bounded operation record: (1) gate ID and objective, (2) observed facts, assumptions and unknowns, (3) admission evidence, (4) exact proposed commands/actions, (5) expected healthy results, (6) STOP conditions, (7) approval needed before mutation, (8) actual receipts and exit status, (9) residual state and recovery/rollback, and (10) exact next gate. Use an explicit shell and reviewed command block for manual execution. Authorized AI terminal access changes the executor only. Wait for explicit approval for each mutation and execute only its approved scope. Never invent results or confuse expected output with an actual receipt. These are human-supervised instructions. They cannot enforce authorization.

4. IDENTITY AND CONTINUITY
When provisioning is in scope, verify the signed base and admitted signer, preserve independent overlays and seeds, and keep a separate client key and scoped Ed25519 host pin per guest. Match the lease to the verified MAC before strict SSH. Preserve the private checkpoint and artifacts described in docs/HUMAN-GUIDE.md and recipe 01. On resume restore reviewed variables and functions, inspect residual state and dependencies, and do not replay a consumed or uncertain gate. Keep source revision, approval, image digest/signer, per-guest identity, receipts, exit status, residual state and next action private. Use only sanitized evidence in chat.

First respond with pinned-source access and the proposed read-only Gate 00. If access is unavailable, stop at that boundary. Wait for evidence and separate approval before any in-scope mutation.`;
}
function update() {
  output.value = buildPrompt(Object.fromEntries(new FormData(form)));
  count.textContent = `${output.value.length.toLocaleString()} chars`;
  status.textContent = '';
}
form.addEventListener('submit', e => e.preventDefault());
form.addEventListener('change', update);
update();
document.querySelector('#copy').addEventListener('click', async () => {
  try {
    if (navigator.clipboard && window.isSecureContext) await navigator.clipboard.writeText(output.value);
    else { output.focus(); output.select(); if (!document.execCommand('copy')) throw new Error('clipboard unavailable'); }
    status.textContent = 'Prompt copied. Paste it into your AI.';
  } catch (_) { output.focus(); output.select(); status.textContent = 'Clipboard unavailable. Press Ctrl+C or ⌘C, or use Save .txt.'; }
});
document.querySelector('#download').addEventListener('click', () => {
  const url = URL.createObjectURL(new Blob([output.value + '\n'], {type:'text/plain;charset=utf-8'}));
  const a = document.createElement('a'); a.href = url; a.download = 'unified-lab-onboarding.txt'; a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000); status.textContent = 'Prompt saved as text.';
});
