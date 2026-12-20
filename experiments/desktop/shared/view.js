"use strict";

(async () => {
  const status = document.getElementById("status");
  const output = document.getElementById("output");
  let bridge;
  if (window.electriforgeExperiment) {
    bridge = window.electriforgeExperiment;
  } else if (window.__TAURI__) {
    bridge = {
      send: (message) => window.__TAURI__.core.invoke("send_request", { message }),
      close: () => window.__TAURI__.core.invoke("close_experiment"),
      onEvent: (callback) => window.__TAURI__.event.listen("worker-event", (event) => callback(event.payload)),
    };
  } else {
    status.textContent = "No desktop bridge available.";
    return;
  }
  await bridge.onEvent((event) => {
    status.textContent = event.status;
    output.textContent = JSON.stringify(event, null, 2);
    if (event.status === "ready" || event.status === "listed") window.electriforgeWorkerReady = true;
  });
  for (const action of ["list", "sample", "start", "cancel", "result"]) {
    document.getElementById(action).addEventListener("click", async () => {
      try {
        await bridge.send({ version: 1, id: `${action}-${Date.now()}`, action });
      } catch (error) {
        status.textContent = `Worker error: ${error}`;
      }
    });
  }
  document.getElementById("close").addEventListener("click", () => bridge.close());
  await bridge.send({ version: 1, id: "ready-check", action: "list" });
})();
