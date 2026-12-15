' Starts DSH Desktop Pets from this source checkout without a console window.
Set fso = CreateObject("Scripting.FileSystemObject")
repo = fso.GetParentFolderName(fso.GetParentFolderName(WScript.ScriptFullName))
Set sh = CreateObject("WScript.Shell")
sh.CurrentDirectory = repo
sh.Run """C:\Program Files\nodejs\node.exe"" """ & repo & "\launch.js""", 0, False
