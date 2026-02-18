@echo off
echo Creating virtual environment with Python 3.13...
py -3.13 -m venv venv313

echo Installing pygame-ce...
venv313\Scripts\python.exe -m pip install --upgrade pip
venv313\Scripts\python.exe -m pip install pygame-ce

echo Done! Run the game with: venv313\Scripts\python.exe -m src.main
pause
