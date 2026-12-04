const { contextBridge, ipcRenderer } = require("electron");
contextBridge.exposeInMainWorld("ia", {
  chat: (messages) => ipcRenderer.invoke("chat", messages),
  move: (x, y) => ipcRenderer.send("move", { x, y }),
  panel: (open) => ipcRenderer.send("panel", open),
});
