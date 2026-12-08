@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PY=python
where python >nul 2>nul || set PY=py
where %PY% >nul 2>nul || goto nopy
echo Kutubxonalar ornatilmoqda, kuting...
%PY% -m pip install --upgrade pip
%PY% -m pip install -r requirements.txt || goto err
%PY% -m pip install cryptg >nul 2>nul || echo (cryptg ornatilmadi - muhim emas, yuklash biroz sekinroq boladi)
echo ffmpeg tayyorlanmoqda (birinchi marta 1-2 daqiqa)...
%PY% -c "import static_ffmpeg; static_ffmpeg.add_paths(); print(\"ffmpeg tayyor\")"
echo.
echo ===== TAYYOR =====
pause
exit /b
:nopy
echo.
echo PYTHON TOPILMADI.
echo python.org/downloads saytidan Python ni yuklab ornating.
echo Ornatishda pastdagi "Add python.exe to PATH" belgisini ALBATTA qoying.
echo Keyin bu faylni qayta ishga tushiring.
pause
exit /b
:err
echo XATO chiqdi. Shu oynaning rasmini yuboring.
pause
