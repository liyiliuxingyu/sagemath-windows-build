@echo off
setlocal
cd /d "%~dp0"

set "QEMU=win64-qemu\qemu-system-x86_64.exe"
set "DISK=sage-11.0rc0.qcow2"

if not exist "%QEMU%" (
  echo [ERROR] "%QEMU%" not found. Please extract the whole 7z archive first.
  pause
  exit /b 1
)
if not exist "%DISK%" (
  echo [ERROR] "%DISK%" not found. Please extract the whole 7z archive first.
  pause
  exit /b 1
)

if "%SAGE_QEMU_MEM%"=="" set "SAGE_QEMU_MEM=2048"
if "%SAGE_QEMU_SMP%"=="" set "SAGE_QEMU_SMP=4"

echo ================================================================
echo   SageMath 11.0rc0 (GitHub MinGW release, full content) - QEMU VM
echo ================================================================
echo  Booting Ubuntu + Wine + Sage... wait about 3-6 minutes.
echo  You will get a 'sage:' prompt when it is ready.
echo  To quit: type  exit  , then  sudo poweroff   (or close this window).
echo  More RAM: set SAGE_QEMU_MEM=4096 before running this file.
echo  NOTE: keep '-cpu max' below - FLINT needs AVX2 instruction set.
echo ================================================================
echo.
"%QEMU%" -cpu max -accel tcg,thread=multi -smp %SAGE_QEMU_SMP% -m %SAGE_QEMU_MEM% -drive "if=virtio,format=qcow2,file=%DISK%" -nic user,model=virtio-net-pci -display none -serial stdio -monitor none -L "win64-qemu\share" -name sage-qemu

echo.
echo QEMU exited.
pause
