// Ventana flotante: transparente, sin marco, siempre encima, anclada a la derecha. Ctrl+Alt+J muestra/oculta.
const { app, BrowserWindow, ipcMain, globalShortcut, screen } = require("electron");
const path = require("path");

const API = process.env.IA_FRESH_URL || "http://127.0.0.1:8000";
const SIZES = { closed: [112, 112], open: [400, 580] };
let win;

function createWindow() {
  const { workArea } = screen.getPrimaryDisplay();
  const [w, h] = SIZES.closed;
  win = new BrowserWindow({
    width: w, height: h,
    x: workArea.x + workArea.width - w - 16, y: workArea.y + workArea.height - h - 16,
    frame: false, transparent: true, alwaysOnTop: true, resizable: false, skipTaskbar: true, hasShadow: false,
    webPreferences: { preload: path.join(__dirname, "preload.js"), contextIsolation: true },
  });
  win.setAlwaysOnTop(true, "screen-saver");
  win.loadFile("index.html");
}

// Mover (arrastre) y abrir/cerrar panel manteniendo la esquina inferior derecha fija.
ipcMain.on("move", (_e, { x, y }) => win.setPosition(Math.round(x), Math.round(y)));
ipcMain.on("panel", (_e, open) => {
  const b = win.getBounds(), [w, h] = SIZES[open ? "open" : "closed"];
  const wa = screen.getDisplayMatching(b).workArea;
  const nx = Math.min(Math.max(b.x + b.width - w, wa.x), wa.x + wa.width - w);
  const ny = Math.min(Math.max(b.y + b.height - h, wa.y), wa.y + wa.height - h);
  win.setBounds({ x: nx, y: ny, width: w, height: h });
});

// El chat sale por aquí (no por el renderer) para evitar CORS.
ipcMain.handle("chat", async (_e, messages) => {
  try {
    const models = await (await fetch(`${API}/v1/models`)).json();
    const model = process.env.IA_FRESH_MODEL || models.data?.[0]?.id || "default";
    const r = await fetch(`${API}/v1/chat/completions`, {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ model, messages, stream: false }),
    });
    const j = await r.json();
    if (!r.ok) return { error: j.detail || `Error ${r.status}` };
    return { text: j.choices?.[0]?.message?.content ?? "(sin respuesta)" };
  } catch (e) {
    return { error: `No logro conectar con ${API}. ¿Está corriendo el servidor? (iniciar.bat)` };
  }
});

app.whenReady().then(() => {
  createWindow();
  globalShortcut.register("Control+Alt+J", () => (win.isVisible() ? win.hide() : win.show()));
});
app.on("window-all-closed", () => app.quit());
