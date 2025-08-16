@echo off

call venv\Scripts\activate.bat
echo Activated venv

:start
python main.py

goto start