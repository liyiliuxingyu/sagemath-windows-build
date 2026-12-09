@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
echo ==== docbuild -D (first 10) ====
sage --docbuild -D | findstr /N /R "^" | findstr /B /R "[1-9]:\|[1][0]:\"
echo ==== docbuild en/faq html ====
sage --docbuild en/faq html
echo DOCBUILD_HTML_EXIT=%ERRORLEVEL%
echo ==== verify ====
if exist "D:\sn\sage-10.10\build\cp312\src\doc\html\en\faq\index.html" (echo FAQ_HTML_OK) else (echo FAQ_HTML_MISSING)
