@echo off
title Annotation Tool
cd /d "%~dp0"

echo ============================================
echo Starting the annotation tool...
echo.
echo Please keep this window open while annotating.
echo When you are finished, return to this window
echo and press Ctrl+C, then Y, to stop Label Studio.
echo ============================================
echo.

setlocal

REM Get the current working directory
set "CURRENT_DIR=%cd%"

REM Set LABEL_STUDIO_DATA_DIR to <current directory>\label_studio_data
set "LABEL_STUDIO_DATA_DIR=%CURRENT_DIR%\label_studio_data"

REM Run Label Studio
label-studio start

endlocal

@REM  where python >nul 2>nul
@REM  if %ERRORLEVEL% EQU 0 (
@REM      python run.py
@REM      goto end
@REM  )

@REM  where py >nul 2>nul
@REM  if %ERRORLEVEL% EQU 0 (
@REM      py run.py
@REM      goto end
@REM  )

@REM  echo.
@REM  echo ERROR: Python was not found.
@REM  echo Please contact the project coordinator.
@REM  echo.

@REM  :end
@REM  echo.
@REM  echo Annotation tool has stopped.
@REM  pause
