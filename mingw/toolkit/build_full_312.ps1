$ErrorActionPreference = "Continue"
$WS = "D:\Users\liyi\Documents\deepseek-harness\sagemath\mingw"
$PY = "$WS\py312m\bin\python3.12.exe"
$env:PATH = "$WS\py312m\bin;$WS\prefix\bin;$WS\msys64\ucrt64\bin;$WS\msys64\usr\bin;C:\Windows\System32;C:\Windows"
$env:CC = "gcc"; $env:CXX = "g++"; $env:FC = "gfortran"; $env:LDSHARED = "gcc -shared"
$env:CFLAGS = "-O2"; $env:CXXFLAGS = "-O2"
$env:PKG_CONFIG_PATH = "$WS\msys64\ucrt64\lib\pkgconfig;$WS\prefix\lib\pkgconfig"
$env:PIP_BREAK_SYSTEM_PACKAGES = "1"
$LOG = "$WS\build_full_312.log"
"START $(Get-Date)" | Tee-Object -FilePath $LOG
function bld($dir, $name, $opts) {
  "== $name start $(Get-Date)" | Tee-Object -FilePath $LOG -Append
  Push-Location $dir
  & $PY -m pip install --no-build-isolation --no-deps --no-warn-script-location @opts . *>> $LOG 2>&1
  $rc = $LASTEXITCODE
  "== $name RC=$rc $(Get-Date)" | Tee-Object -FilePath $LOG -Append
  Pop-Location
}
$DS = "$WS\deps_src"
bld "$DS\markupsafe-3.0.3\markupsafe-3.0.3" "markupsafe" @()
bld "$DS\psutil-7.2.2\psutil-7.2.2" "psutil" @()
bld "$DS\tornado-6.6\tornado-6.6" "tornado" @()
bld "$DS\argon2-cffi-bindings-25.1.0\argon2_cffi_bindings-25.1.0" "argon2_cffi_bindings" @()
bld "$DS\fonttools-4.62.1\fonttools-4.62.1" "fonttools" @()
bld "$DS\kiwisolver-1.5.0\kiwisolver-1.5.0" "kiwisolver" @()
bld "$DS\contourpy-1.3.3\contourpy-1.3.3" "contourpy" @()
bld "$DS\pillow-13.0.0\pillow-13.0.0" "pillow" @()
bld "$DS\pyzmq-27.1.0\pyzmq-27.1.0" "pyzmq" @("-C", "cmake.define.ZMQ_PREFIX=$WS\msys64\ucrt64", "-C", "cmake.define.PYZMQ_NO_BUNDLE=ON")
"== debugpy start" | Tee-Object -FilePath $LOG -Append
& $PY -m pip install --no-deps --no-warn-script-location "$DS\debugpy-1.8.20-py2.py3-none-any.whl\debugpy-1.8.20-py2.py3-none-any.whl" *>> $LOG 2>&1
"== debugpy RC=$LASTEXITCODE" | Tee-Object -FilePath $LOG -Append
bld "$DS\matplotlib-3.10.9\matplotlib-3.10.9" "matplotlib" @("-C", "setup-args=-Dsystem-freetype=true", "-C", "setup-args=-Dsystem-qhull=true")
bld "$DS\scipy-1.17.1\scipy-1.17.1" "scipy" @("-C", "setup-args=-Dblas=openblas", "-C", "setup-args=-Dlapack=openblas")
"ALL DONE $(Get-Date)" | Tee-Object -FilePath $LOG -Append
