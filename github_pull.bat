@echo off
title LUMEN - GitHub Update

cd /d "%~dp0"

echo ================================
echo       LUMEN - GITHUB UPDATE
echo ================================
echo.

git fetch origin

if errorlevel 1 (
    echo ERREUR : Impossible de contacter GitHub.
    pause
    exit /b
)

echo.
echo Mise a jour de assets/ et main.py...
echo.

git restore --source=origin/main --worktree -- assets/ main.py

if errorlevel 1 (
    echo ERREUR : La mise a jour a echoue.
    pause
    exit /b
)

echo.
echo ================================
echo       MISE A JOUR TERMINEE
echo ================================
echo.
pause