@echo off
echo ================================
echo Medical Report Analyzer Setup
echo ================================
echo.

echo Installing required Python packages...
pip install -r requirements.txt

echo.
echo Setup complete!
echo.
echo To run the application:
echo 1. Run: python app.py
echo 2. Open your web browser and go to: http://localhost:5000
echo.
echo Press any key to start the application now...
pause > nul

echo Starting the Medical Report Analyzer...
python app.py