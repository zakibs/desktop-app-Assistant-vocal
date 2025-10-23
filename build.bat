@echo off
echo Installation des dependances...
pip install PyInstaller==5.13.0 pandas openpyxl reportlab python-docx PyQt5

echo Construction de l'application...
pyinstaller --onefile --windowed --name "Assis-vacale" vocal_assis.py

echo Termine! L'executable se trouve dans le dossier dist.
pause