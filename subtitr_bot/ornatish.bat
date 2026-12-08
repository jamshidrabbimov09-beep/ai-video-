@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Kerakli dasturlar tekshirilmoqda...
where python >nul 2>nul || winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
where ffmpeg >nul 2>nul || winget install -e --id Gyan.FFmpeg --accept-package-agreements --accept-source-agreements
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
echo.
echo TAYYOR. Agar Python yoki ffmpeg hozir ornatilgan bolsa, oynani yopib, bu faylni yana bir marta ishga tushiring.
pause
