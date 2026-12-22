@echo off
cd /d "%~dp0"
powershell -NoProfile -Command "Start-Process -FilePath python -ArgumentList 'preview.py' -WorkingDirectory (Get-Location).Path -WindowStyle Hidden"
