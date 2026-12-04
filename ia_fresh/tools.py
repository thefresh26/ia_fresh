"""Herramientas propias de ia_fresh. Se registran al importar este módulo."""

from __future__ import annotations

import re
import webbrowser
from datetime import datetime
from pathlib import Path
from typing import Any

from openjarvis.core.registry import ToolRegistry
from openjarvis.core.types import ToolResult
from openjarvis.tools._stubs import BaseTool, ToolSpec

DASH_DIR = Path(__file__).resolve().parent.parent / "dashboards"

_PAGE = """<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4"></script>
<style>body{{font-family:system-ui,sans-serif;margin:0;padding:24px;background:#f6f5fb;color:#1d1b2e}}
h1{{margin:0 0 16px}}table{{border-collapse:collapse;background:#fff}}td,th{{border:1px solid #ddd;padding:6px 10px}}
.card{{background:#fff;border-radius:12px;padding:16px;box-shadow:0 1px 4px #0002}}</style></head>
<body><h1>{title}</h1>{body}</body></html>"""


@ToolRegistry.register("dashboard_create")
class DashboardCreateTool(BaseTool):
    tool_id = "dashboard_create"

    @property
    def spec(self) -> ToolSpec:
        return ToolSpec(
            name="dashboard_create",
            description=(
                "Crea un dashboard HTML y lo abre en el navegador. Pasa el contenido del <body>: "
                "tarjetas (class='card'), tablas y gráficos con <canvas> + Chart.js (ya incluido)."
            ),
            parameters={
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Título del dashboard."},
                    "body_html": {"type": "string", "description": "HTML del <body> (datos ya embebidos)."},
                },
                "required": ["title", "body_html"],
            },
            category="filesystem",
            required_capabilities=["file:write"],
        )

    def execute(self, **params: Any) -> ToolResult:
        title, body = params.get("title", ""), params.get("body_html", "")
        if not title or not body:
            return ToolResult(tool_name="dashboard_create", content="Faltan title o body_html.", success=False)
        DASH_DIR.mkdir(exist_ok=True)
        slug = re.sub(r"[^\w-]+", "-", title.lower()).strip("-") or "dashboard"
        path = DASH_DIR / f"{slug}-{datetime.now():%Y%m%d-%H%M%S}.html"
        path.write_text(_PAGE.format(title=title, body=body), encoding="utf-8")
        webbrowser.open(path.as_uri())
        return ToolResult(tool_name="dashboard_create", content=f"Dashboard creado y abierto: {path}", success=True)
