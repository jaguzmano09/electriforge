"use strict";
const invoke = window.__TAURI__.core.invoke;
const status = document.getElementById("status");
const names = ["title", "objective", "scope", "exclusions"];
const managementNames = ["activities", "assumptions", "pending"];
const registerNames = ["requirements", "decisions", "risks"];
let projectReady = false;
let projectId = null;
let projectRevision = null;
let stableActivities = false;
let dirty = false;
let generation = 0;
let folderGeneration = 0;
let pending = null;
let activeAssistant = null;
let nextAssistantId = 0;
let activityLabels = new Map();
let pvInputGeneration = 0;
const assistantStatus = document.getElementById("assistant-status");
function clearProposal() {
  generation++;
  document.getElementById("critical-path-result").textContent = "Not calculated.";
  if (activeAssistant !== null) {
    const id = activeAssistant; activeAssistant = null;
    void invoke("cancel_assistant", {id}).catch(() => {});
  }
  document.getElementById("assistant-cancel").disabled = true;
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
for (const name of [...names, ...managementNames, ...registerNames, "wbs-packages", "wbs-links", "wbs-dictionary", "activity-durations", "activity-edges", "assistant-context", "assistant-timeout"]) {
  document.getElementById(name).addEventListener("input", () => { clearProposal(); if (!["assistant-context", "assistant-timeout"].includes(name)) { dirty = true; document.getElementById("pv-output").textContent = "Project has unsaved changes; review the saved balance after saving or reopening."; } });
}
for (const name of ["pv-source", "pv-boundary", "pv-intervals"]) document.getElementById(name).addEventListener("input", () => { pvInputGeneration++; document.getElementById("pv-output").textContent = "Inputs changed; previously saved results remain unchanged."; });
document.getElementById("choose").addEventListener("click", async () => {
  projectReady = false; projectId = null; projectRevision = null; stableActivities = false; dirty = false; document.getElementById("migrate-activities").disabled = true; document.getElementById("critical-path").disabled = true; folderGeneration++; clearProposal(); document.getElementById("assistant-context").value = ""; assistantStatus.textContent = "";
  for (const name of [...managementNames, ...registerNames, "wbs-packages", "wbs-links", "wbs-dictionary", "activity-durations", "activity-edges"]) { document.getElementById(name).value = ""; document.getElementById(name).disabled = true; }
  document.getElementById("wbs-view").textContent = "No packages.";
  document.getElementById("dependency-order").textContent = "No activities.";
  for (const name of ["pv-source", "pv-boundary", "pv-intervals"]) document.getElementById(name).value = "";
  document.getElementById("pv-output").textContent = "No balance selected.";
  document.getElementById("legacy-records").textContent = "Open a project to review historical activities and inputs.";
  try { const folder = await invoke("choose_folder"); document.getElementById("folder").textContent = folder || "No folder selected."; for (const name of names) document.getElementById(name).value = ""; status.textContent = ""; }
  catch (error) { status.textContent = String(error); }
});
document.getElementById("inspect-browser").addEventListener("click", async () => {
  clearProposal(); const currentFolder = folderGeneration;
  status.textContent = "Inspecting historical workspace...";
  try {
    const result = await invoke("project_request", {operation: "inspect_browser", project: {}});
    if (currentFolder !== folderGeneration) return;
    if (!result.ok) { status.textContent = result.error; return; }
    document.getElementById("legacy-records").textContent = JSON.stringify(result.result, null, 2);
    status.textContent = "Historical workspace displayed read only; no records were merged.";
  } catch (error) { if (currentFolder === folderGeneration) status.textContent = String(error); }
});
for (const operation of ["create", "open", "save", "recover", "migrate_activity_ids"]) {
  document.getElementById(operation === "migrate_activity_ids" ? "migrate-activities" : operation).addEventListener("click", async () => {
    if (operation === "migrate_activity_ids" && dirty) { status.textContent = "Save or reopen the project before migration."; return; }
    clearProposal();
    const currentFolder = folderGeneration;
    if (operation !== "save") projectReady = false;
    const project = Object.fromEntries(names.map(name => [name, document.getElementById(name).value]));
    const management = Object.fromEntries(managementNames.map(name => [name, document.getElementById(name).value.split(/\r?\n/).map(item => item.trim()).filter(Boolean)]));
    let activityRecords = null;
    if (stableActivities && operation === "save") {
      activityRecords = management.activities.map(line => { const split = line.indexOf("|"); const id = split < 0 ? "" : line.slice(0, split).trim(); return {id: id === "new" ? window.crypto.randomUUID().replaceAll("-", "") : id, title: split < 0 ? "" : line.slice(split + 1).trim()}; });
      management.activities = activityRecords.map(item => item.title);
    }
    const register = Object.fromEntries(registerNames.map(name => [name, document.getElementById(name).value.split(/\r?\n/).map(item => item.trim()).filter(Boolean).map(item => { const split = item.indexOf("|"); return {status: split < 0 ? "" : item.slice(0, split).trim(), description: split < 0 ? item : item.slice(split + 1).trim()}; })]));
    const lines = name => document.getElementById(name).value.split(/\r?\n/).map(item => item.trim()).filter(Boolean);
    const wbs = {packages: lines("wbs-packages").map(line => { const parts = line.split("|"); return {code: (parts[0] || "").trim(), parent: (parts[1] || "").trim(), title: parts.length === 3 ? parts[2].trim() : ""}; }), links: lines("wbs-links").map(line => { const parts = line.split("|"); return {activity: (parts[0] || "").trim(), package: parts.length === 2 ? parts[1].trim() : ""}; })};
    const wbsDictionary = lines("wbs-dictionary").map(line => { const parts = line.split("|").map(part => part.trim()); const [code, description, deliverable, responsible, acceptance, state] = parts; return {code: code || "", description: description || "", deliverable: deliverable || "", responsible: responsible || "", acceptance: acceptance || "", status: parts.length === 6 ? state : "invalid"}; });
    const activityDependencies = {durations: lines("activity-durations").map(line => { const p = line.split("|").map(part => part.trim()); return {activity: p[0] || "", duration: p.length === 3 ? p[1] || null : "invalid", unit: p.length === 3 ? p[2] || null : "invalid"}; }), edges: lines("activity-edges").map(line => { const p = line.split("|").map(part => part.trim()); return {predecessor: p[0] || "", successor: p.length === 2 ? p[1] : ""}; })};
    status.textContent = "Working...";
    try {
      const result = await invoke("project_request", {operation, project, management, register, activityDependencies: stableActivities && operation === "save" ? activityDependencies : null, wbsDictionary: operation === "save" ? wbsDictionary : null, wbs: stableActivities ? null : wbs, activityRecords, wbsIds: stableActivities && operation === "save" ? wbs : null, expectedRevision: projectRevision, expectedProjectId: projectId});
      if (currentFolder !== folderGeneration) return;
      if (!result.ok) { status.textContent = result.error; return; }
      for (const name of names) document.getElementById(name).value = result.result.project[name];
      for (const name of managementNames) { document.getElementById(name).value = result.result.management[name].join("\n"); document.getElementById(name).disabled = false; }
      for (const name of registerNames) { document.getElementById(name).value = result.result.register[name].map(item => `${item.status} | ${item.description}`).join("\n"); document.getElementById(name).disabled = false; }
      stableActivities = Array.isArray(result.result.activity_records);
      if (stableActivities) document.getElementById("activities").value = result.result.activity_records.map(item => `${item.id} | ${item.title}`).join("\n");
      document.getElementById("activity-format").textContent = stableActivities ? "One per line: activity ID | title. Add with new | title, then save to obtain an ID." : "Before migration: one activity per line.";
      document.getElementById("migrate-activities").disabled = stableActivities;
      const deps = result.result.activity_dependencies || {durations: [], edges: []};
      document.getElementById("activity-durations").value = deps.durations.map(item => `${item.activity} | ${item.duration ?? ""} | ${item.unit ?? ""}`).join("\n");
      document.getElementById("activity-edges").value = deps.edges.map(item => `${item.predecessor} | ${item.successor}`).join("\n");
      document.getElementById("activity-durations").disabled = !stableActivities; document.getElementById("activity-edges").disabled = !stableActivities;
      const activityNames = new Map((result.result.activity_records || []).map(item => [item.id, item.title]));
      activityLabels = activityNames;
      document.getElementById("critical-path").disabled = !stableActivities;
      document.getElementById("dependency-order").textContent = (result.result.dependency_order || []).map(id => `${id} | ${activityNames.get(id) || id}`).join("\n") || "No activities.";
      const structure = stableActivities ? result.result.wbs_ids : result.result.wbs;
      document.getElementById("wbs-packages").value = structure.packages.map(item => `${item.code} | ${item.parent} | ${item.title}`).join("\n");
      document.getElementById("wbs-links").value = structure.links.map(item => `${item.activity} | ${item.package}`).join("\n");
      document.getElementById("wbs-packages").disabled = false; document.getElementById("wbs-links").disabled = false;
      document.getElementById("wbs-dictionary").value = (result.result.wbs_dictionary || []).map(item => `${item.code} | ${item.description} | ${item.deliverable} | ${item.responsible} | ${item.acceptance} | ${item.status}`).join("\n");
      document.getElementById("wbs-dictionary").disabled = false;
      const tree = []; const seen = new Set();
      function visit(parent, depth) { if (depth > 100) return; for (const item of structure.packages.filter(entry => entry.parent === parent && !seen.has(entry.code))) { seen.add(item.code); tree.push(`${"  ".repeat(depth)}${item.code}: ${item.title}`); for (const link of structure.links.filter(entry => entry.package === item.code)) { const found = stableActivities && result.result.activity_records.find(entry => entry.id === link.activity); tree.push(`${"  ".repeat(depth + 1)}Activity: ${found ? found.title : link.activity}`); } visit(item.code, depth + 1); } }
      visit("", 0); document.getElementById("wbs-view").textContent = tree.join("\n") || "No packages.";
      document.getElementById("legacy-records").textContent = JSON.stringify(result.result.legacy, null, 2);
      projectId = result.result.project_id; projectRevision = result.result.revision;
      projectReady = true;
      dirty = false;
      status.textContent = "Project " + operation + " completed.";
    } catch (error) { if (currentFolder === folderGeneration) status.textContent = String(error); }
  });
}
document.getElementById("critical-path").addEventListener("click", async () => {
  const output = document.getElementById("critical-path-result");
  if (!projectReady || !stableActivities) { output.textContent = "Open a project with stable activity IDs first."; return; }
  if (dirty) { output.textContent = "Save or reopen the project before calculating."; return; }
  const current = generation, folder = folderGeneration, revision = projectRevision, selected = projectId;
  output.textContent = "Calculating saved revision...";
  try {
    const reply = await invoke("project_request", {operation: "critical_path", project: {}, expectedProjectId: selected, expectedRevision: revision});
    if (current !== generation || folder !== folderGeneration || revision !== projectRevision) return;
    if (!reply.ok) { output.textContent = reply.error; return; }
    const result = reply.result;
    if (result.project_id !== selected || result.revision !== revision) { output.textContent = "Project changed; reopen before calculating."; return; }
    const label = id => `${id} | ${activityLabels.get(id) || id}`;
    if (result.status === "incomplete") { output.textContent = "Missing duration estimates (unknown, not zero):\n" + result.missing_activity_ids.map(label).join("\n"); return; }
    if (result.status !== "complete") { output.textContent = "Invalid calculation response."; return; }
    const details = result.activities.map(item => `${label(item.id)}: ES ${item.earliest_start}, EF ${item.earliest_finish}, LS ${item.latest_start}, LF ${item.latest_finish}, float ${item.total_float} min${item.critical ? " [critical]" : ""}`);
    const edges = result.critical_edges.map(item => `${item.predecessor} -> ${item.successor}`);
    output.textContent = `Experimental saved revision ${revision}; elapsed minutes, 24-hour days; no dates or resource leveling.\nProject duration: ${result.project_duration} min\nCritical path count: ${result.critical_path_count}\nCritical edges:\n${edges.join("\n") || "(none)"}\nActivities:\n${details.join("\n")}`;
  } catch (error) { if (current === generation && folder === folderGeneration) output.textContent = String(error); }
});
for (const operation of ["synthetic_pv_run", "synthetic_pv_latest"]) {
  document.getElementById(operation === "synthetic_pv_run" ? "pv-run" : "pv-latest").addEventListener("click", async () => {
    const output = document.getElementById("pv-output");
    if (!projectReady) { output.textContent = "Open a synthetic project first."; return; }
    if (dirty) { output.textContent = "Save or reopen project changes first."; return; }
    const folder = folderGeneration, revision = projectRevision, selected = projectId;
    const context = generation, inputGeneration = pvInputGeneration;
    let pvData = null;
    if (operation === "synthetic_pv_run") {
      const lines = document.getElementById("pv-intervals").value.split(/\r?\n/).filter(line => line.trim());
      if (lines.some(line => line.split("|").length !== 4)) { output.textContent = "Each interval needs four pipe-separated fields."; return; }
      const intervals = lines.map(line => {
        const parts = line.split("|").map(part => part.trim());
        return {start: parts[0], end: parts[1], demand_kwh: parts[2], generation_kwh: parts[3]};
      });
      pvData = {source: document.getElementById("pv-source").value, boundary: document.getElementById("pv-boundary").value, intervals};
    }
    output.textContent = "Working on synthetic balance...";
    try {
      const reply = await invoke("project_request", {operation, project: pvData || {}, expectedProjectId: selected, expectedRevision: revision});
      if (folder !== folderGeneration || selected !== projectId) return;
      if (!reply.ok) { output.textContent = reply.error; return; }
      if (reply.result.project_id !== selected) { output.textContent = "Project changed; reopen."; return; }
      if (context !== generation || revision !== projectRevision) {
        output.textContent = "Project or form changed; reopen before continuing. A balance may have been saved.";
        return;
      }
      if (operation === "synthetic_pv_run") { projectRevision = reply.result.revision; clearProposal(); }
      const record = reply.result.record;
      if (!record) { output.textContent = "No synthetic balance saved for this project."; return; }
      const stale = record.recorded_project_revision !== reply.result.revision;
      const inputsChanged = inputGeneration !== pvInputGeneration;
      output.textContent = (stale ? "Project changed since this balance was saved. Review its inputs and recalculate.\n" : "") + (inputsChanged ? "Inputs changed during the request; the saved record uses the inputs listed below.\n" : "") + JSON.stringify(record, null, 2);
    } catch (error) { if (folder === folderGeneration) output.textContent = String(error); }
  });
}
document.getElementById("assistant-propose").addEventListener("click", async () => {
  clearProposal();
  if (!projectReady) { assistantStatus.textContent = "Create or open a project first."; return; }
  const context = document.getElementById("assistant-context").value;
  const timeoutSeconds = Number(document.getElementById("assistant-timeout").value);
  if (!Number.isInteger(timeoutSeconds) || timeoutSeconds < 1 || timeoutSeconds > 120) {
    assistantStatus.textContent = "Choose a timeout between 1 and 120 seconds."; return;
  }
  const current = generation;
  const id = Date.now() * 1000 + (++nextAssistantId % 1000);
  activeAssistant = id;
  document.getElementById("assistant-cancel").disabled = false;
  assistantStatus.textContent = "Generating synthetic proposal...";
  try {
    await invoke("begin_assistant", {id});
    if (current !== generation || activeAssistant !== id) { await invoke("cancel_assistant", {id}); return; }
    const result = await invoke("synthetic_proposal", {context, id, timeoutSeconds, projectId, revision: projectRevision});
    if (current !== generation || !document.getElementById("assistant-enable").checked) return;
    if (!result.ok) throw new Error(result.error);
    const response = result.result;
    const proposal = response.proposal;
    if (response.version !== 1 || response.source !== "synthetic" || response.project_id !== projectId || response.revision !== projectRevision || !proposal ||
        typeof proposal.objective !== "string" || !proposal.objective.trim() || proposal.objective.length > 5000 ||
        !Array.isArray(proposal.missing_inputs) || proposal.missing_inputs.length > 20 ||
        proposal.missing_inputs.some(item => typeof item !== "string" || !item.trim() || item.length > 500)) {
      throw new Error("Invalid synthetic proposal response.");
    }
    pending = {objective: proposal.objective, projectId, revision: projectRevision};
    document.getElementById("assistant-objective").textContent = pending.objective;
    const list = document.getElementById("assistant-missing");
    for (const item of proposal.missing_inputs) { const li = document.createElement("li"); li.textContent = item; list.appendChild(li); }
    document.getElementById("assistant-review").hidden = false;
    assistantStatus.textContent = "Synthetic proposal ready for review; nothing has been saved.";
  } catch (error) {
    if (current === generation) {
      const message = String(error);
      assistantStatus.textContent = message.includes("timed out") ? "Assistant request timed out; nothing was saved." : message.includes("Project changed") ? "Project changed; reopen it and request a new proposal." : "Unable to generate a valid synthetic proposal.";
    }
  } finally {
    if (activeAssistant === id) { activeAssistant = null; document.getElementById("assistant-cancel").disabled = true; }
  }
});
document.getElementById("assistant-cancel").addEventListener("click", () => {
  clearProposal(); assistantStatus.textContent = "Assistant request cancelled; nothing was saved.";
});
document.getElementById("assistant-apply").addEventListener("click", async () => {
  if (pending === null || !projectReady) return;
  const proposal = pending; const current = generation;
  try {
    const result = await invoke("project_request", {operation: "check_revision", project: {}});
    if (current !== generation || pending !== proposal) return;
    if (!result.ok || result.result.project_id !== proposal.projectId || result.result.revision !== proposal.revision) {
      clearProposal(); assistantStatus.textContent = "Project changed; reopen it and request a new proposal."; return;
    }
    document.getElementById("objective").value = proposal.objective;
    dirty = true;
    clearProposal();
    assistantStatus.textContent = "Proposal applied to form only; save to persist.";
  } catch (_) { clearProposal(); assistantStatus.textContent = "Could not verify project revision; proposal not applied."; }
});
document.getElementById("assistant-reject").addEventListener("click", () => {
  clearProposal(); assistantStatus.textContent = "Proposal rejected; project unchanged.";
});
