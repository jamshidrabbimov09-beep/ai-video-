@echo off
call "%~dp0toxtatish.bat" jim
del "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\SubtitrBot.lnk" 2>nul
echo Avtostart o'chirildi va bot to'xtatildi.
pause
