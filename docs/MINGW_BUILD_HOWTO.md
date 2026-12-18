# SageMath 11.0.rc0 MinGW-w64 构建手册（可移植，Round 428）

本手册记录了在这台机器上完成 SageMath 11.0.rc0 四个 MinGW CPython 版本（3.12/3.13/3.14/3.15）从零编译、打包、验证的全部步骤与坑。按本手册，可以在**另一台 Windows 电脑**上复现整套构建。

## 0. 目录约定

以下路径中的 `<ROOT>` 指仓库工作区（本机为 `D:\Users\liyi\Documents\deepseek-harness\sagemath`）。

```
<ROOT>/mingw/
  msys64/                 MSYS2 UCRT64 环境（ucrt64 包、usr/bin 工具）
  prefix/                 cp314 的 Sage 前缀：Sage 本体、GAP/Maxima/PARI/Singular/FLINT、全部库与 DLL
  src/sage-11.0.rc0/      Sage 源码树 + upstream/ 全部 sdist tarball
  py312m/ py313m/ py315m/ 三个 MinGW CPython 环境（bin/include/lib）
  py312m_build/ 等        各版本 Sage Cython 扩展 (.pyd) 输出
  deps_src/               解压的依赖源码（含本手册中的手工 patch）
  cpython315_src/         3.15 源码 + MSYS2 配方 patches/ + 构建脚本
  dist/                   最终交付物（wheels、runtime zip、docs）
  runtime_bundle/         mega wheel 的 sage/_runtime 内容
  build_ext_mingw_ver.py  Sage pyd 构建器
  assemble_mega.py        mega wheel 组装器
  build_full_312.ps1 / 313 / 315   依赖批量构建脚本
  t_final_test.py / t_deps_test.py  验证脚本
  audit_wheels.py         PE 纯净性审计
```

## 1. 工具链（MSYS2 UCRT64）

新电脑可安装 MSYS2 后 `pacman -S` 以下包（本机已装齐，位于 `mingw/msys64/ucrt64`）：

```bash
pacman -S mingw-w64-ucrt-x86_64-{gcc,gcc-fortran,make,pkgconf,cmake,ninja,openblas,zeromq,libsodium,glib2,freetype,harfbuzz,raqm,fribidi,libpng,libjpeg-turbo,libtiff,libwebp,openjpeg2,libimagequant,lcms2,zstd,libdeflate,libjbig,liblerc,mpfr,mpc,gmp,libffi,openssl,zlib,sqlite3,readline,tk,python,qhull,flint,ntl,gsl,ecm}
pacman -S msys/{autoconf,autoconf-archive,automake,libtool,tar,patch,grep,sed,diffutils}
```

`mingw/prefix` 是 **cp314 的完整 Sage 前缀**（先按旧流程构建 Sage 11.0.rc0 本体，产物含 libpari/libSingular/libflint/GAP/Maxima/gfan 等；该流程不在本手册范围）。它是四个 wheel 共享的运行时与头文件来源。

## 2. MinGW CPython 3.12 / 3.13（MSYS2 包）

从 MSYS2 镜像下载并解压（`bsdtar -xf <pkg> -C <dir> --strip-components=1`，得到 bin/include/lib/share）：

- `mingw-w64-ucrt-x86_64-python-3.12.12-1-any.pkg.tar.zst`
- `mingw-w64-ucrt-x86_64-python-3.13.11-4-any.pkg.tar.zst`

然后把运行所需的 DLL 补进 `bin/`（本机 py312m/py313m 的 bin 里已有）：`libssl-3-x64.dll libcrypto-3-x64.dll zlib1.dll libffi-8.dll libexpat-1.dll libsqlite3-0.dll libbz2-1.dll liblzma-5.dll libmpdec-4.dll libz-1.dll libgcc_s_seh-1.dll libwinpthread-1.dll tcl86.dll tk86.dll libreadline8.dll`。

再用 `prefix/bin/python3.exe -m pip install --only-binary=:all: --target <env>/lib/python3.X/site-packages Cython==3.3.2 meson meson-python pkgconfig packaging pip setuptools wheel`（并复制 `pybind11`、`pythran`、`scikit_build_core`、`pycparser` 纯 Python 目录）完成 pip/构建工具引导。

## 3. 自建 MinGW CPython 3.15.3

```bash
tar -xf Python-3.15.3.tar.xz; cp -r Python-3.15.3 py315_work; cp -r Python-3.15.3 py315_clean
cd py315_work && patch -p1 < ../patches/*.patch   # MSYS2 mingw-w64-python 的 108 个补丁（93 个自动成功）
```

15 个补丁失败，需手工处理（本机已改好的文件在 `py315_work`，可直接打包复用）：

