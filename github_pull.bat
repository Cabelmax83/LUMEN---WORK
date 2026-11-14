
@echo off
title LUMEN - GitHub Pull

cd /d "%~dp0"

echo ========================================
echo       LUMEN - GITHUB PULL
echo ========================================
echo.

echo Recuperation des modifications GitHub...
git fetch origin

if errorlevel 1 (
    echo ERREUR : Impossible de contacter GitHub.
    pause
    exit /b 1
)

echo.
echo Mise a jour du projet...
echo.

git pull --rebase origin main

if errorlevel 1 (
    echo.
    echo ERREUR : La synchronisation a echoue.
    echo Verifie les eventuels conflits.
    pause
    exit /b 1
)

echo.
echo ========================================
echo       MISE A JOUR TERMINEE !
echo ========================================
pause
