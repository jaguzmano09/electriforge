// Desktop UI behavior with a deterministic transport double, not a native Tauri test.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

class Element {
  constructor() { this.value = ""; this.checked = false; this.hidden = false; this.disabled = false; this.textContent = ""; this.children = []; this.handlers = {}; }
  addEventListener(type, fn) { this.handlers[type] = fn; }
  replaceChildren() { this.children = []; }
  appendChild(item) { this.children.push(item); }
  fire(type) { return this.handlers[type]({target: this}); }
}
const elements = new Map();
const get = id => { if (!elements.has(id)) elements.set(id, new Element()); return elements.get(id); };
let folder = "one";
let calls = [];
let pending;
const invoke = async (command, args) => {
  if (command === "choose_folder") return folder;
  if (command === "project_request" && args.operation === "create") return {ok: true, result: {
    project: args.project, project_id: folder, revision: 1,
    management: {activities: [], assumptions: [], pending: []},
    register: {requirements: [], decisions: [], risks: []},
    wbs: {packages: [], links: []}, legacy: {activities: [], inputs: [], attachments: []}
  }};
  if (command === "project_request" && args.operation.startsWith("synthetic_pv_")) {
    calls.push(args);
    return new Promise(resolve => { pending = resolve; });
  }
  if (command === "cancel_assistant") return;
  throw new Error("Unexpected command: " + command);
};
const document = {getElementById: get, createElement: () => new Element()};
vm.runInNewContext(fs.readFileSync("desktop/ui/app.js", "utf8"), {window: {__TAURI__: {core: {invoke}}}, document, Error, Number, String});

(async () => {
  await get("choose").fire("click");
  get("title").value = "Synthetic";
  await get("create").fire("click");
  get("pv-source").value = "fictional";
  get("pv-boundary").value = "AC";
  get("pv-intervals").value = "bad | row";
  await get("pv-run").fire("click");
  assert.match(get("pv-output").textContent, /four pipe-separated fields/);
  assert.equal(calls.length, 0);
  get("pv-intervals").value = "2026-01-01T00:00:00Z | 2026-01-01T01:00:00Z | 2 | 3";
  let run = get("pv-run").fire("click");
  assert.equal(calls[0].project.intervals[0].demand_kwh, "2");
  assert.equal(calls[0].expectedRevision, 1);
  pending({ok: true, result: {project_id: "one", revision: 2, record: {recorded_project_revision: 2, source: "fictional"}}});
  await run;
  assert.match(get("pv-output").textContent, /fictional/);
  run = get("pv-latest").fire("click");
  assert.equal(calls[1].expectedRevision, 2);
  pending({ok: true, result: {project_id: "one", revision: 2, record: {recorded_project_revision: 1}}});
  await run;
  assert.match(get("pv-output").textContent, /Project changed since/);
  run = get("pv-run").fire("click");
  get("pv-source").value = "edited while running";
  get("pv-source").fire("input");
  pending({ok: true, result: {project_id: "one", revision: 3, record: {recorded_project_revision: 3, source: "fictional"}}});
  await run;
  assert.match(get("pv-output").textContent, /Inputs changed during the request/);
  assert.match(get("pv-output").textContent, /fictional/);
  run = get("pv-latest").fire("click");
  folder = "two";
  await get("choose").fire("click");
  pending({ok: true, result: {project_id: "one", revision: 3, record: {source: "old project"}}});
  await run;
  assert.equal(get("pv-output").textContent, "No balance selected.");
  assert.equal(get("pv-source").value, "");
  console.log("PASS: synthetic PV input, revision, stale result and project switch UI doubles");
})().catch(error => { console.error(error); process.exitCode = 1; });
