import os

def append(path, text):
    cur = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    first = text.strip().split("\n")[0].strip()
    if first and first in cur:
        print("already:", os.path.basename(path))
        return
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write("\n" + text + "\n")
    print("appended:", os.path.basename(path))

env_en = """
### Singular factory GF tables (gftables) - required post-build step

The factory GF(2^n) addition tables are not installed by the meson build; when
they are missing, GF(2^n) arithmetic aborts with a failed assertion in
factory/gfops.cc (process exit 0xC0000409).  The port therefore provides:

    install_gftables.py   (python; copies the 146 tables)
    install_gftables.bat  (wrapper; activate env first)

It copies subprojects/singular/factory/gftables into
$SAGE_LOCAL/share/singular/gftables and into
<port>/install/share/singular/gftables.  sage/libs/singular/singular.pyx calls
the exported libSingular.dll function set_gftable_dir() after siInit() with the
first existing candidate (SAGE_LOCAL/share/singular first, then the legacy
install path).  run_verify.bat now runs install_gftables.bat automatically.

### Givaro core MSVC build (T76)

Givaro 4.2.0 core now builds natively with clang-cl/MSVC: 36/36 translation
units, static givaro.lib, and a C++ acceptance test exercising Integer,
ZRing<Integer> and Modular<Integer> passes.  See
T76_GIVARO_REPORT.md (and .zh-CN.md) for components, caveats (static /MT
gmpxx, GMP_NO_CXX decimal-only stream output, LLP64 review pending) and the
revised effort estimate (Givaro core ~1h; production-grade lib 1-3 days;
FFLAS-FFPACK 3-7 days; LinBox 1-2 weeks).
"""

env_zh = """
### Singular factory GF 加法表（gftables）——构建后必需步骤

factory 的 GF(2^n) 加法表不会被 meson 构建安装；缺失时 GF(2^n) 运算会在
factory/gfops.cc 断言失败并以 0xC0000409 退出。本 port 提供：

    install_gftables.py   （python，复制 146 个表）
    install_gftables.bat  （包装脚本，先激活 env）

它把 subprojects/singular/factory/gftables 复制到
$SAGE_LOCAL/share/singular/gftables 以及 <port>/install/share/singular/gftables。
sage/libs/singular/singular.pyx 在 siInit() 后调用 libSingular.dll 导出的
set_gftable_dir()，优先使用 SAGE_LOCAL/share/singular，其次旧 install 路径。
run_verify.bat 现在会自动运行 install_gftables.bat。

### Givaro 核心 MSVC 构建（T76）

Givaro 4.2.0 核心现可用 clang-cl/MSVC 原生构建：36/36 编译单元、静态库
givaro.lib，C++ 验收测试（Integer、ZRing<Integer>、Modular<Integer>）通过。
组件、注意事项（/MT 静态 gmpxx、GMP_NO_CXX 仅十进制流输出、LLP64 待复核）与
修正后的工作量评估见 T76_GIVARO_REPORT.md（及 .zh-CN.md）：Givaro 核心约 1 小时；
生产级单库 1-3 天；FFLAS-FFPACK 3-7 天；LinBox 1-2 周。
"""

append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ENVIRONMENT.md", env_en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ENVIRONMENT.zh-CN.md", env_zh)

port_en = """
### gftables post-processing

After rebuilding libSingular / reinstalling the Sage build, run:

    cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install_gftables.bat

or simply use run_verify.bat, which calls it before the checks.  If the tables
are missing, GF(2^n) doctests abort with 0xC0000409 in factory/gfops.cc.
"""
port_zh = """
### gftables 后处理

重建 libSingular / 重装 Sage 构建后，请运行：

    cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install_gftables.bat

或直接使用 run_verify.bat（会在检查前自动调用）。若缺少这些表，GF(2^n) 的
doctest 会在 factory/gfops.cc 处 0xC0000409 中止。
"""
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\PORT_BUILD.md", port_en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\PORT_BUILD.zh-CN.md", port_zh)
