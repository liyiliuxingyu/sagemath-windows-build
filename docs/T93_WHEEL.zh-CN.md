# T93 - Windows 自包含 wheel（pip 安装后即可使用 SageMath）

日期：2026-12-09。

## 发布资产

- GitHub Release：https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/wheel-2026-12-09
- `sagemath-10.10-cp312-cp312-win_amd64.whl`（1857.3 MiB）——单文件、可直接 pip
  安装，含完整 GAP 包集合；SHA-256
  `ab548c3b81d3cbc46a92eb451ad082c44fddad796946a94413dae1086d8f0f0c`
- `sagemath-10.10-fullgap.7z.001`（1500.0 MiB）+ `.002`（763.9 MiB）——完整
  wheel（含 Cremona 数据库）；用 7-Zip 解压后
  `pip install sagemath-10.10-cp312-cp312-win_amd64.whl`；SHA-256
  `34ea83afe7d051918f87f02cd1595b0237fe84f3333755c1f1454384f45b1b45` /
  `559a04eabdbed9471833b51daa4b497bb14198614618279b9750eb4a8bc21e9f`

- 最终验证（干净 venv、精简 PATH）：完整 wheel 功能测试通过（Sage 10.10、
  因式分解/多项式/矩阵/群/稀疏有理矩阵）；GAP 4.16.1，GAPDoc/SmallGrp/guava
  可加载；`sage --version` -> `10.10`，`sage -c "print(factor(123456))"` ->
  `2^6 * 3 * 643`。
- 精简 wheel 解压树验证：导入 127.6 秒，功能检查全部通过，GAPDoc/SmallGrp/guava
  返回 true。
## 构建方法
1. 用 `meson install -C build/cp312 --no-rebuild --skip-subprojects
   --destdir D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\wheel-stage` 生成 Sage 安装树；手工构建的三个 LinBox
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
- 需要本移植的 stage 目录（`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\wheel-stage`）和 `sage-dev` 环境。

## 完整 GAP 运行时（2026-12-09 更新）

Release 中发布两种 wheel：

1. `sagemath-10.10-cp312-cp312-win_amd64.whl`（1.86 GB）——单文件、可直接 pip 安装，
   包含 **完整 GAP 4.16.1 运行时及可选包集合**（`runtime/gap/pkg`，54618 个文件）。
   为保证 GitHub 2 GB 资产限制，省略了可选 Cremona 椭圆曲线数据库和少数仅构建用包
   （cmake、imageio_ffmpeg、PySide6、database_knotinfo）。
2. `sagemath-10.10-fullgap.7z.001` + `.002`——完整 wheel（2264 MiB，含 Cremona
   数据库）；用 7-Zip 解压后 `pip install sagemath-10.10-cp312-cp312-win_amd64.whl`。

GAP 包检查（干净 venv、原生 Windows）：
- `LoadPackage("GAPDoc")` -> true
- `LoadPackage("SmallGrp")` -> true
- `LoadPackage("guava")` -> true
- `atlasrep`、`hap`、`io` 因加载 Cygwin 编译的内核模块（`orb.so` 等）失败；
  这是原生 Windows 的既有平台限制，纯 GAP 包均可加载。

注意：由于部分 GAP 包文件名含逗号，pip 安装时会打印 `RECORD line has more than three
elements` 警告；仅是提示，安装完成且 SageMath 功能正常。

CPython 3.7-3.11、3.13-3.15 的 wheel：见 `WHEEL_VERSIONS.zh-CN.md`——本移植仅支持
并构建 CPython 3.12。
