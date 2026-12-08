@echo off
chcp 65001 >nul
cd /d "%~dp0"
call "%~dp0toxtatish.bat" jim
powershell -NoProfile -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut([Environment]::GetFolderPath('Startup')+'\SubtitrBot.lnk'); $s.TargetPath='wscript.exe'; $s.Arguments='\"%~dp0fonda.vbs\"'; $s.WorkingDirectory='%~dp0'; $s.Save()"
start "" wscript.exe "%~dp0fonda.vbs"
echo.
echo TAYYOR: bot endi fonda ishlayapti (oynasiz).
echo Kompyuter yoqilganda ham o'zi ishga tushadi.
echo To'xtatish uchun: toxtatish.bat
pause
