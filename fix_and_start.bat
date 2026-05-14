@echo off
title WebXpert - Fixing Server
color 0E
echo.
echo  ======================================================
echo    WebXpert - Rebuilding Broken Virtual Environment
echo  ======================================================
echo.
echo  [1/4] Deleting corrupted 'venv' folder...
cd /d e:\pep\weXpert1
if exist "venv" RMDIR /S /Q "venv"

echo  [2/4] Creating fresh 'venv' with Python 3.11...
python -m venv venv

echo  [3/4] Installing backend requirements...
venv\Scripts\python.exe -m pip install --upgrade pip
venv\Scripts\python.exe -m pip install -r backend\requirements.txt
venv\Scripts\python.exe -m pip install scikit-learn

echo.
echo  [4/4] Starting Django Backend!
echo  ======================================================
start "WebXpert - Django Backend" cmd /k "cd /d e:\pep\weXpert1\backend && ..\venv\Scripts\python.exe manage.py runserver"

echo  Starting React Frontend too...
start "WebXpert - React Frontend" cmd /k "cd /d e:\pep\weXpert1\frontend && npm start"

echo.
echo  Done! Both servers should open in new windows shortly.
pause
