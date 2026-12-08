@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Subtitr bot
set PY=python
where python >nul 2>nul || set PY=py
:loop
%PY% bot.py
echo Bot toxtadi. 10 soniyadan keyin qayta ishga tushadi (yopish uchun oynani yoping)...
timeout /t 10 >nul
goto loop
