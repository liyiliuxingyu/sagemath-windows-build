$ErrorActionPreference = "Continue"
$WS = "D:\Users\liyi\Documents\deepseek-harness\sagemath\mingw"
$PY = "$WS\py313m\bin\python3.13.exe"
$env:PATH = "$WS\py313m\bin;$WS\prefix\bin;$WS\msys64\ucrt64\bin;$WS\msys64\usr\bin;C:\Windows\System32;C:\Windows"
$env:CC = "gcc"; $env:CXX = "g++"; $env:FC = "gfortran"; $env:LDSHARED = "gcc -shared"
$env:CFLAGS = "-O2"; $env:CXXFLAGS = "-O2"
$env:PKG_CONFIG_PATH = "$WS\msys64\ucrt64\lib\pkgconfig:$WS\prefix\lib\pkgconfig"
$env:PIP_BREAK_SYSTEM_PACKAGES = "1"
$LOG = "$WS\build_full_313.log"
"START $(Get-Date)" | Tee-Object -FilePath $LOG
function have($imp) { & $PY -c "import $imp" 2>$null; return ($LASTEXITCODE -eq 0) }
function bld($dir, $name, $opts) {
  if (have $name) { "== $name SKIP (installed)" | Tee-Object -FilePath $LOG -Append; return }
  "== $name start $(Get-Date)" | Tee-Object -FilePath $LOG -Append
  Push-Location $dir
  & $PY -m pip install --no-build-isolation --no-deps --no-warn-script-location @opts . *>> $LOG 2>&1
  $rc = $LASTEXITCODE
  "== $name RC=$rc $(Get-Date)" | Tee-Object -FilePath $LOG -Append
  Pop-Location
}
$DS = "$WS\deps_src"
bld "$DS\cffi-2.0.0\cffi-2.0.0" "_cffi_backend" @()
bld "$DS\markupsafe-3.0.3\markupsafe-3.0.3" "markupsafe" @()
$env:CFLAGS = "-O2 -fcommon"
bld "$DS\psutil-7.2.2\psutil-7.2.2" "psutil" @()
$env:CFLAGS = "-O2"
bld "$DS\tornado-6.6\tornado-6.6" "tornado" @()
bld "$DS\argon2-cffi-bindings-25.1.0\argon2_cffi_bindings-25.1.0" "_argon2_cffi_bindings._ffi" @()
bld "$DS\fonttools-4.62.1\fonttools-4.62.1" "fontTools" @()
bld "$DS\kiwisolver-1.5.0\kiwisolver-1.5.0" "kiwisolver" @()
bld "$DS\contourpy-1.3.3\contourpy-1.3.3" "contourpy" @()
$env:ZLIB_ROOT = "$WS\msys64\ucrt64"; $env:JPEG_ROOT = "$WS\msys64\ucrt64"; $env:TIFF_ROOT = "$WS\msys64\ucrt64"; $env:FREETYPE_ROOT = "$WS\msys64\ucrt64"; $env:LCMS_ROOT = "$WS\msys64\ucrt64"; $env:WEBP_ROOT = "$WS\msys64\ucrt64"; $env:HARFBUZZ_ROOT = "$WS\msys64\ucrt64"
bld "$DS\pillow-13.0.0\pillow-13.0.0" "PIL" @()
bld "$DS\pyzmq-27.1.0\pyzmq-27.1.0" "zmq" @("-C", "cmake.define.PYZMQ_NO_BUNDLE=ON")
if (have "debugpy") { "== debugpy SKIP" | Tee-Object -FilePath $LOG -Append } else { & $PY -m pip install --no-deps --no-warn-script-location "$WS\src\sage-11.0.rc0\upstream\debugpy-1.8.20-py2.py3-none-any.whl" *>> $LOG 2>&1; "== debugpy RC=$LASTEXITCODE" | Tee-Object -FilePath $LOG -Append }
bld "$DS\matplotlib-3.10.9\matplotlib-3.10.9" "matplotlib" @("-C", "setup-args=-Dsystem-freetype=true", "-C", "setup-args=-Dsystem-qhull=true")
bld "$DS\scipy-1.17.1\scipy-1.17.1" "scipy" @("-C", "setup-args=-Dblas=openblas", "-C", "setup-args=-Dlapack=openblas")
"ALL DONE $(Get-Date)" | Tee-Object -FilePath $LOG -Append
