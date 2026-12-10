# 原生 Windows Sage 10.10 移植已知限制

中文翻译版。英文原版：[LIMITATIONS.md](LIMITATIONS.md)。

状态图例：OPEN（待做）、MITIGATED（已有 workaround）、NOT PLANNED（外部依赖/不计划）。

## A. 当前缺陷 / 待完成工作

| # | 限制 | 状态 | 影响/后续 |
|---|---|---|---|
| 1 | factory 的 QQ 多元因式分解非确定性（同一输入约 70-80% 调用失败） | MITIGATED | `multi_polynomial_libsingular.factor()` 与 `SingularElement.factorize()` 内 24 次有界重试；根治见 T60 |
| 2 | 基线中 22 个已知 doctest 失败（Windows I/O/路径、POSIX 工具、可选工具、预先存在归一化差异） | OPEN | T58 处理；逐文件日志在 `doctest_baseline_logs/` |
| 3 | doctest 基线目前只覆盖 `src/sage/misc` 与 `src/sage/structure` | OPEN | T59 继续 batch3（rings）及剩余目录 |
| 4 | `interfaces_maxima` 无法运行：缺外部 `maxima` 可执行文件 | OPEN/MITIGATED | `maxima_lib` 可用；T61 安装或标 expected-fail |
| 5 | 一元 ZZ 因式分解 `-5*(x-3)*(x-2)` 的 unit 显示 `-5` 而非 `(-1)*5` | OPEN | 预先存在的归一化差异，T58 调查 |
| 6 | `parent.K.list()` 顺序与上游期望不同 | OPEN | 排序差异；T58 决定修或标 expected |

## B. 缺失能力（需移植工作）

| # | 限制 | 影响 |
|---|---|---|
| 7 | GAP 动态模块不支持（无 dynl.c / HAVE_DLOPEN） | `gap_package_atlasrep/hap` 等编译型 GAP 包不可用；纯 GAP 包可用（T62） |
| 8 | linbox/givaro/fflas 未移植 | 7 个 Cython 模块与 features 缺失：matrix_modn_dense_float/double、matrix_rational_sparse、element_givaro、hom_finite_field_givaro、pbori、polynomial_zz_pex、sage.libs.linbox（T63） |
| 9 | 小可选库/数据不可用 | brial、csdp、flatter、plantri、buckygen、benzene、rankwidth、sloane_database、regina、snappy、kenzo、khoca、jupymake、sage.libs.giac、sage_numerical_backends_coin、rubiks（T65） |
| 10 | 日语/中文文档 PDF | 需要 pLaTeX2e/CJK 引擎，MiKTeX 24.4 不提供（T64） |
| 11 | 并非所有手册都带图 | 仅 `en/constructions` 用 `SAGE_DOCS_PLOTS=1` 验证过（T64） |

## C. 不计划移植（外部依赖/设计如此）

| # | 限制 | 原因 |
|---|---|---|
| 12 | magma、maple、mathematica、matlab、octave、scilab、macaulay2、mathics、fricas、giac、rpy2、gurobi、cplex | 外部商业软件/程序/许可 |
| 13 | 32_bit feature | 本 port 仅 64 位 |
| 14 | ptyprocess | POSIX-only；本 port 用 pywinpty/ConPTY 替代 |
| 15 | GAP interrupt（`gap.interrupt()` 无效） | 原生 Windows signal/ConPTY 限制；相关 doctest 标 `# not tested` |
| 16 | Cygwin/MSYS2/WSL 依赖 | 有意保持零依赖 |

## D. 环境注意事项（非产品限制）

