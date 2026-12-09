# T94 - 多 ABI wheel（CPython 3.12 / 3.13 / 3.14）- 进行中

日期：2026-12-10。

## 目标
为原生 Windows SageMath 10.10 构建 CPython 3.12、3.13、3.14 三个版本的
wheel，每个版本使用对应版本的 Python 工具链和 Python 扩展依赖。

## 进展
### T100 - Python 工具链（完成）
- CPython **3.13.17** 安装于 `D:\sn\py313`（含 python313.lib 与头文件），pip 26.2.2；
- CPython **3.14.11** 安装于 `D:\sn\py314`（含 python314.lib 与头文件），pip 26.3；
- MSVC 19.29 / clang-cl 工具链与现有移植共用。

### T101 - Python 侧依赖（3.13/3.14 已完成）
已安装到 `D:\sn\venv313` / `D:\sn\venv314`：
- numpy 2.5.5、scipy 1.18.1、gmpy2 2.3.2（Windows wheel）；
- cysignals 1.13.1、memory_allocator 0.2.1（Windows wheel）；
- conway-polynomials 0.10、primecountpy 0.2.1（Windows wheel）；
- sympy、mpmath、networkx、six、jinja2、cython 3.3.2、meson 1.12.1、
  meson-python 0.22.1、pkgconfig 1.6.0、setuptools、wheel、ipython 等；
- **cypari2 2.2.9** 从源码为 cp313/cp314 构建，复用 conda 环境 PARI 2.17.3
  （头文件 `.../Library/include/pari`、`pari.lib`）；为 MSVC 打了补丁：
  - 删除 `run_command(cc, '-v')` 与 `args: ['-v']`（cl 不支持 `-v`）；
  - `pari_datadir` 使用组合目录 `D:\sn\pari-share`（`pari.desc` +
    elldata/galdata/seadata）；
  - `-Dpari_prefix=.../Library`。
- `fpylll` / `pplpy` 在 3.13/3.14 无 Windows wheel；已在 cp312 上验证
  `from sage.all import *` **不需要**二者，故核心 wheel 可省略。

### T102 - Sage 扩展模块（进行中）
- `meson setup build/cp313`、`build/cp314` 均成功（516 个目标；C 库复用
  conda 环境的 gmp/mpfr/flint/m4ri/gsl/gdlib/libSingular/ntl/glpk/highs 等）。
- 发现并修复两个 MSVC 兼容问题：
  1. conda `Library/include/pthread_compat.h` 将 `pid_t` 定义为 `__int64`，
     而 CPython 3.13/3.14 的 `pyconfig.h` 定义为 `int`；补丁增加
     `SAGE_PID_T_INT` 开关，并传 `-Dc_args=-DSAGE_PID_T_INT
     -Dcpp_args=-DSAGE_PID_T_INT`；
  2. 配置必须带 `-Db_ndebug=if-release`（meson-python 的可编辑安装会传），
     否则 vendored bliss 的 assert 访问不存在字段导致编译失败。
- cp313 编译进行中（撰写时 `[740/1270]`，无错误）；cp314 已配置，
  将在 cp313 完成后编译。

## 后续步骤
1. 完成 cp313/cp314 编译，修复剩余 MSVC/Python 版本问题；
2. 为每个新 ABI 用 clang-cl 重建 3 个 LinBox 模块（同 cp312 手工流程）并
   复制进安装 stage；
3. 每 ABI `meson install --destdir`，用适配的
   `tools/wheel/build_mega_wheel.py` 打包 wheel（同样内置 GAP 运行时、DLL、
   元数据重定位）；
4. 在干净 venv 中验证（导入、因式分解、矩阵、群、GAP 包）；
5. 发布 GitHub Release，更新 WHEEL_VERSIONS/T93/README。
