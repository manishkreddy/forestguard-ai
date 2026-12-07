@echo off
title ForestGuard AI - Online Launcher
echo ========================================================
echo   Starting ForestGuard AI Web Server & Cloudflare Tunnel
echo ========================================================

start "" streamlit run app.py --server.port 8501 --server.headless true --server.enableCORS false --server.enableXsrfProtection false

timeout /t 3 /nobreak > nul

echo Connecting to Cloudflare global network...
.\cloudflared.exe tunnel --url http://localhost:8501

pause
