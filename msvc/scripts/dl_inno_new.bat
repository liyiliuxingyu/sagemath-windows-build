@echo off
for %%v in (1.10 1.11 1.12) do (
  curl.exe -sS -L --max-time 120 -o "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\innoextract\innoextract-%%v-windows.zip" "https://gh-proxy.com/https://github.com/dscharrer/innoextract/releases/download/%%v/innoextract-%%v-windows.zip" > nul 2>&1
  echo VERSION=%%v SIZE=%ERRORLEVEL%
)
