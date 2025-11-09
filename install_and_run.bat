@echo off
echo ============================================================
echo  College Expense Predictor - Installation Script
echo ============================================================
echo.

echo [1/3] Checking Python installation...
python --version
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo.
echo [2/3] Installing required packages...
echo This may take a few minutes...
echo.

pip install pandas numpy matplotlib seaborn scikit-learn jupyter

if %errorlevel% neq 0 (
    echo.
    echo ERROR: Package installation failed
    echo Please check your internet connection and try again
    pause
    exit /b 1
)

echo.
echo ============================================================
echo  Installation Complete!
echo ============================================================
echo.
echo [3/3] Ready to run!
echo.
echo Choose an option:
echo   1. Run Python script (console output)
echo   2. Open Jupyter Notebook (interactive)
echo   3. Exit
echo.

set /p choice="Enter your choice (1, 2, or 3): "

if "%choice%"=="1" (
    echo.
    echo Running expense predictor...
    echo.
    python expense_predictor.py
    pause
) else if "%choice%"=="2" (
    echo.
    echo Opening Jupyter Notebook...
    echo.
    jupyter notebook expense_predictor_notebook.ipynb
) else (
    echo.
    echo Goodbye!
)

pause
