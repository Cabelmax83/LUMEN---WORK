
@echo off
setlocal
title LUMEN - GitHub Update

cd /d "%~dp0"

echo ========================================
echo          LUMEN - GITHUB UPDATE
echo ========================================
echo.

:: Vérifier que Git est initialise
if not exist ".git" (
    echo ERREUR : Ce dossier n'est pas un depot Git.
    pause
    exit /b 1
)

:: Ajouter tous les fichiers suivis et non ignores
echo [1/4] Ajout des fichiers...

git add -A

if errorlevel 1 (
    echo ERREUR lors de l'ajout des fichiers.
    pause
    exit /b 1
)

:: Verifier les modifications
git diff --cached --quiet

if not errorlevel 1 (
    echo Aucun changement a enregistrer.
) else (
    echo [2/4] Creation du commit...
    git commit -m "Update LUMEN project"

    if errorlevel 1 (
        echo ERREUR lors du commit.
        pause
        exit /b 1
    )
)

:: Recuperer les changements distants
echo.
echo [3/4] Synchronisation avec GitHub...

git pull --rebase origin main

if errorlevel 1 (
    echo.
    echo ERREUR : Conflit ou probleme de synchronisation.
    echo Consulte les messages ci-dessus.
    pause
    exit /b 1
)

:: Envoyer sur GitHub
echo.
echo [4/4] Envoi sur GitHub...

git push origin main

if errorlevel 1 (
    echo ERREUR lors du push.
    pause
    exit /b 1
)

echo.
echo ========================================
echo       MISE A JOUR TERMINEE !
echo ========================================
pause
