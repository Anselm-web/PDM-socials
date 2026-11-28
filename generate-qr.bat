@echo off
setlocal
set /p PORTAL_URL=Paste the LIVE https:// portal address from Netlify: 
if "%PORTAL_URL%"=="" (
  echo No URL was entered.
  pause
  exit /b 1
)
python -m pip install -r requirements.txt
if errorlevel 1 (
  echo Could not install QR code requirements. Please ensure Python and pip are installed.
  pause
  exit /b 1
)
python generate_qr.py "%PORTAL_URL%"
if errorlevel 1 pause
pause