- editable loader 缓存补丁在重装 editable hook 后必须重跑（`patch_editable_loader.py`）。
- 不要恢复 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\bin\link.exe`。
- 重型 Sage 任务串行运行（共享 `~/.sage/cache`）。
- doctest runner 必须重定向到文件，不能用 PIPE。


## E. 预期失败规范化（不是缺陷）

仅因原生 Windows/POSIX 差异或可选工具缺失而失败的 doctest 文件记录在
doctest_baseline_expected.json（每个文件带原因），报告中标记为 expected。
check_final.py 同样把 interfaces_maxima 视为 expected（缺外部 maxima 可执行
文件）。这样基线仍然有效：当前 22 个 expected doctest 文件、1 个 expected 检查，
不存在被静默忽略的失败。



### 更新（T60）：Sage 层因式分解的 factory 非确定性已解决

factory 因式分解非确定性现在通过确定性的 factoryseed() 种子与 factor() 内
FLINT fmpq_mpoly_factor 回退处理：同一输入总是得到同一分解；factory 自身对
某些双变量输入的算法失败也由 FLINT 回退覆盖。Singular 接口 factorize() 也使用
确定性种子（该路径暂未接入 FLINT 回退）。



### 更新（T62）：GAP 动态加载基础设施已实现

GAP 中已实现基于 Windows LoadLibrary 的动态模块加载，编译测试模块可成功
加载。编译型 GAP 包仍受限：官方 Windows GAP runtime 携带的是 Cygwin 构建的
模块二进制，需要逐包 MSVC 重建（orb 重编尝试崩溃，已回滚）。



### 更新（T64）：日语和中文 PDF 已可构建

本 port 现在可以生成日语（upLaTeX + dvipdfmx）和中文（XeLaTeX/xeCJK +
gnu-freefont）PDF 手册，使用随附的 TinyTeX；工具链见 ENVIRONMENT.md。
带图指令的全部手册构建仍是机器时间密集的可选步骤。



### 更新（T72/T85）：大模数/大特征的 32 位 limb 限制

原生 Windows 上 C 的 unsigned long 为 32 位（LLP64）。FLINT 的一元 Z/nZ 多项式环
把模数存进 cdef unsigned long，因此 FLINT 路径只支持小于 2^32 的模数；更大模数
回退到 NTL 实现，而本构建的 NTL 大模数 ZZ_p 路径会崩溃。因此大特征的多项式环与
有限域（例如某些 pari_ffelt doctest 使用的 GF((2^128+51)^2)）在本 port 上不受支持；
相关文件已记录在 doctest_baseline_expected.json 中。小特征（如 p < 2^32 的 GF(p^2)）
工作正常。

### 更新（T78）：新增可选库

已安装 benzene、buckygen、plantri、rubiks（上游源码的 MSVC 构建）、Sloane OEIS
数据库文件、rpy2、Mathics3、kenzo，feature 探测均为 present；完整表格与注意
事项见 T78_OPTIONAL_LIBS.md。



### 更新（T82）：m4rie GF(2^e) 矩阵的最终 ABI 结论

已将内置 m4rie 源码升级到 Sage 期望的 m4rie 20250128 版本并重编，但
Matrix_gf2e_dense 的 rank/乘法/echelon_form 仍以 0xC0000005 崩溃。已排除
m4ri_init() 调用、符号/数据导入和版本问题；剩余的 ABI/CRT/数据符号不兼容发生
在 MSVC 编译的 m4rie 代码与 conda-forge MinGW 构建的 m4ri DLL 之间。因此本 port
默认对 GF(2^e) 使用通用 dense 矩阵实现（SAGE_ENABLE_GF2E_DENSE=1 可切回）；
功能正确，仅性能不同。



### 更新（T86）：Givaro 核心库已接入

T76 原生构建的 Givaro 4.2.0 核心库现已链接进 Sage：element_givaro 与
hom_finite_field_givaro 构建成功，GF(p^n, implementation='givaro') 可用，
givaro 相关 doctest 文件全部通过。FFLAS-FFPACK 与 LinBox 仍未构建（矩阵代码
继续使用 FLINT 实现，sage.libs.linbox 仍 absent）。



### 更新（T87）：剩余栈溢出崩溃已修复

最后两个 0xC0000409 doctest 崩溃已修复：bernoulli_mod_p 改用 FLINT 多项式环，
不再使用不稳定的 NTL ZZ_pX 封装；QQ/ZZ 多元 gcd 在 singclap_gcd abort 时回退
FLINT（fmpq_mpoly/fmpz_mpoly）。崩溃类别（crash-stack）已清零。该构建下
NTL ZZ_pX 系数赋值仍不可用（multi_polynomial_libsingular 的 expected doctest 中可见）。



### 更新（T89）：GAP 编译型包模块

MSVC 构建的 gauss kernel 扩展可加载，但其编译 C 函数会崩溃（与官方 Windows GAP kernel 的
kernel 宏/DLL 失配）。该模块已归档，Gauss 包改用自带的纯 GAP 回退实现（LoadPackage 可用，
核心稀疏矩阵运算已验证）。其他编译型 GAP 包（atlasrep 依赖的 orb）因同类原因仍不可用；
deepthought/hap 还需要外部可执行程序。



### 更新（T90）：可搬移打包验证

launcher 能从新的 bundle 根（junction）正确解析迁移后的目录树；新增的
portable/verify_bundle.bat 集成 gftables 检查与 ci_check（RESULT: PASS）。
从迁移根真实启动 Sage 目前被 GAP/libgap 导入崩溃（0xC0000005）阻塞，该问题在
开发 checkout 中同样出现，已作为 T91 任务跟踪。核心 CI 仍 PASS。

