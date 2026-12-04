# ia_fresh

Asistente personal de Santiago, construido sobre [OpenJarvis](https://github.com/open-jarvis/OpenJarvis).
Agente flotante (avatar pixel-art) a la derecha de la pantalla, que se arrastra y se abre con un clic.

## Qué hace
- Leer/editar archivos, ejecutar comandos y usar git (herramientas de OpenJarvis, activadas en `config/ia_fresh.toml`).
- Crear dashboards HTML (`dashboard_create`, en `ia_fresh/tools.py`; salen en `dashboards/`).
- Enviar y recibir mensajes por Telegram / WhatsApp / email / Teams (descomenta el canal en la config).
- Navegar webs, leer PDF, memoria persistente.

## Arrancar (Windows)
Requisitos: Python 3.11+, Node 22+, [Ollama](https://ollama.com) con un modelo (`ollama pull qwen3.5:9b`).

    iniciar.bat

`Ctrl+Alt+J` muestra/oculta el agente. Clic en la cara = abrir chat; arrastrar = moverlo.

## Estructura
- `config/ia_fresh.toml` — modelo, permisos (`tools.enabled`), canales, personalidad.
- `ia_fresh/` — herramientas propias y lanzador (`python -m ia_fresh`).
- `overlay/` — interfaz flotante (Electron).

## Seguridad
`tools.enabled` es el permiso completo: `shell_exec` y `file_write` no tienen restricción de carpeta.
Quita herramientas que no quieras darle. Nunca subas tokens al repo (`.env` está ignorado).
