@echo off
setlocal EnableDelayedExpansion
chcp 65001 >nul
title Google One Billing Sandbox Lite (v1.0.0)

set "SUITE_ROOT=%~dp0"
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"

rem ---- 1. Locate Python 3.9+ portably ----
set "PYEXE="
for /d %%D in ("%LOCALAPPDATA%\Python\pythoncore-*") do if not defined PYEXE if exist "%%D\python.exe" set "PYEXE=%%D\python.exe"
if not defined PYEXE for /f "delims=" %%I in ('where python.exe 2^>nul') do if not defined PYEXE (
  "%%I" -c "import sys; raise SystemExit(0 if sys.version_info>=(3,9) else 1)" >nul 2>&1 && set "PYEXE=%%I"
)
if not defined PYEXE if exist "%LOCALAPPDATA%\Programs\Python\Python314\python.exe" set "PYEXE=%LOCALAPPDATA%\Programs\Python\Python314\python.exe"
if not defined PYEXE if exist "%LOCALAPPDATA%\Programs\Python\Python313\python.exe" set "PYEXE=%LOCALAPPDATA%\Programs\Python\Python313\python.exe"
if not defined PYEXE if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" set "PYEXE=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if not defined PYEXE if exist "%LOCALAPPDATA%\Programs\Python\Python311\python.exe" set "PYEXE=%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
if not defined PYEXE if exist "C:\Python314\python.exe" set "PYEXE=C:\Python314\python.exe"
if not defined PYEXE if exist "C:\Python313\python.exe" set "PYEXE=C:\Python313\python.exe"
if not defined PYEXE if exist "C:\Python312\python.exe" set "PYEXE=C:\Python312\python.exe"
if not defined PYEXE if exist "C:\Python311\python.exe" set "PYEXE=C:\Python311\python.exe"
if not defined PYEXE if exist "D:\Python\python.exe" set "PYEXE=D:\Python\python.exe"
if not defined PYEXE if exist "E:\Python\python.exe" set "PYEXE=E:\Python\python.exe"

if not defined PYEXE (
  echo ================================================================================
  echo   Google One Billing Sandbox Lite ^(v1.0.0^) - Zero-Python Quick Launch
  echo ================================================================================
  echo   [i] Python 3.9+ not detected. You can still open the interactive HTML sandbox directly!
  echo.
  echo     [1] Open Offline Visual Sandbox in Browser now ^(No Python required, Recommended^)
  echo     [2] Auto-install Python 3.12 via Windows winget ^(for full CLI menu^)
  echo     [0] Exit
  echo.
  set /p "CH=Select [1 / 2 / 0]: "
  if "!CH!"=="1" (
    start "" "%SUITE_ROOT%core\sandbox.html"
    exit /b 0
  )
  if "!CH!"=="2" (
    echo.
    echo Installing Python 3.12 via winget...
    winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
    echo.
    echo [OK] Done! Please close and re-open Start_Sandbox.bat.
    pause
    exit /b 0
  )
  exit /b 0
)

cd /d "%SUITE_ROOT%core"
"%PYEXE%" -X utf8 sandbox.py %*
set "RC=%ERRORLEVEL%"
if "%~1"=="" pause
exit /b %RC%
