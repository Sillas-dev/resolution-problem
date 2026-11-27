@echo off
chcp 65001 >nul
cd /d "%~dp0"
python tools\ps.py doctor
echo.
claude "/resolver-problema"
