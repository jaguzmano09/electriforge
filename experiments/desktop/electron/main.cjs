"use strict";
const { app, BrowserWindow, ipcMain } = require("electron");
const { spawn } = require("node:child_process");
const path = require("node:path");
const readline = require("node:readline");

let worker;
app.whenReady().then(() => {
  const root = process.env.EF_EXPERIMENT_ROOT;
  const python = process.env.EF_EXPERIMENT_PYTHON;
  if (!root || !python) throw new Error("Set EF_EXPERIMENT_ROOT and EF_EXPERIMENT_PYTHON");
  const window = new BrowserWindow({
    width: 1000, height: 750, show: process.env.EF_EXPERIMENT_HIDDEN !== "1",
    webPreferences: { preload: path.join(__dirname, "preload.cjs"), sandbox: true, contextIsolation: true, nodeIntegration: false },
  });
  window.webContents.setWindowOpenHandler(() => ({ action: "deny" }));
  window.webContents.on("will-navigate", (event) => event.preventDefault());
  worker = spawn(python, [path.join(__dirname, "../shared/worker.py"), root], { stdio: ["pipe", "pipe", "pipe"], windowsHide: true });
  const events = [];
  let subscribed = false;
  readline.createInterface({ input: worker.stdout }).on("line", (line) => {
    try {
      const event = JSON.parse(line);
      if (subscribed) window.webContents.send("worker-event", event);
      else events.push(event);
    } catch { /* Treat malformed output as untrusted. */ }
  });
  ipcMain.handle("subscribe", () => { subscribed = true; for (const event of events.splice(0)) window.webContents.send("worker-event", event); });
  ipcMain.handle("close-experiment", () => window.close());
  ipcMain.handle("request", (_event, message) => {
    if (!message || message.version !== 1 || !["list", "sample", "start", "cancel", "result"].includes(message.action)) throw new Error("Invalid request");
    worker.stdin.write(`${JSON.stringify(message)}\n`);
  });
  window.loadFile(path.join(__dirname, "../shared/index.html"));
});
app.on("window-all-closed", () => { if (worker) worker.kill(); app.quit(); });
