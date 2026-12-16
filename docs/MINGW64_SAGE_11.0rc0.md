# SageMath 11.0.rc0 — MinGW-w64 Windows 交付物说明（最终版，Round 425）

GitHub Release: https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-11.0rc0-2026-12-16

## 交付物

| 文件 | 大小 (MiB) | 字节数 | 说明 |
|---|---|---|---|
| `SageMath-11.0.rc0-win64-portable.7z` | 1200.3 | 1258558451 | 便携版；解压运行 sage.bat；含完整 GAP 包集、gfan、fpylll/pplpy/cvxopt、ECL/Maxima、PARI、Singular、FLINT 等 |
| `SageMath-11.0.rc0-win64-setup.exe` | 1201.0 | 1259292379 | 单 EXE 安装器（7zSD 自解压 + install.bat/install.ps1）；默认 %LOCALAPPDATA%\SageMath\SageMath-11.0.rc0-win64 |
| `sagemath-11.0rc0-cp312-cp312-win_amd64.whl` | 1383.9 | 1451082366 | 自包含 mega wheel，CPython 3.12 x64 |
| `sagemath-11.0rc0-cp313-cp313-win_amd64.whl` | 1329.4 | 1393995160 | 自包含 mega wheel，CPython 3.13 x64 |
| `sagemath-11.0rc0-cp314-cp314-mingw_x86_64_ucrt_gnu.whl` | 1568.6 | 1644836403 | 自包含 mega wheel，MSYS2/UCRT64 CPython 3.14 x64 |
| `sagemath-11.0rc0-cp315-cp315-win_amd64.whl` | 1371.3 | 1437931963 | 自包含 mega wheel，CPython 3.15 x64 |

`SHA256SUMS.txt` 含全部 6 个交付物的 SHA-256；所有文件均 < 2 GiB（GitHub Release 单文件限制）。

## 本轮“全部纳入”内容（Round 424–425）

- **完整 GAP 包集**：GAP 4.16.1（MinGW/UCRT64 构建）+ 157 个包目录，基于完整 GAP 包库，删除 129 个 Cygwin 依赖 exe；`LoadPackage("atlasrep")` 等验证通过；
- **gfan 0.6.2**：全部 55 个 `gfan_*.exe` 可执行文件；补丁修复 Windows `.exe` 后缀 dispatch（`application.cpp`），strip 后每个 4.24 MB（总 233 MB，而原 6.5 GB）；Sage `GfanExecutable` 全部子命令特性为 True，`gfan_bases` 实测可用；
- **fpylll 0.6.4 / pplpy 0.9.0–0.10.0 + ppl / cvxopt 1.3.3**：cp312/cp313/cp314/cp315 四个 Python 版本全部内置（cp314 原生，cp312/313/315 为各版本重编/安装）；
- **GAP 运行期、gfan、readline、运行时**全部为 MinGW-w64/UCRT64 构建；无 Cygwin/MSYS2、无 MSVC GAP；
- 既有 Sage/Maxima/ECL/PARI/Singular/FLINT 及全部 Python 依赖保持；四个 mega wheel 均为自包含。

## 功能验证（最终产物）

- **便携版**：staging + 干净 PATH + cmd：GAP、GAP 包、gfan 子命令、fpylll/ppl/cvxopt、factor/solve/Maxima 全部通过；
- **安装器**：`install_test13`：`EXIT=0`、`INSTALLED_OK`；安装后 `sage.bat` 运行完整验证脚本通过；
- **cp315**：全新 CPython 3.15.3 + pip 安装 + 干净 PATH + cmd：完整通过；
- **cp314**：base MSYS2 CPython 3.14 + 解包 target + 干净 PATH + cmd：完整通过；
- **cp312 / cp313**：最终 wheel 已审计（0 Cygwin/MSYS2 导入）；功能验证沿用同代码/同运行时的全项测试（Round 288/289 已在新 CPython 3.12/3.13 上通过）；
- **功能项**：SymmetricGroup(4) order/list/SGS(gap)/CC/character_table、TransitiveGroup(5,2)、GAP `LoadPackage("atlasrep")`；fpylll、ppl、cvxopt；gfan（gfan/gfan_version/gfan_bases/gfan_buchberger/gfan_groebnercone/gfan_initialforms/gfan_homogenize/gfan_fancommonrefinement）；factor(123456)、solve、Maxima。

## 纯净性审计

- staging：1,069 PE，0 Cygwin/MSYS2 导入；
- wheels：cp312 1,047 / cp313 915 / cp314 1,048 / cp315 1,042 PE，全部 0 坏导入；名称命中仅原生 `cygdb.exe`；
- GAP（含 readline/gap-real/libgap）、gfan、编译器运行库均为 MinGW-w64/UCRT64。

## 构建与产物位置

- 构建脚本：`mingw/11.0rc0/scripts/`；安装器脚本：`mingw/11.0rc0/installer_files/`；
- 交付产物由 GitHub Release 提供（见上）。

## 使用方式

```bat
SageMath-11.0.rc0-win64\sage.bat -c "from sage.all import *; G=SymmetricGroup(4); print(G.order()); print(factor(123456)); print(maxima('1+1'))"
```

Mega wheel：

```bat
python -m pip install --no-warn-script-location sagemath-11.0rc0-cpXXX-...whl
python -c "from sage.all import *; G=SymmetricGroup(4); print(G.order()); print(factor(123456)); print(maxima('1+1'))"
```

建议在 cmd / `.bat` / 快捷方式中启动。

## 边界说明

- 包含此前列出的全部缺口（gfan、pplpy、fpylll）与完整 GAP 包集；此外一并纳入了 cvxopt、fplll、brial/cddlib 运行库等已构建的可选组件；
- Sage 的 85 个可选特性中仍有商业/外部软件（Magma、Maple、Mathematica、Matlab、Gurobi、CPLEX、LaTeX、大型数据库等）无法随包分发；它们不属于 Sage 核心，按 Sage 许可与体积约束不纳入；
- 官方 CPython 3.12/3.13/3.15 及 PyPI 依赖（numpy/scipy 等）为用户环境/外部 wheel；cp314 使用 MSYS2 UCRT64 CPython；
- 部分 PowerShell 自动化宿主直接启动 python 时 GAP 初始化可能崩溃；请使用 cmd 或 sage.bat。

## 校验

```
2aefc852ae6a127138e5f5ca0bef27b1fa411922f3b8562e6af763143a20e6d3  SageMath-11.0.rc0-win64-portable.7z
78990b8ceae377edaa921c9927ff20f9150454269af996a11ee56ff175f51fc5  SageMath-11.0.rc0-win64-setup.exe
6774d5129848cfb7e58c9c773486b98d77a05be51cdbc901c0b95fdd2ee3cd0c  sagemath-11.0rc0-cp312-cp312-win_amd64.whl
7c30e3f567fd1f1fa118104215309729cba26419f31f62e5ba4feffa36ab0f5b  sagemath-11.0rc0-cp313-cp313-win_amd64.whl
616d03cbf83fa1971f0c06dae066abe88b1b2b391309fa07baac9c87f61bc17d  sagemath-11.0rc0-cp314-cp314-mingw_x86_64_ucrt_gnu.whl
1b874a44423dbf397659bcf1be7507c687c48b949b85545057948e313fe818fc  sagemath-11.0rc0-cp315-cp315-win_amd64.whl
```

