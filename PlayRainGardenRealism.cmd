@echo off
setlocal
set "COURT_EDITOR=E:\UE\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe"
if not exist "%COURT_EDITOR%" (
  echo Open TouchAndTrigger.uproject in UE 5.8.4 and play L_RainGardenRealism.
  pause
  exit /b 1
)
start "" "%COURT_EDITOR%" "%~dp0TouchAndTrigger.uproject" /Game/Game/Maps/L_RainGardenRealism -game -windowed -ResX=1280 -ResY=720
