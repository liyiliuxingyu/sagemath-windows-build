# T94 - 多 ABI wheel（CPython 3.12 / 3.13 / 3.14）- 已完成

日期：2026-12-10。

## 结果
三个自包含原生 Windows wheel 已发布在 Release
**wheel-multiabi-2026-12-10**：
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/wheel-multiabi-2026-12-10

| wheel | Python | 大小 | SHA-256 |
|---|---|---|---|
| `sagemath-10.10-cp312-cp312-win_amd64.whl` | 3.12（已有 cp312 移植） | 1857 MiB | `ab548c3b81d3cbc46a92eb451ad082c44fddad796946a94413dae1086d8f0f0c` |
| `sagemath-10.10-cp313-cp313-win_amd64.whl` | 3.13.17 | 1649.9 MB | `22d63909f83c87598d057ddf814bd6122f6364cfa8bc513c6613a2672a464973` |
| `sagemath-10.10-cp314-cp314-win_amd64.whl` | 3.14.11 | 1618.6 MB | `e9daa85102c2cf7e8725b5c4240a96b77a95732336de06f1087488c291e865dd` |

每个 wheel 内含 SageMath 10.10、对应 ABI 的 Python 依赖包、运行时 DLL、
share 数据以及完整 GAP 4.16.1 运行时与可选包集合。

## 构建
### Python 工具链
- CPython 3.13.17（`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\py313`）、CPython 3.14.11（`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\py314`），
  官方安装包，含头文件/导入库/pip；
- 构建 venv：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\venv313`、`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\venv314`。

### Python 依赖（每 ABI 独立）
- numpy 2.5.5、scipy 1.18.1、gmpy2 2.3.2（Windows wheel）；
- cysignals 1.13.1、memory_allocator 0.2.1（Windows wheel）；
- conway-polynomials、primecountpy、sympy/mpmath/networkx/six/jinja2/cython/
  meson/meson-python/pkgconfig/ipython 等 pip 安装；
- cypari2 2.2.9 从源码为 cp313/cp314 构建（复用 conda PARI 2.17.3）。
- fpylll / pplpy 无对应 Windows 构建；已验证 `from sage.all import *` 不需要二者。

### Sage 构建
- `meson setup build/cp313`、`build/cp314`（516 个目标），复用 conda C 库；
- 每 ABI 566 个扩展模块；3 个手工 clang-cl LinBox 模块按 ABI 重建
  （共安装 569 个 pyd）。

### 新 ABI 所需修复
1. `pid_t` 冲突：conda `pthread_compat.h` 的 `__int64 pid_t` 与 CPython
   3.13/3.14 `pyconfig.h` 的 `int pid_t` 冲突；增加 `SAGE_PID_T_INT` 开关
   （conda 头文件与 Givaro shim），并传
   `-Dc_args=-DSAGE_PID_T_INT -Dcpp_args=-DSAGE_PID_T_INT`；
2. 必须 `-Db_ndebug=if-release`（meson-python 会传），否则 bliss assert 编译失败；
3. 配置阶段需 `import cypari2` 成功；Python >=3.8 不再用 PATH 找 DLL，故在
   构建 venv 放 `sitecustomize.py` 调 `os.add_dll_directory` 指向 conda env；
4. `pari/paricast.h` 的 `coeff` 宏与 `NTL::coeff` 冲突；
   `src/sage/libs/ntl/ntlwrap_impl.h` 增加 `#undef coeff`；
5. cypari2 2.2.9 源码需 MSVC 补丁（移除 `-v` 编译检查），并传
   `-Dpari_prefix=.../Library -Dpari_datadir=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\pari-share`。

## 验证（干净 venv、精简 PATH、无 SAGE_* 变量）
对每个新 wheel 执行 `pip install --no-deps` 后：
- `from sage.all import *` -> SageMath 10.10；
- 因式分解、多项式分解、`matrix(GF(7))`、`sin(pi/3)`；
- `SymmetricGroup(5).order()` -> 120；`GF(2**8)`；稀疏有理矩阵 det/rank；
- GAP 4.16.1，`GAPDoc`/`SmallGrp`/`guava` 可加载；
- `pari('zeta(2)')`；numpy/scipy 导入。
cp313 与 cp314 全部通过。

## 说明
- pip 会打印 `RECORD line has more than three elements` 警告（GAP 包文件名含逗号），
  安装完成且功能正常；
- 首次导入需编译字节码，耗时数分钟；
- 3.7-3.11 上游不支持、3.15 被 Sage 10.10 元数据排除，详见
  `docs/WHEEL_VERSIONS.md`。

## 完整版（含 Cremona 数据库与全部内置包）

完整版 wheel 超过 GitHub 单文件 2 GB 限制，因此以分卷 7-Zip 归档发布在同一
Release 中：

| 归档 | Python | 分卷 | SHA-256（各分卷） |
|---|---|---|---|
| `sagemath-10.10-cp312-full.7z.001/.002` | 3.12 | 1500.0 + 763.9 MiB | `34ea83afe7d051918f87f02cd1595b0237fe84f3333755c1f1454384f45b1b45` / `559a04eabdbed9471833b51daa4b497bb14198614618279b9750eb4a8bc21e9f` |
| `sagemath-10.10-cp313-full.7z.001/.002` | 3.13.17 | 1500 + 440 MiB | `d29b1b0b44efd60fdb224019c7fbed69030ef4fb236ef0a41328eacc2b5bb3fe` / `00bb3829337c3f4d2f482f9809ea247d7bef839c2623001e8d5b49680ca0eaac` |
| `sagemath-10.10-cp314-full.7z.001/.002` | 3.14.11 | 1500 + 411 MiB | `60d05a7e712e99bdc465440dc0b2f0fd5fe7ce67fd2d28f247d30c33648b28da` / `ee26945784575cd7481d8fff4fc841ae67ffb2044da9b680dc2618146e0c4f4c` |

完整 wheel：cp312 2264 MiB、cp313 1940.4 MB
（SHA-256 `1ed13dbcc909e990dbc496c90d51766f915a4c5705e6068a1372a8d912da51f7`）、
cp314 1910.9 MB（SHA-256 `219796ee5770e0e15ae9474349002a15970bfaa4ac02d78a8f9525f86238fe6b`）。

解压与安装：

    7z x sagemath-10.10-cp313-full.7z.001
    python -m venv C:\SageEnv
    C:\SageEnv\Scripts\pip install --no-deps sagemath-10.10-cp313-cp313-win_amd64.whl

验证（干净 venv、精简 PATH）：cp313 与 cp314 完整版均通过功能测试
（导入、因式分解、多项式、矩阵、群、GAP 4.16.1 + GAPDoc/SmallGrp/guava、
PARI、numpy/scipy），并且 Cremona 数据库检查
`CremonaDatabase().curves(11)` 返回 1 条曲线（`CREMONA_RC=0`）。
