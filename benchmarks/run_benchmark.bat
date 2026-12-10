@echo off
setlocal
cd /d "%~dp0.."
py -3 benchmarks\run_benchmark.py %*
set "RC=%ERRORLEVEL%"
echo.
echo HemoMemo benchmark exit code: %RC%
pause
exit /b %RC%
