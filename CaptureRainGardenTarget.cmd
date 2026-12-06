@echo off
setlocal
set "PROJECT=%~dp0"
if not defined UE_EDITOR set "UE_EDITOR=E:\UE\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe"
if not exist "%UE_EDITOR%" (
  echo Set UE_EDITOR to the UE 5.8.4 UnrealEditor.exe path.
  if /i not "%~1"=="/quiet" pause
  exit /b 1
)
set "RAIN_GARDEN_CAPTURE_ID=%RANDOM%-%RANDOM%-%RANDOM%"
set "RAIN_GARDEN_CAPTURE_SCRIPT=%PROJECT%Tools\capture_rain_garden_target.py"
set "TAKE=%PROJECT%Saved\Screenshots\RainGardenTarget\%RAIN_GARDEN_CAPTURE_ID%"
mkdir "%TAKE%" || goto failed
start "" /wait "%UE_EDITOR%" "%PROJECT%TouchAndTrigger.uproject" /Game/Game/Maps/L_RainGardenTarget -game -windowed -ForceRes -ResX=1920 -ResY=1080 -NoSplash -Unattended -EnablePlugins=PythonScriptPlugin -benchmark -fps=24 -benchmarkseconds=90 -abslog="%TAKE%\Unreal.log" -ExecCmds="py exec(open(__import__('os').environ['RAIN_GARDEN_CAPTURE_SCRIPT']).read())"
if errorlevel 1 goto failed
if not exist "%TAKE%\Capture.json" goto failed
echo "%TAKE%\RainGardenTarget.png"
if /i not "%~1"=="/quiet" start "" "%TAKE%"
exit /b 0

:failed
echo Capture failed. See "%TAKE%\Error.txt" or "%TAKE%\Unreal.log".
if /i not "%~1"=="/quiet" pause
exit /b 1
