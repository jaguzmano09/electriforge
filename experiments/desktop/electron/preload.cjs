"use strict";
const { contextBridge, ipcRenderer } = require("electron");
contextBridge.exposeInMainWorld("electriforgeExperiment", {
  send: (message) => ipcRenderer.invoke("request", message),
  close: () => ipcRenderer.invoke("close-experiment"),
  onEvent: (callback) => {
    ipcRenderer.on("worker-event", (_event, data) => callback(data));
    return ipcRenderer.invoke("subscribe");
  },
});
