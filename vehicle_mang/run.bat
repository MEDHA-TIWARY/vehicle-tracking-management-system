@echo off
REM Activate virtual environment and run Flask app
echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Starting Vehicle Tracking Management System...
echo Application will be available at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

python app.py
pause
