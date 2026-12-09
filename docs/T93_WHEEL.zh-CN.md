# T93 - Windows 自包含 wheel（pip 安装后即可使用 SageMath）

日期：2026-12-09。

## 发布

- GitHub Release：https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/wheel-2026-12-09
- 资产：`sagemath-10.10-cp312-cp312-win_amd64.whl`（1590 MiB）
- SHA-256：`75d309695826bf710cd9cf94d9676f832ce5bdc641309623e9ae055ba9e02814`

- 最终验证（干净 venv、精简 PATH）：功能测试全部通过，
  `sage --version` -> `10.10`，`sage -c "print(factor(123456))"` ->
  `2^6 * 3 * 643`。

## 目标
为原生 Windows SageMath 10.10 构建提供一个 `.whl`：在普通 Python 3.12
环境里 `pip install sagemath-10.10-cp312-cp312-win_amd64.whl` 后即可直接
使用（`from sage.all import *`、矩阵、群、微积分等），不依赖原来的
`D:\sn` 目录树。

## 构建方法
1. 用 `meson install -C build/cp312 --no-rebuild --skip-subprojects
   --destdir D:\sn\wheel-stage` 生成 Sage 安装树；手工构建的三个 LinBox
   模块（`matrix_modn_dense_float`、`matrix_modn_dense_double`、
   `matrix_rational_sparse`）需手动复制进 stage（meson 安装数据里没有它们）。
2. `tools/wheel/build_mega_wheel.py` 直接流式写出 wheel，包含：
   - stage 里的 Sage 包树（566 个扩展模块、.py/.pyx 源文件）；
   - `sage-dev` conda 环境 site-packages 的全部依赖包（numpy/scipy/sympy/
     cypari2/cysignals/gmpy2 等）；conda 的 `*.dist-info` 重定位到
     `.data/purelib/`，既让 pip 认为只有一个 dist-info，又保留
     `importlib.metadata` 版本信息（gmpy2 导入时必须）；
   - conda 环境的运行时 DLL（根目录 + `Library/bin`）；
   - 环境 `share/` 数据（Singular gftables、PARI 数据等）；
   - GAP 4.16.1 运行时子集：`lib`、`grp`、`bin`、`etc`、`gac`、
     `gap.ini`、`sysinfo.gap`、`gap.exe`，以及 `winports/gap-msvc` 的原生
     `libgap.dll`/`libgmp-10.dll`/`zlib.dll`；
   - `sage_runtime.py` + `sage_runtime.pth` 启动钩子（在任何 Sage 扩展加载
     前设置 SAGE_LOCAL/SAGE_SHARE/GAP_PREFIX/GAP_RUNTIME_BIN 并注册 DLL
     目录）；
   - `sage` 控制台脚本（`sage.cli:main`）。
3. wheel tag：`cp312-cp312-win_amd64`；大小 **1590 MB**；约 6.5 万个文件。

## 验证（干净 venv、最小 PATH、无 SAGE_* 变量）
用构建 Python 创建 `python -m venv`，PATH 只保留 Windows 系统目录，
清除 SAGE_LOCAL/SAGE_SHARE/PYTHONPATH，然后：

    pip install --no-deps sagemath-10.10-cp312-cp312-win_amd64.whl

结果（全部通过）：
- `from sage.all import *` -> SageMath 10.10；
- `factor(123456)`、`factor(2**64+1)`；
- QQ 上多项式因式分解；
- `matrix(GF(7), ...)` -> Matrix_modn_dense_flint，det/charpoly；
- `sin(pi/3)` -> `1/2*sqrt(3)`；
- `SymmetricGroup(5).order()` -> 120（GAP 运行时可用）；
- `GF(2**8)`；稀疏有理矩阵行列式/秩（LinBox 模块）；
- 符号积分 `integral` -> `1/3*x^3`。

## 使用

    py -3.12 -m venv C:\SageEnv
    C:\SageEnv\Scripts\pip install sagemath-10.10-cp312-cp312-win_amd64.whl
    C:\SageEnv\Scripts\python -c "from sage.all import *; print(factor(2024))"
    C:\SageEnv\Scripts\sage --version

## 限制/说明
- 仅 Windows x64 + CPython 3.12（cp312 ABI）。
- wheel 约 1.6 GB；安装后占用约 6-7 GB，普通磁盘需数分钟（小文件多）。
- wheel 内置 Python 依赖包，建议装进全新 venv（`--no-deps`）；覆盖已有环境
  可能改变包版本。
- 为控制体积（<2 GB）GAP 未包含可选包集合（`pkg/`），GAP 核心库/群功能可用。
- 可选数据库/TeX 接口未打包；此前的平台限制（m4rie gf2e、cysignals.alarm）
  仍然存在。
- conda `*.dist-info` 重定位到 `.data/purelib` 属打包 workaround，pip 可接受，
  但不是标准布局。

## 可复现

- `tools/wheel/build_mega_wheel.py`（构建脚本，路径可配置）；
- `tools/wheel/test_wheel.py`（功能测试）。
- 需要本移植的 stage 目录（`D:\sn\wheel-stage`）和 `sage-dev` 环境。
