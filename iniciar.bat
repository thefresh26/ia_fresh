@echo off
REM Arranca el cerebro (OpenJarvis) y la interfaz flotante de ia_fresh.
cd /d "%~dp0"
if not exist .venv ( py -3.11 -m venv .venv && .venv\Scripts\pip install -q "openjarvis[server] @ git+https://github.com/open-jarvis/OpenJarvis.git" )
if not exist overlay\node_modules ( pushd overlay && call npm install && popd )
start "ia_fresh servidor" cmd /k ".venv\Scripts\python -m ia_fresh"
timeout /t 6 >nul
cd overlay && npm start
