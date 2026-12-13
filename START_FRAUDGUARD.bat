@echo off
title FraudGuard AI - BEYOND THE CODE
color 0B

cd /d "%~dp0"

echo ========================================
echo          FRAUDGUARD AI V6
echo          BEYOND THE CODE
echo ========================================
echo.
echo Starting FraudGuard AI...
echo.

if not exist ".venv\Scripts\python.exe" (
    echo ERROR: Python environment not found.
    pause
    exit /b 1
)

if not exist "core\scam_model_v6.pkl" (
    echo ERROR: Model V6 not found.
    pause
    exit /b 1
)

".venv\Scripts\python.exe" -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502

pause
