@echo off
title Simulador de Teoría de Juegos
color 0A

echo ========================================
echo   ⚽ TEORÍA DE JUEGOS: EL CLÁSICO PACEÑO
echo ========================================
echo.
echo Iniciando aplicación...
echo.

cd /d "%~dp0"

if exist "venv\Scripts\activate" (
    echo Activando entorno virtual...
    call venv\Scripts\activate
) else (
    echo Creando entorno virtual...
    python -m venv venv
    call venv\Scripts\activate
    echo Instalando dependencias...
    pip install -r requirements.txt
)

echo.
echo 🚀 Abriendo aplicación en el navegador...
echo 📱 http://localhost:8501
echo.
echo Presiona Ctrl+C para detener la aplicación
echo.

python -m streamlit run app.py

pause