@echo off
echo ============================================
echo College Expense Predictor - Setup and Run
echo ============================================
echo.

REM Check if Python is available
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found in PATH!
    echo Please install Python from python.org
    pause
    exit /b 1
)

echo [1/3] Checking Python version...
python --version
echo.

echo [2/3] Installing required packages...
echo This may take 1-2 minutes...
python -m pip install --upgrade pip
python -m pip install pandas numpy matplotlib seaborn scikit-learn jupyter
echo.

if %errorlevel% equ 0 (
    echo [SUCCESS] All packages installed successfully!
    echo.
    echo [3/3] Running the expense predictor...
    echo.
    python expense_predictor.py
) else (
    echo [ERROR] Package installation failed!
    echo Try running: python -m pip install -r requirements.txt
    pause
    exit /b 1
)

echo.
echo ============================================
echo Execution completed!
echo ============================================
pause
