@echo off
setlocal
cd /d "%~dp0"
echo [1/3] Ikon uretiliyor...
python tools\make_icon.py || goto :err
echo [2/3] Hukuki belgeler yaziliyor...
python tools\export_legal_docs.py || goto :err
echo [3/3] Portable exe derleniyor...
python build_portable.py || goto :err
echo.
echo Tamamlandi: dist\UGUR_AI_Portable.exe
pause
exit /b 0
:err
echo.
echo HATA: derleme tamamlanmadi.
pause
exit /b 1
