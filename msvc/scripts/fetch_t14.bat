@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\conda_fetch.py "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ffmpeg" ffmpeg > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_ffmpeg.log 2>&1
echo FFMPEG=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_ffmpeg.log
python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\conda_fetch.py "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\imagemagick" imagemagick > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_magick.log 2>&1
echo MAGICK=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_magick.log
python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\conda_fetch.py "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\jmol" jmol > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_jmol.log 2>&1
echo JMOL=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_jmol.log
