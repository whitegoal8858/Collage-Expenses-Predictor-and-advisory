@echo off
echo ============================================================
echo  Running College Expense Predictor...
echo ============================================================
echo.

python expense_predictor.py

if %errorlevel% neq 0 (
    echo.
    echo ERROR: Script execution failed
    echo.
    echo Common issues:
    echo 1. Packages not installed - run: pip install -r requirements.txt
    echo 2. Python not in PATH - reinstall Python with "Add to PATH" option
    echo 3. Wrong directory - make sure you're in the correct folder
    echo.
    pause
    exit /b 1
)

echo.
echo ============================================================
echo  Analysis Complete!
echo ============================================================
echo.
echo Generated files:
echo   - expense_analysis_dashboard.png
echo   - model_performance.png
echo   - expense_report.txt
echo.
echo Check the current folder for output files!
echo.

pause
