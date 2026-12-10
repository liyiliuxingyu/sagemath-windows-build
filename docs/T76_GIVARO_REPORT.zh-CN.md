# T76 — Givaro 4.2.0 原生 MSVC 最小移植：结果报告

任务：`task-78`（T76），T63 linbox/Givaro/FFLAS-FFPACK 评估的子任务。
英文原版：[T76_GIVARO_REPORT.md](T76_GIVARO_REPORT.md)。

**状态：验收标准已达成。** Givaro 4.2.0 的整个 `src/` 目录已用 clang-cl 19.1.7
编译通过，链接为原生静态库 `givaro.lib`；一个最小 C++ 验收程序覆盖
`Givaro::Integer`、`Givaro::ZRing<Integer>` 与 `Givaro::Modular<Integer>`，
全部检查通过。

## 1. 目标与验收标准

按照 [LINBOX_PORT_ASSESSMENT.md](LINBOX_PORT_ASSESSMENT.md)，先做 Givaro 的最
小可行移植，要求二者之一：

* 用原生 MSVC 系工具链编译 Givaro 核心类型，并通过最小算术测试；或
* 产出逐文件编译错误清单 + 阻塞点/工作量报告。

本次达成了第一种结果。

* 源码树（未修改）：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linalg-src\givaro-4.2.0`
* 新建构建树：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc`
* **没有**改动 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src`。

## 2. 环境

| 项目 | 取值 |
|---|---|
| 操作系统 / ABI | Windows，x86_64（LLP64） |
| C++ 编译器 | clang-cl 19.1.7，目标 `x86_64-pc-windows-msvc`（位于 `sage-dev\Library\bin`） |
| 链接器 / 库管理器 | MSVC 14.29.30133 `link.exe`、`lib.exe`（VS 2019 BuildTools） |
| C++ 标准 | `/std:c++17`，异常 `/EHsc` |
| 运行库 | `/MD`（动态 release CRT；必须与 Sage/Python 扩展 ABI 一致） |
| GMP | conda 环境 `Library\include\gmp.h`、`gmpxx.h`；静态库 `gmp.lib`、`gmpxx.lib`（环境中没有 `libgmpxx` DLL） |
| 依赖安装 | **无** —— 未执行任何 mamba/conda/pip 安装，只使用现有 `sage-dev` 环境 |
| 环境激活 | `call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat`（设置 `vcvars64` 与 conda 前缀） |

## 3. 构建策略（用脚本取代 autotools）

Givaro 只提供 GNU autotools，没有 MSVC 工程也没有 CMake。这里不运行
`configure`，而是只补齐 `configure` 本来会产出的五类东西，上游源码保持
逐字节不变：

### 3.1 头文件布桩（`stage_headers.bat`）

把 `src/kernel/**` 与 `src/library/**` 下全部头文件复制到
`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\include\givaro\`：

* **扁平目录**：164 个 `.h` + 58 个 `.inl`（满足 Givaro 的
  `#include <givaro/givconfig.h>` 风格引用以及安装布局）；
* **镜像子目录**（`bstruct/ field/ gmp++/ integer/ matrix/ memory/ poly1/
  rational/ recint/ ring/ system/ tools/ vector/`）：因为部分头文件之间用相对
  路径互相包含，例如 `#include "gmp++/gmp++_int.h"`、`#include "rrint.h"`。

### 3.2 手写 `include/givaro-config.h`

替代 autotools 生成的文件。与随源码附带的（X11/Linux 生成）版本相比：

* `__GIVARO_HAVE_GMP=1`、`__GIVARO_HAVE_CXX11=1`、`__GIVARO_HAVE_INT128=1`
  （已实测 clang-cl 在 x86-64-windows-msvc 上支持 `__int128`）；
* **LLP64 修正**：`__GIVARO_SIZEOF_LONG=4`（附带文件写的是 8）；
* 仅 POSIX 的探测项**不定义**（`__GIVARO_HAVE_UNISTD_H`、
  `__GIVARO_HAVE_PTHREAD_H`、`__GIVARO_HAVE_DLFCN_H`、
  `__GIVARO_HAVE_SYS_TIME_H`），从而走可移植代码分支。

### 3.3 POSIX 兼容层（`shim/` + `src_shim/posixshim.cpp`）

沿用已完成的 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc` 移植并做适配：

| 文件 | 作用 |
|---|---|
| `shim/unistd.h` | `ssize_t/pid_t/off_t`、文件描述符辅助函数、空实现声明（`givmemorer.h` 需要） |
| `shim/sys/time.h` | `struct timeval`、`gettimeofday()`（`givrandom.h`、`givranditer.h`、`givtimer.C` 需要） |
| `shim/sys/resource.h` | `struct rusage`、`RUSAGE_SELF`、`getrusage()`（`givtimer.C` 需要） |
| `shim/msvc_prelude.h` | 对每个翻译单元**强制包含（`/FI`）**：提供 glibc `sys/types.h` 有、MS CRT 没有的 BSD 类型 `uint`/`ulong`，并引入 `<sstream>`（见 6.4） |
| `src_shim/posixshim.cpp` | Win32 实现：`gettimeofday()`（GetSystemTimePreciseAsFileTime）、`getrusage()`（GetProcessTimes），以及 `clock_gettime()` 兜底 |

### 3.4 GMP 绑定（`patch_gmp_headers.bat`）

conda 环境提供的是**静态** `gmp.lib`/`gmpxx.lib`，但它的 `gmp.h` 是按
`__GMP_LIBGMP_DLL 1` 配置的，于是所有原型都带 `__declspec(dllimport)`。
对静态链接的消费者会有两个后果：

1. 原生 `mpz_t` 的 C++ 流运算符（`operator<<(ostream&, mpz_srcptr)`、
   `operator>>`）被声明为导入符号，但它们只定义在静态 `gmpxx.lib` 里（而且该
   静态库是用 `/MT` 编译的——见 7.3）；
2. dllimport 声明与静态库混用无法解析。

因此本移植保留**私有副本** `include/gmp.h`（以及 `include/gmpxx.h`），只改
一处：`#define __GMP_LIBGMP_DLL 0`；私有 `include/` 目录排在 conda include
目录之前。这样所有 GMP 符号都能通过静态 `gmp.lib` 正常解析。

### 3.5 编译与归档（`build_all.bat`、`link_all.bat`）

每个上游 `.C` 文件（注意这里的 `.C` 是 C++）一个翻译单元，再加
`src_shim/posixshim.cpp`，最后用 `lib.exe` 归档。编译选项：

```
clang-cl /c /EHsc /std:c++17 /MD /O2 /W0 /bigobj
          /D_CRT_SECURE_NO_WARNINGS /D_CRT_NONSTDC_NO_WARNINGS /DNOMINMAX
          /D_USE_MATH_DEFINES /D__GIVARO_GMP_NO_CXX
          /FI"shim\msvc_prelude.h"
          /I"include" /I"shim" /I<givaro-src> /I<givaro-src>\src\kernel
```

`gmp++_int.C` 被**排除**在构建之外：它是一个 "unity" 文件，用 `#include`
把其余 `gmp++_int_*.C` 全部包含进来，只有在启用上游的
`GIVARO_INLINE_ALL` 配置时才使用（见 `src/kernel/gmp++/Makefile.am`）。
若同时编译它，会在静态库里产生重复定义，并在最终链接时出现 `LNK2005`。

## 4. 结果

### 4.1 库构建

```
=== TOTAL ok=36 fail=0 ===
36/36 个翻译单元编译通过，0 个编译错误，0 个编译警告
（givaro.lib：847,480 字节，36 个目标文件）
```

### 4.2 最小验收测试（`test_givaro.cpp`）

```
TEST_COMPILE_EXIT=0
TEST_LINK_EXIT=0
---- running test ----
ok   : Integer add
ok   : Integer sub
ok   : Integer mul
ok   : Integer div/mod
ok   : Integer gcd
ok   : Integer pow
ok   : Integer <-> string conversion
ok   : ZRing mul
ok   : ZRing add
ok   : Modular add/sub
ok   : Modular mul/inv
ok   : Modular div
ALL TESTS PASSED
TEST_RUN_EXIT=0
```

该程序覆盖：GMP 之上的任意精度 `Givaro::Integer`（加/减/乘/除余/gcd/幂/
字符串往返转换，含 30 位操作数）、`ZRing<Integer>` 定义域接口，以及
`Modular<Integer>` 在 `Z/1000000007Z` 上的算术（加/减/乘/除/求逆）。可执行文件
54,272 字节，仅链接 `givaro.lib` + 静态 `gmp.lib`。

### 4.3 产物

| 路径 | 说明 |
|---|---|
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\givaro.lib` | 静态库（847,480 字节） |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\include\givaro\` | 布桩后的公共头文件（222 个文件 + 13 个子目录） |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\include\givaro-config.h` | MSVC 配置头 |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\include\gmp.h`、`gmpxx.h` | 私有的已修补 GMP 头 |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\shim\` | POSIX 头 shim + `msvc_prelude.h` |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\src_shim\posixshim.cpp` | Win32 POSIX 函数实现 |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\*.bat` | 可复现的构建脚本 |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\test_givaro.cpp`、`test_givaro.exe` | 验收测试 |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\logs\` | 逐文件状态与完整编译日志 |

## 5. 逐文件构建状态

最终状态——全部单元 OK（0 错误 / 0 警告）：

| 目录 | 单元数 | 状态 |
|---|---|---|
| `src/dummy.C` | 1 | OK |
| `src/kernel/bstruct` | 1 | OK |
| `src/kernel/field` | 2 | OK |
| `src/kernel/gmp++` | 12 | OK |
| `src/kernel/integer` | 2 | OK |
| `src/kernel/memory` | 1 | OK |
| `src/kernel/rational` | 8 | OK |
| `src/kernel/system` | 5 | OK |
| `src/library/poly1` | 2 | OK |
| `src/library/tools` | 1 | OK |
| （移植层）`src_shim` | 1 | OK |
| **合计** | **36** | **36 OK / 0 FAIL** |

兼容性修复前的首轮结果，作为记录：28 OK / 9 FAIL。九个失败全部是同一个根因
（缺少 `uint` typedef）：`givinteger.C` 与全部 8 个 `givrational` 单元。在
强制包含的 prelude 中补上 `uint` 后，它们无需改动源码即编译通过。**没有修改
任何上游源文件。**

## 6. 遇到的问题与修复

1. **找不到 `sys/time.h` / `sys/resource.h`**（`givrandom.h`、
   `givranditer.h`、`givtimer.C`）。用 GAP 移植的 shim 加 Win32 实现的
   `gettimeofday`/`getrusage` 解决。
2. **`uint` 类型未知**（`givrational.h:39`，`modular-log16.inl` 也用到）。
   glibc 通过 `sys/types.h` 提供它，MS CRT 没有。用强制包含的 prelude
   typedef `uint`/`ulong` 解决。
3. **重复符号定义**（`LNK2005`）：`gmp++_int.C` 与各 `gmp++_int_*.C` 单元
   冲突。按上游在非 `GIVARO_INLINE_ALL` 模式下的做法，排除该 unity 文件。
4. **NO_CXX 模式下 `std::ostringstream` 未定义**：上游
   `gmp++_int_misc.C` 在定义 `__GIVARO_GMP_NO_CXX` 时跳过
   `#include <sstream>`，但 `Integer::operator std::string()` 仍然使用
   `std::ostringstream`。在强制包含的 prelude 中引入 `<sstream>` 解决
   （不改上游源码）。
5. **GMP 的 `__declspec(dllimport)` 不匹配**（`__imp_...` C++ 流运算符未解析）。
   用私有 `__GMP_LIBGMP_DLL 0` 头文件副本解决——见 3.4。
6. **本环境的 `gmpxx.lib` 是用 `/MT` 编译的**：链入 `/MD` 程序会产生
   `LNK2038` 运行库不匹配，另外还有 `__gmp_allocate_func`/
   `__gmp_free_func` 未解析。通过选择 Givaro **官方支持**的
   `__GIVARO_GMP_NO_CXX` 配置完全绕开（上游为没有 GMP C++ 流的编译器如
   ekopath / `__PATHCC__` 增加了该配置），该模式下 Integer 的 I/O 用
   `mpz_get_str` 而非 GMP 的 C++ 流运算符。后果：此模式下
   `Givaro::Integer` 的流输出只支持十进制（这正是该上游配置的行为），而
   Sage 的 `element_givaro` 本来也只用到十进制输出。
7. **`dummy.C` 中的 `#pragma GCC diagnostic`**：clang-cl 静默忽略，无需处理。

## 7. 在 Sage 能够使用之前仍待完成的工作

这些不属于 T76 的验收范围，列出供后续规划：

1. **安装布局 / 包元数据。** Givaro 需要 `include/givaro/*.h` 加
   `include/givaro-config.h`；布桩脚本已经能产出。Sage 构建期待名为
   `givaro` 的 pkg-config 模块；需要手写 `givaro.pc`（或 CMake package
   config），指向该目录并给出上面的 `-I`/`-D` 选项。
2. **消费者编译选项。** 任何 MSVC 消费者编译时必须使用相同的 `/MD`、
   `/std:c++17`、`/D__GIVARO_GMP_NO_CXX`、`/FI msvc_prelude.h`、shim
   include 路径、私有 `gmp.h`，并静态链接 `gmp.lib`。
3. **完整测试套件。** 本任务未构建 Givaro 的 `tests/`（test-integer、
   test-mod、test-ffarith、test-poly、test-qfield 等）与 `examples/`；它们是
   最自然的验证步骤，主要是编译性质的工作（同样选项，每个测试一个文件）。
4. **LLP64 数值审查。** `sizeof(long)==4`；配置头已修正，但应审查混用
   `long` 与 `int64_t` 的函数（尤其是 `recint/` 的 128 位路径，现在用
   `__int128`）。
5. **线程。** `__GIVARO_HAVE_PTHREAD_H` 未定义；若需要并行随机数生成器，
   需要 Win32 线程 shim。
6. **再依次做 FFLAS-FFPACK、LinBox**，每个都需要各自的兼容层，最后才轮到
   Sage 的 Cython 模块（`element_givaro`、`finite_field_givaro` 等），
   那些需要整个栈。

## 8. 工作量评估（对 T63 结论的修正）

T63 对 Givaro -> FFLAS -> LinBox 全栈估计为"数周（L+）"。本次单库实验表明
**Givaro 核心库比估计便宜得多**：

* 核心静态库 + Integer/ZRing/Modular 验收：**约 1 个 agent 小时的工时**，
  每次只处理一类编译错误，**零上游修改**，所有修复都是增量的（配置头、
  prelude、shim、脚本）。
* 生产级单库（安装布局、pkg-config/CMake、完整测试套件全绿、LLP64 审查）：
  估计 **1–3 天**。
* 之后是 FFLAS-FFPACK：它是重度 C++ 模板库，且需要 MSVC 兼容接口的
  BLAS/LAPACK；估计 **3–7 天**（这是全栈风险最高的一环，因为环境中的
  BLAS/LAPACK 可能是 MinGW 构建的）。
* 再之后 LinBox：估计 **1–2 周**。
* 让 Sage 的 Cython 模块可用（构建系统、pkg-config 接线、doctest 基线）：
  库本身可用后再加 **2–4 天**。

因此，早先"数周"的估计只对 **Givaro+FFLAS+LinBox 全栈**成立，对 Givaro
单库不成立。

## 9. 复现步骤

```bat
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc
call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat
:: 1. 布桩头文件 + 私有 gmp 头 + shim（一次即可，源码变化后重跑）
cmd /c stage_headers.bat
cmd /c patch_gmp_headers.bat
:: 2. 构建静态库（36 个翻译单元）
cmd /c build_all.bat
cmd /c link_all.bat
:: 3. 构建并运行验收测试
cmd /c build_test.bat
```

一键：`cmd /c full_build.bat`（构建 + 链接 + 测试）。日志：
`logs\status.txt`（逐文件状态）、`logs\build_all.log`（编译器输出）、
`logs\test_compile.log`、`logs\test_link.log`。

## 10. 结论

只要用配置头 + 3 个 POSIX 头 shim 加 2 个 Win32 函数 + BSD 类型 prelude +
修正的 GMP 头绑定替换掉 autotools 层，Givaro 4.2.0 **确实可以**用 MSVC 系
工具链原生构建。Sage 的 `element_givaro` 所需的核心类型可以编译、链接并通过
算术测试。剩余成本主要不在 Givaro，而在 FFLAS-FFPACK/LinBox。
