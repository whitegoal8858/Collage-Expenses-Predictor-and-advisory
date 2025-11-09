@echo off
echo ============================================
echo College Expense Predictor - Web Interface
echo ============================================
echo.

echo [1/2] Installing Flask web framework...
python -m pip install flask --quiet

echo.
echo [2/2] Starting web server...
echo.
echo ============================================
echo  Web Application Started!
echo  Open your browser and go to:
echo  http://127.0.0.1:5000
echo ============================================
echo.
python app.py

pause