- `Python/dynload_win.c`：采用 `DLL_PREFIX`/`DLL_NAME_FORMAT`（libpython 前缀）；`_Py_CheckPython3*` 调用包在 `#if defined(Py_ENABLE_SHARED) && defined(_MSC_VER)` 内。
- `Include/pylifecycle.h`：删除 `#ifdef MS_WINDOWS int _Py_CheckPython3(void); #endif`。
- `Lib/sysconfig/__init__.py`：`get_platform()` 开头加 `if os.name=='nt' and getattr(sys,'_is_mingw',False): return 'mingw_x86_64_ucrt_gnu'`（按 arch/ucrt/clang 拼出）。
- `Modules/_ssl.c`：删除重复的 `set_eof_error` 定义（patch 0106 与 3.15 上游重复）。
- `PC/python_exe.rc / pythonw_exe.rc`：图标路径 `icons/`（正斜杠）。
- `Makefile.pre.in`：补 `python_exe.o / pythonw_exe.o / python_nt.o / python3dll_nt.o / venvlauncher.o / venvwlauncher.o` 规则与 `$(BUILDPYTHONW)` 目标；`$(BUILDPYTHON)` 链接加 `python_exe.o` 与 `-municode`；`LIBS= @LIBS@ -lntdll -lws2_32 -lwsock32`。
- 编译期：`PC/errmap.h` 拷贝到 build 目录；`Modules/_remote_debugging` 链接加 `-lntdll`；`Modules/select`、`Modules/_socket` 链接加 `-lws2_32 -lwsock32`。

构建（脚本 `cpython315_src/build315c.sh`，MSYS bash）：

```bash
export MSYSTEM=UCRT64 MSYSTEM_CHOST=x86_64-w64-mingw32 MSYSTEM_PREFIX=/ucrt64
autoreconf -vfi && mkdir build-315 && cd build-315
PKG_CONFIG_PATH=<openssl3_pc>:/ucrt64/lib/pkgconfig ../configure --prefix=/d/.../mingw/py315m \
  --enable-shared --with-system-expat --with-system-libmpdec --without-ensurepip \
  --enable-loadable-sqlite-extensions --with-tzpath=/ucrt64/share/zoneinfo --disable-test-modules
make -j8 && make install
```

注意：`MSYSTEM_CHOST` 必须设置，否则 configure 把主机识别成 cygwin；`PC/errmap.h` 要提前拷进 build 目录；OpenSSL 用自解压的 3.6.5（`mingw/openssl3`，pkg-config 文件在 `mingw/openssl3_pc/openssl.pc`）。

## 4. Sage Cython 扩展（四个 Python 版本各自的 .pyd）

```bash
prefix/bin/python3.exe build_ext_mingw_ver.py <VER> py<VER>m_build py<VER>m cp<VER>-mingw_x86_64_ucrt_gnu
# 例：VER=312/313/315；支持增量（已存在的 .pyd 自动跳过）；BUILD_JOBS 环境变量控制并行数
# 单个重编：... <single_target>，例如 src/sage/symbolic/expression.cp314-mingw_x86_64_ucrt_gnu.pyd
```

随后把 `py<VER>m_build/src/sage/` 合并进 `<env>/lib/python3.X/site-packages/sage/`，并编译引导模块：

```bash
gcc -shared -O2 -I py<VER>m/include/python3.X _bootstrap.c -L py<VER>m/lib -lpython3.X \
  -o py<VER>m/lib/python3.X/site-packages/sage/_bootstrap.cp<VER>-mingw_x86_64_ucrt_gnu.pyd
```

## 5. 依赖构建（build_full_312.ps1 / 313 / 315 为同一模板，只换 Python）

通用环境：`PATH = <env>/bin;prefix/bin;ucrt64/bin;usr/bin;System32`；`CC=gcc CXX=g++ FC=gfortran`；`PKG_CONFIG_PATH` 用 **`:`** 分隔（Windows 上不要用 `;`）；`PIP_BREAK_SYSTEM_PACKAGES=1`；全部 `pip install --no-build-isolation --no-deps`。

