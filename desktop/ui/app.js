"use strict";
const invoke = window.__TAURI__.core.invoke;
const status = document.getElementById("status");
const names = ["title", "objective", "scope", "exclusions"];
document.getElementById("choose").addEventListener("click", async () => {
  try { const folder = await invoke("choose_folder"); document.getElementById("folder").textContent = folder || "No folder selected."; for (const name of names) document.getElementById(name).value = ""; status.textContent = ""; }
  catch (error) { status.textContent = String(error); }
});
for (const operation of ["create", "open", "save", "recover"]) {
  document.getElementById(operation).addEventListener("click", async () => {
    const project = Object.fromEntries(names.map(name => [name, document.getElementById(name).value]));
    status.textContent = "Working...";
    try {
      const result = await invoke("project_request", {operation, project});
      if (!result.ok) { status.textContent = result.error; return; }
      for (const name of names) document.getElementById(name).value = result.result.project[name];
      status.textContent = "Project " + operation + " completed.";
    } catch (error) { status.textContent = String(error); }
  });
}
