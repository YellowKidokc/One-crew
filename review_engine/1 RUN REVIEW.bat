@echo off
setlocal EnableExtensions
title One Crew — Review Engine
pushd "%~dp0"
python review_engine.py --list
echo.
echo Example:  python review_engine.py "your claim here" --category bridge_claim --by your-station
echo.
set /p CLAIM=Claim to review (or paste later):
if "%CLAIM%"=="" goto done
python review_engine.py "%CLAIM%"
:done
popd
pause
