// UI logic with deterministic transport doubles; this is not a Tauri integration test.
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
get("assistant-timeout").value = "30";
const waits = [];
const cancelled = [];
let folder = "synthetic-one";
const invoke = async (command, args) => {
  if (command === "choose_folder") return folder;
  if (command === "project_request") return {ok: true, result: {project: args.project, project_id: folder, revision: 1, management: {activities: [], assumptions: [], pending: []}, register: {requirements: [], decisions: [], risks: []}, wbs: {packages: [], links: []}, legacy: {activities: [], inputs: [], attachments: []}}};
  if (command === "begin_assistant") return;
  if (command === "cancel_assistant") { cancelled.push(args.id); return; }
  if (command === "synthetic_proposal") return new Promise((resolve, reject) => waits.push({resolve, reject, args}));
  throw new Error("Unexpected command");
};
const document = {getElementById: get, createElement: () => new Element()};
vm.runInNewContext(fs.readFileSync("desktop/ui/app.js", "utf8"), {window: {__TAURI__: {core: {invoke}}}, document, Error, Number, String});
const tick = () => new Promise(resolve => setImmediate(resolve));
const reply = objective => ({ok: true, result: {version: 1, source: "synthetic", project_id: "synthetic-one", revision: 1, proposal: {objective, missing_inputs: ["Which input?"]}}});

(async () => {
  await get("choose").fire("click");
  get("title").value = "Synthetic";
  await get("create").fire("click");
  get("assistant-enable").checked = true;
  get("assistant-enable").fire("change");
  get("assistant-context").value = "Only supplied context";
  get("assistant-timeout").value = "121";
  await get("assistant-propose").fire("click");
  assert.match(get("assistant-status").textContent, /between 1 and 120/);
  assert.equal(waits.length, 0);
  get("assistant-timeout").value = "30";
  const slow = get("assistant-propose").fire("click");
  await tick();
  assert.equal(get("assistant-status").textContent, "Generating synthetic proposal...");
  assert.equal(get("assistant-cancel").disabled, false);
  assert.equal(waits[0].args.context, "Only supplied context");
  get("assistant-cancel").fire("click");
  assert.equal(get("assistant-status").textContent, "Assistant request cancelled; nothing was saved.");
  waits[0].resolve(reply("late cancelled result")); await slow;
  assert.equal(get("assistant-review").hidden, true);
  assert.ok(cancelled.includes(waits[0].args.id));

  const malformed = get("assistant-propose").fire("click"); await tick();
  waits[1].resolve({ok: true, result: {version: 1, source: "synthetic", project_id: "synthetic-one", revision: 1, proposal: {objective: 9, missing_inputs: []}}});
  await malformed;
  assert.match(get("assistant-status").textContent, /Unable to generate/);
  assert.equal(get("assistant-review").hidden, true);

  const failure = get("assistant-propose").fire("click"); await tick();
  waits[2].reject(new Error("Project worker timed out")); await failure;
  assert.match(get("assistant-status").textContent, /timed out/);

  const providerFailure = get("assistant-propose").fire("click"); await tick();
  waits[3].reject(new Error("synthetic provider failure")); await providerFailure;
  assert.match(get("assistant-status").textContent, /Unable to generate/);

  const changedContext = get("assistant-propose").fire("click"); await tick();
  get("assistant-context").value = "Changed data";
  get("assistant-context").fire("input");
  waits[4].resolve(reply("old context")); await changedContext;
  assert.equal(get("assistant-review").hidden, true);

  const changedAssumption = get("assistant-propose").fire("click"); await tick();
  get("assumptions").value = "New assumption";
  get("assumptions").fire("input");
  waits[5].resolve(reply("old project state")); await changedAssumption;
  assert.equal(get("assistant-review").hidden, true);

  const stale = get("assistant-propose").fire("click"); await tick();
  folder = "synthetic-two"; await get("choose").fire("click");
  waits[6].resolve(reply("wrong project")); await stale;
  assert.equal(get("assistant-review").hidden, true);
  assert.equal(get("objective").value, "");
  assert.equal(get("assistant-context").value, "");
  console.log("PASS: slow progress, cancellation, malformed output, provider failure, timeout and stale project response");
})().catch(error => { console.error(error); process.exitCode = 1; });