| 包 | 特殊处理 |
|---|---|
| cffi 2.0.0 | `src/c/misc_win32.h` 三处原子操作改用 GCC `__atomic_exchange_n`（`#if defined(__MINGW32__)` 分支），否则 `_InterlockedExchangePointer/8` 报错 |
| psutil 7.2.2 | ① `psutil/arch/windows/init.h` 的 `psutil_init_loadavg_counter()`/`psutil_get_loadavg()` 补上 `(PyObject*, PyObject*)` 原型（GCC 16 默认 C23）；② `setup.py` libraries 加 `iphlpapi`；③ 编译 `CFLAGS=-O2 -fcommon`（ntextapi.h 的 tentative 定义） |
| pillow 13.0.0 | 设 `ZLIB_ROOT/JPEG_ROOT/TIFF_ROOT/FREETYPE_ROOT/LCMS_ROOT/WEBP_ROOT/HARFBUZZ_ROOT=<ucrt64>` |
| pyzmq 27.1.0 | `-C cmake.define.PYZMQ_NO_BUNDLE=ON`（用 pkg-config 的 libzmq，勿设 ZMQ_PREFIX） |
| matplotlib 3.10.9 | `-C setup-args=-Dsystem-freetype=true -C setup-args=-Dsystem-qhull=true` |
| scipy 1.17.1 | `-C setup-args=-Dblas=openblas -C setup-args=-Dlapack=openblas`；需要 Cython>=3.3、pythran、pybind11、gfortran、ninja；metadata 阶段会跑完整 configure+部分编译，很慢属正常 |
| debugpy | 直接装 upstream 的 `debugpy-1.8.20-py2.py3-none-any.whl`（纯 Python） |
| cypari2 2.2.9 | `-C setup-args=-Dpari_prefix=<prefix>`；**必须**把 `cypari2/convert.pyx` 的 `PyInt_FromGEN` 换成十进制字符串转换（MinGW 下 `PyLong_FromINT` 恒返回 0，导致 `int(Gen)` 全为 0、`prec=0` 崩溃）。修改后：`g=gtoi(g); s=GENtostr(g); ...; return int(s)`（`pari_free`/`reset_avma` 收尾） |
| fpylll 0.6.4 | `setup.cfg` 加 `[build_ext] compiler=mingw32`；fplll/gmp/mpfr/mpc 头与 `.dll.a` 复制到 env include/lib；`CFLAGS=-D_USE_MATH_DEFINES`；Python 3.15 上若报 "pruner.cpp already exists"，删掉源码树里残留的 `*.cpp`/`build/` 再编 |
| pplpy/primecountpy/cvxopt | 常规（cvxopt `compiler=mingw32`） |
| markupsafe/kiwisolver/fonttools/tornado/argon2-cffi-bindings | 常规 |

## 6. mega wheel 组装

```powershell
$env:MEGA_BUILD="<env>\lib\python3.X\site-packages\sage"
$env:MEGA_SITE ="<env>\lib\python3.X\site-packages"
$env:MEGA_TAG  ="cp<VER>-cp<VER>-mingw_x86_64_ucrt_gnu"
prefix\bin\python3.exe assemble_mega.py <VER> dist\sagemath-11.0rc0-cp<VER>-cp<VER>-mingw_x86_64_ucrt_gnu.whl
```

`assemble_mega.py` 把 `runtime_bundle/` 打进 `sage/_runtime`、把 SITE 里的依赖打进 wheel 顶层、把 BUILD 里的 pyds 打进 `sage/`。

## 7. 运行时 DLL（`runtime_bundle/bin`）

规则：先整份同步 `prefix/bin`（Sage 原生库：libpari/libSingular/libflint/GAP/Maxima/gfan/Singular/ECL 等），再补 ucrt64 的新依赖 DLL：`libopenblas libgfortran-5 libquadmath-0 libgomp-1 libstdc++-6 libgcc_s_seh-1 libwinpthread-1 libzmq libsodium-26 libmpfr-6 libmpc-3 libfreetype-6 libharfbuzz-0 libraqm-0 libfribidi-0 libgraphite2 libglib-2.0-0 libgobject-2.0-0 libgmodule-2.0-0 libgio-2.0-0 libpcre2-8-0 libiconv-2 libintl-8 libpng16-16 libjpeg-8 libtiff-6 libwebp-7 libwebpdecoder-3 libwebpdemux-2 libwebpmux-3 libopenjp2-7 libimagequant liblcms2-2 libzstd libdeflate libLerc libjbig-0 libsharpyuv-0 libbrotlicommon libbrotlidec`。

注意 Python 3.8+ 不再用 PATH 搜索扩展依赖：wheel 的 `_bootstrap` 会把 `sage/_runtime/bin` 加入 DLL 搜索路径，所以上述 DLL 必须都在 runtime_bundle 里（漏一个就会出现 `ImportError: DLL load failed`）。

## 8. 验证

```bat
:: 全新 runtime + pip 安装 wheel + 干净 PATH + cmd
python3.12 -u t_final_test.py      :: Sage 全项（GAP/gfan/fpylll/ppl/cvxopt/factor/solve/Maxima）
python3.12 -u t_deps_test.py       :: scipy/matplotlib/PIL/zmq/psutil/... 全部导入
prefix\bin\python3.exe audit_wheels.py <wheel>   :: 0 Cygwin/MSYS2 导入
```

## 9. 常见坑

- `PKG_CONFIG_PATH` 分隔符是 `:`（Windows 下 PowerShell 环境变量也一样）。
- `PATH` 顺序：`prefix/bin` 必须在 `ucrt64/bin` 之前（cypari2 用 prefix 的 PARI 2.17，否则与系统 2.19 冲突）。
- GCC 16 默认 C23：老代码里 `f()` 原型等于 `(void)`，会与定义冲突（psutil/cffi 按上面 patch）。
- 长时间后台任务可能被会话重置打断：所有构建脚本都支持断点续跑（wheel 组装 / pyd 构建增量 / 依赖脚本按 import 跳过）。

