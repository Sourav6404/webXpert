@echo off
title WebXpert - Starting Servers
color 0A
echo.
echo  ===================================
echo    WebXpert - Starting All Servers
echo  ===================================
echo.

echo  [1/2] Starting Django Backend...
start "WebXpert - Django Backend" cmd /k "cd /d e:\pep\weXpert1\backend && ..\venv\Scripts\python.exe manage.py runserver"

echo  Waiting 3 seconds for backend to start...
timeout /t 3 /nobreak > nul

echo  [2/2] Starting React Frontend...
start "WebXpert - React Frontend" cmd /k "cd /d e:\pep\weXpert1\frontend && npm start"

echo.
echo  ===================================
echo   Both servers are starting!
echo   Backend:  http://localhost:8000
echo   Frontend: http://localhost:3000
echo  ===================================
echo.
echo  Keep both windows open while using the app.
echo  Press any key to close this launcher...
pause > nul
