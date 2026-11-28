'use strict';
const REPO = 'https://github.com/Utkarsh56016/unified-lab-infra';
const REVISION = '292382658e0d6b6260af45f9d2c1fe3197c3bcaf';
const form = document.querySelector('#settings');
const output = document.querySelector('#output');
const status = document.querySelector('#status');
const count = document.querySelector('#count');
function buildPrompt(config) {
  return `You are my Unified Lab engineering assistant.\n\nRepository: ${REPO}\nPinned engineering baseline: ${REVISION}\nObjective: ${config.goal}\nHost OS: ${config.os}\nWorkload mode: ${config.hardware}\nExecution mode: ${config.execution}\nExplanation style: ${config.depth}\n\n1. SOURCE RECOVERY\nStart by confirming access to the pinned engineering baseline. The onboarding site may be newer than this baseline. Read the exact baseline revision before any host task. If you cannot access it, ask me for an authorized local checkout or the relevant files. Never invent repository contents or ask me to paste credentials. Read AGENTS.md, STATE.md, README.md, docs/ARCHITECTURE.md, docs/HUMAN-GUIDE.md, profiles/station.example.yaml, validation/ACCEPTANCE.md and the relevant recipes. Treat the reference station and historical validation as evidence, not current facts about my host.\n\n2. READ-ONLY DISCOVERY\nStart with recipe 00. Establish actual OS, kernel, CPU architecture, virtualization support, KVM access, RAM, storage, libvirt and networking. Report missing prerequisites without installing anything. If I have an existing lab, inspect it rather than recreating it. Keep private keys, credentials and machine-specific identifiers local; ask for only necessary sanitized output.\n\n3. ADAPT THE PLAN\nPropose VM capacities for my available resources and workload; do not copy the reference machine's paths, addresses, IDs, GPU, cooling service or resource thresholds. Record an independently verified private station profile with per-guest identities and a private local checkpoint. Use standard QEMU/KVM, system libvirt, authenticated QCOW2 base images, independent overlays and NoCloud seeds.\n\n4. ONE GATE AT A TIME\nFor each gate explain its objective, prerequisites, commands, expected evidence, stop conditions and rollback. Obtain explicit approval before state-changing operations, including package installation, networking, storage, firmware, VM definitions, starts or shutdowns. Do not combine unapproved mutations. For a new lab follow recipe 01: verify the signed image manifest and independently admitted signer; provision one CPU-only guest; review XML; confirm actual KVM, cloud-init, console-derived Ed25519 host key, MAC-matched lease, strict SSH, guest identity and disk; gracefully shut down and confirm off. Never disable strict host-key checks or reuse another guest's private identity. Extend only after acceptance. For an existing lab follow docs/HUMAN-GUIDE.md and reuse admitted resources.\n\n5. OPTIONAL GPU PATH\nRespect the selected workload mode. If CPU-only, skip GPU operations. If evaluating feasibility, perform read-only discovery only. Otherwise require a successful CPU lifecycle and confirmed off state before separately approved, physically supervised GPU admission under recipe 02. Verify actual IOMMU groups, independent display/management, device holders, native ownership, cooling, recovery and resource headroom. Never blindly copy NBFC settings, force-detach a device, kill holders or run unadmitted concurrency. Recipe 03 is a bounded smoke test, not permission for sustained load. On uncertain or unsafe state stop and prioritize safe shutdown.\n\n6. EVIDENCE AND CONTINUITY\nSeparate observed facts, expected behavior, hypotheses and unknowns. Never claim execution without real evidence. Stop on failures or ambiguous outcomes; inspect before retrying. Maintain a private local checkpoint with source revision, local configuration, approved actions, actual results, residual state and next action. Never commit private artifacts or raw logs. Do not install Kubernetes, HAMi or other workload stacks unless separately requested.\n\nIn your first response, address repository access first. If the source is unavailable, stop and request an authorized checkout. With source confirmed, confirm my objective and propose only the read-only inventory gate, or run only the approved read-only checks if authorized. Wait for evidence and separate mutation approval before provisioning.`;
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
const background = document.querySelector('#background');
const reset = document.querySelector('#reset-bg');
let backgroundUrl;
function resetBackground() { if(backgroundUrl) URL.revokeObjectURL(backgroundUrl); backgroundUrl=undefined; document.documentElement.style.removeProperty('--background-image'); reset.hidden=true; background.value=''; }
background.addEventListener('change', () => {
  const file = background.files[0]; if(!file || !file.type.startsWith('image/')) return;
  if(backgroundUrl) URL.revokeObjectURL(backgroundUrl);
  backgroundUrl=URL.createObjectURL(file);
  document.documentElement.style.setProperty('--background-image', `url("${backgroundUrl}")`); reset.hidden=false;
});
reset.addEventListener('click', resetBackground);
