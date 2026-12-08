' Botni oynasiz (fonda) ishga tushiradi va to'xtab qolsa qayta yoqadi
Set sh = CreateObject("WScript.Shell")
sh.CurrentDirectory = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
Do
  sh.Run "cmd /c python bot.py || py bot.py", 0, True
  WScript.Sleep 15000
Loop
