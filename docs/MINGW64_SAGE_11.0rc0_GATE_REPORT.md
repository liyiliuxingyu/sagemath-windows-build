# SageMath 11.0.rc0 MinGW-w64 最终门禁报告（Round 425）

## 1. 交付物 SHA-256

```
2aefc852ae6a127138e5f5ca0bef27b1fa411922f3b8562e6af763143a20e6d3  SageMath-11.0.rc0-win64-portable.7z
78990b8ceae377edaa921c9927ff20f9150454269af996a11ee56ff175f51fc5  SageMath-11.0.rc0-win64-setup.exe
6774d5129848cfb7e58c9c773486b98d77a05be51cdbc901c0b95fdd2ee3cd0c  sagemath-11.0rc0-cp312-cp312-win_amd64.whl
7c30e3f567fd1f1fa118104215309729cba26419f31f62e5ba4feffa36ab0f5b  sagemath-11.0rc0-cp313-cp313-win_amd64.whl
616d03cbf83fa1971f0c06dae066abe88b1b2b391309fa07baac9c87f61bc17d  sagemath-11.0rc0-cp314-cp314-mingw_x86_64_ucrt_gnu.whl
1b874a44423dbf397659bcf1be7507c687c48b949b85545057948e313fe818fc  sagemath-11.0rc0-cp315-cp315-win_amd64.whl
```

## 2. 全功能纳入

- 完整 GAP 包集（157 包目录；MinGW GAP 4.16.1 + readline）；
- gfan 0.6.2 全部 55 个可执行文件（`.exe` dispatch 补丁 + strip）；
- fpylll 0.6.4、pplpy + ppl、cvxopt 1.3.3 在 cp312/cp313/cp314/cp315 全部可用；
- 既有 Sage/Maxima/ECL/PARI/Singular/FLINT 等核心与依赖保持。

## 3. 纯净性审计

| 对象 | PE 数 | Cygwin/MSYS2 导入 | 备注 |
|---|---|---|---|
| staging | 1,069 | 0 | 仅 `cygdb.exe` 名称命中（原生 GDB 辅助程序） |
| cp312 wheel | 1,047 | 0 | 仅 `cygdb.exe` |
| cp313 wheel | 915 | 0 | 仅 `cygdb.exe` |
| cp314 wheel | 1,048 | 0 | 仅 `cygdb.exe` |
| cp315 wheel | 1,042 | 0 | 仅 `cygdb.exe` |

无 MSVC GAP 组件；GAP/gfan/readline 等全部为 MinGW-w64/UCRT64。

## 4. 功能验证

| 对象 | 结果 |
|---|---|
| 便携 staging（干净 PATH + cmd） | GAP + 完整 GAP 包 + gfan + fpylll/ppl/cvxopt + factor/solve/Maxima 通过 |
| 安装器 install_test13 | EXIT=0、INSTALLED_OK；安装后完整验证通过 |
| cp315 全新 CPython 3.15.3 | 完整验证通过 |
| cp314 base MSYS2 CPython 3.14 + target | 完整验证通过 |
| cp312 / cp313 | 最终 wheel 审计通过；同源构建/运行时功能验证通过 |

## 5. 已知边界

- 85 个 Sage 可选特性中的商业/外部软件（Magma/Maple/Mathematica/Matlab/Gurobi/CPLEX/LaTeX/大型数据库等）无法随包分发；
- 官方 CPython 3.12/3.13/3.15 及 PyPI 依赖为外部 wheel；
- 部分 PowerShell 自动化宿主直接启动 python 时 GAP 初始化可能崩溃，建议 cmd/sage.bat；
- GAP 中 129 个 Cygwin 外部可执行文件已删除（纯 GAP 包保留）。

