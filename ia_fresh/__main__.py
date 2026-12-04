"""`python -m ia_fresh` -> arranca el servidor de OpenJarvis con las herramientas y config de ia_fresh."""

import os
import sys
from pathlib import Path

os.environ.setdefault("OPENJARVIS_CONFIG", str(Path(__file__).resolve().parent.parent / "config" / "ia_fresh.toml"))

import ia_fresh.tools  # noqa: F401,E402  (registra dashboard_create)
from openjarvis.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.argv = ["jarvis", "serve", "--port", os.environ.get("IA_FRESH_PORT", "8000"), *sys.argv[1:]]
    main()
