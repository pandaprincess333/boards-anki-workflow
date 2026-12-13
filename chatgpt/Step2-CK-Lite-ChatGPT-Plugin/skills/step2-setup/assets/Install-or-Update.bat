@echo off
setlocal
cd /d "%~dp0"
set "PYTHONUTF8=1"
where py >nul 2>nul
if errorlevel 1 goto usepython
py -3 "install_toolkit.py"
goto done
:usepython
python "install_toolkit.py"
:done
set "study_result=%errorlevel%"
if not "%study_result%"=="0" echo See the message above.
pause
exit /b %study_result%
