@echo off
set "TLDIR=D:\sn\winports\texlive-install"
set "TLEXE=%TLDIR%\install-tl-windows.exe"
if not exist "%TLDIR%" mkdir "%TLDIR%"
cd /d "%TLDIR%"
if not exist "%TLEXE%" curl.exe -L --retry 3 --max-time 1800 -o "%TLEXE%" "https://mirrors.aliyun.com/CTAN/systems/texlive/tlnet/install-tl-windows.exe" > download.log 2>&1
echo DL_RC=%ERRORLEVEL% >> download.log
if not exist "%TLEXE%" goto :done
> texlive.profile (
echo selected_scheme scheme-basic
echo TEXDIR D:/sn/winports/texlive
echo TEXMFLOCAL D:/sn/winports/texlive/texmflocal
echo TEXMFSYSVAR D:/sn/winports/texlive/texmf-var
echo TEXMFSYSCONFIG D:/sn/winports/texlive/texmf-config
echo TEXMFVAR %%USERPROFILE%%/.texlive/texmf-var
echo TEXMFCONFIG %%USERPROFILE%%/.texlive/texmf-config
echo TEXMFHOME %%USERPROFILE%%/texmf
echo binary_windows 1
echo collection-latex 1
echo collection-latexrecommended 1
echo collection-latexextra 1
echo collection-langjapanese 1
echo collection-langchinese 1
echo collection-xetex 1
echo collection-luatex 1
echo collection-fontsrecommended 1
echo tlpdbopt_install_docfiles 0
echo tlpdbopt_install_srcfiles 0
echo tlpdbopt_autobackup 0
echo tlpdbopt_install_docfiles 0
)
"%TLEXE%" -no-gui -profile="%TLDIR%\texlive.profile" -repository https://mirrors.aliyun.com/CTAN/systems/texlive/tlnet > install.log 2>&1
echo INSTALL_RC=%ERRORLEVEL% >> install.log
:done
