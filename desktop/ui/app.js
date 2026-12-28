"use strict";
const invoke = window.__TAURI__.core.invoke;
const status = document.getElementById("status");
const names = ["title", "objective", "scope", "exclusions"];
let projectReady = false;
let generation = 0;
let folderGeneration = 0;
let pending = null;
const assistantStatus = document.getElementById("assistant-status");
function clearProposal() {
  generation++;
  pending = null;
  assistantStatus.textContent = "";
  document.getElementById("assistant-review").hidden = true;
  document.getElementById("assistant-objective").textContent = "";
  document.getElementById("assistant-missing").replaceChildren();
}
document.getElementById("assistant-enable").addEventListener("change", (event) => {
  clearProposal();
  document.getElementById("assistant-controls").hidden = !event.target.checked;
  if (!event.target.checked) document.getElementById("assistant-context").value = "";
  assistantStatus.textContent = "";
});
for (const name of [...names, "assistant-context"]) {
  document.getElementById(name).addEventListener("input", clearProposal);
}
document.getElementById("choose").addEventListener("click", async () => {
  projectReady = false; folderGeneration++; clearProposal(); document.getElementById("assistant-context").value = ""; assistantStatus.textContent = "";
  try { const folder = await invoke("choose_folder"); document.getElementById("folder").textContent = folder || "No folder selected."; for (const name of names) document.getElementById(name).value = ""; status.textContent = ""; }
  catch (error) { status.textContent = String(error); }
});
for (const operation of ["create", "open", "save", "recover"]) {
  document.getElementById(operation).addEventListener("click", async () => {
    clearProposal();
    const currentFolder = folderGeneration;
    if (operation !== "save") projectReady = false;
    const project = Object.fromEntries(names.map(name => [name, document.getElementById(name).value]));
    status.textContent = "Working...";
    try {
      const result = await invoke("project_request", {operation, project});
      if (currentFolder !== folderGeneration) return;
      if (!result.ok) { status.textContent = result.error; return; }
      for (const name of names) document.getElementById(name).value = result.result.project[name];
      projectReady = true;
      status.textContent = "Project " + operation + " completed.";
    } catch (error) { if (currentFolder === folderGeneration) status.textContent = String(error); }
  });
}
document.getElementById("assistant-propose").addEventListener("click", async () => {
  clearProposal();
  if (!projectReady) { assistantStatus.textContent = "Create or open a project first."; return; }
  const context = document.getElementById("assistant-context").value;
  const current = generation;
  assistantStatus.textContent = "Generating synthetic proposal...";
  try {
    const result = await invoke("synthetic_proposal", {context});
    if (current !== generation || !document.getElementById("assistant-enable").checked) return;
    if (!result.ok) throw new Error(result.error);
    const response = result.result;
    const proposal = response.proposal;
    if (response.version !== 1 || response.source !== "synthetic" || !proposal ||
        typeof proposal.objective !== "string" || !proposal.objective.trim() || proposal.objective.length > 5000 ||
        !Array.isArray(proposal.missing_inputs) || proposal.missing_inputs.length > 20 ||
        proposal.missing_inputs.some(item => typeof item !== "string" || !item.trim() || item.length > 500)) {
      throw new Error("Invalid synthetic proposal response.");
    }
    pending = proposal.objective;
    document.getElementById("assistant-objective").textContent = pending;
    const list = document.getElementById("assistant-missing");
    for (const item of proposal.missing_inputs) { const li = document.createElement("li"); li.textContent = item; list.appendChild(li); }
    document.getElementById("assistant-review").hidden = false;
    assistantStatus.textContent = "Synthetic proposal ready for review; nothing has been saved.";
  } catch (_) {
    if (current === generation) assistantStatus.textContent = "Unable to generate a valid synthetic proposal.";
  }
});
document.getElementById("assistant-apply").addEventListener("click", () => {
  if (pending === null || !projectReady) return;
  document.getElementById("objective").value = pending;
  clearProposal();
  assistantStatus.textContent = "Proposal applied to form only; save to persist.";
});
document.getElementById("assistant-reject").addEventListener("click", () => {
  clearProposal(); assistantStatus.textContent = "Proposal rejected; project unchanged.";
});
