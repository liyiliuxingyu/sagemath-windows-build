# 各 Python 版本（3.7 - 3.15）的 wheel 可行性

需求：为 CPython 3.7 到 3.15 所有版本制作 wheel。除 3.12 外均不可行，原因如下。

| Python | 状态 | 原因 |
|---|---|---|
| 3.7、3.8 | 不可行 | SageMath 10.10 要求 Python >= 3.12（`pyproject.toml: requires-python = ">=3.12, <3.15"`），这两个版本已 EOL，无法运行 Sage 10.10 代码。 |
| 3.9、3.10、3.11 | 不可行 | 同上，Sage 10.10 不支持 <3.12；要生成 wheel 必须把 Sage 反向移植到旧 Python，改标签的 wheel 会因 cp312 ABI 在导入时失败。 |
| 3.12 | **已提供** | 官方支持范围内；本原生 Windows 移植即 CPython 3.12（cp312），wheel：`sagemath-10.10-cp312-cp312-win_amd64.whl`。 |
| 3.13 | **已提供** | 用 CPython 3.13.17 构建：566 个 Sage 扩展模块 + 按 ABI 的依赖（numpy/scipy/gmpy2/cysignals/memory_allocator 用 Windows wheel，cypari2 源码构建）；wheel `sagemath-10.10-cp313-cp313-win_amd64.whl`（1649.9 MB），已在干净 venv 验证。 |
| 3.14 | **已提供** | 用 CPython 3.14.11 构建：依赖与构建流程同 3.13；wheel `sagemath-10.10-cp314-cp314-win_amd64.whl`（1618.6 MB），已在干净 venv 验证。 |
| 3.15 | 不支持 | SageMath 10.10 的元数据排除 3.15（`<3.15`），且无兼容依赖集。 |

## 为什么不能改标签复用 cp312 wheel

Windows 扩展模块（`.pyd`）带 CPython ABI 标签，wheel 文件名与 `WHEEL`
元数据必须与解释器匹配（`cp312-cp312-win_amd64`）。把该 wheel 装进 Python 3.13
会被 pip 拒绝，或编译模块加载失败。

## 当前可用产物

- GitHub Release **wheel-multiabi-2026-12-10**：
  `sagemath-10.10-cp312-cp312-win_amd64.whl`（CPython 3.12）、
  `sagemath-10.10-cp313-cp313-win_amd64.whl`（CPython 3.13）、
  `sagemath-10.10-cp314-cp314-win_amd64.whl`（CPython 3.14）；
  每个都是自包含 wheel（Python 依赖、运行时 DLL、share 数据、完整 GAP
  运行时及可选包集合）。
- 验证：干净 venv、精简 PATH、`pip install --no-deps` 后 `from sage.all import *`、
  因式分解、矩阵、群、GAP 包、PARI、numpy/scipy 全部通过（3.12/3.13/3.14）。
- **完整版**（含 Cremona 数据库与全部内置依赖/构建包）以分卷 7z 发布：`sagemath-10.10-cp312-full.7z.001/.002`、`...cp313-full...`、`...cp314-full...`；用 7-Zip 解压后 pip 安装其中的 .whl。cp313/cp314 完整版已验证（含 Cremona 数据库）。
- Linux/macOS：建议使用官方 SageMath 下载或 conda 包。
