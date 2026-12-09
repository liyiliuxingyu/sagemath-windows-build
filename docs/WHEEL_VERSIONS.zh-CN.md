# 各 Python 版本（3.7 - 3.15）的 wheel 可行性

需求：为 CPython 3.7 到 3.15 所有版本制作 wheel。除 3.12 外均不可行，原因如下。

| Python | 状态 | 原因 |
|---|---|---|
| 3.7、3.8 | 不可行 | SageMath 10.10 要求 Python >= 3.12（`pyproject.toml: requires-python = ">=3.12, <3.15"`），这两个版本已 EOL，无法运行 Sage 10.10 代码。 |
| 3.9、3.10、3.11 | 不可行 | 同上，Sage 10.10 不支持 <3.12；要生成 wheel 必须把 Sage 反向移植到旧 Python，改标签的 wheel 会因 cp312 ABI 在导入时失败。 |
| 3.12 | **已提供** | 官方支持范围内；本原生 Windows 移植即 CPython 3.12（cp312），wheel：`sagemath-10.10-cp312-cp312-win_amd64.whl`。 |
| 3.13 | 需完整重建后才可能 | 上游 Sage 10.10 支持 <3.15，但 cp312 wheel 不能复用；cp313 wheel 需要 CPython 3.13 x64，并重新编译全部 566 个 Sage 扩展模块及所有二进制依赖（numpy、scipy、cypari2、cysignals、gmpy2、memory_allocator、pplpy、fpylll 等）为 cp313；这些依赖大多没有 Windows cp313 wheel，需要针对 Windows 库（GMP/MPFR/FLINT/NTL/PARI/Singular…）自行编译。估计需数周，尚未完成。 |
| 3.14 | 需完整重建后才可能 | 同 3.13（上游支持范围含 3.14，但本移植及大多数 Windows 二进制依赖都没有 cp314 构建）。 |
| 3.15 | 不支持 | SageMath 10.10 的元数据排除 3.15（`<3.15`），且无兼容依赖集。 |

## 为什么不能改标签复用 cp312 wheel

Windows 扩展模块（`.pyd`）带 CPython ABI 标签，wheel 文件名与 `WHEEL`
元数据必须与解释器匹配（`cp312-cp312-win_amd64`）。把该 wheel 装进 Python 3.13
会被 pip 拒绝，或编译模块加载失败。

## 当前可用产物

- CPython 3.12 / Windows x64：自包含 wheel（SageMath 10.10，含 GAP 运行时及
  全部可选包集合），已在干净 venv 中通过 `pip install` 与功能验证。
- Linux/macOS：建议使用官方 SageMath 下载或 conda 包。
- 若必须提供 Windows 3.13/3.14 wheel，需要专项数周的原生构建（每个版本
  重新构建全部依赖），本仓库脚本可作为起点。
