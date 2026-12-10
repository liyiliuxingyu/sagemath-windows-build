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
### GAP dynamic module support (T62, native-Windows implementation)

GAP 4.16.1 on this port now has a Windows implementation of dynamic module
loading: gap-msvc/src/modules.c was patched so SyLoadModule uses
LoadLibraryA/GetProcAddress instead of POSIX dlopen.  libgap.dll and gap.exe
were rebuilt and the new libgap.dll copied next to every GAP-dependent pyd
(old copies kept as .bak).

Verified: LoadDynamicModule('hello_win.dll') loads a compiled test module and
its function can be called; normal GAP still works.  LoadPackage('atlasrep')
now reaches the module loader, but the official GAP Windows runtime ships
Cygwin-built package modules (.so), which LoadLibrary cannot load; a
MSVC rebuild of the orb package module crashed (0xC0000005), so compiled GAP
packages still need per-package ABI work.

### SnapPy (T65)

pip installed SnapPy 3.3.2 (with spherogram/FXrays/plink/snappy_manifolds
win_amd64 wheels); import snappy works, so the snappy feature can be used.
"""

env_zh = """
### GAP 动态模块支持（T62，原生 Windows 实现）

本 port 的 GAP 4.16.1 现在实现了 Windows 动态模块加载：已修改
gap-msvc/src/modules.c，使 SyLoadModule 使用 LoadLibraryA/GetProcAddress 替代
POSIX dlopen；重链了 libgap.dll 与 gap.exe，并把新 libgap.dll 复制到所有
GAP 相关 pyd 旁（旧版保留为 .bak）。

验证：LoadDynamicModule('hello_win.dll') 可加载编译测试模块并调用其函数，
常规 GAP 功能正常。LoadPackage('atlasrep') 现在能进入模块加载步骤，但官方
GAP Windows runtime 的包模块是 Cygwin 构建的 .so，LoadLibrary 无法加载；
用 MSVC 重编 orb 包模块后加载崩溃(0xC0000005)，因此编译型 GAP 包仍需逐包
ABI 工作。

### SnapPy（T65）

pip 安装了 SnapPy 3.3.2（含 spherogram/FXrays/plink/snappy_manifolds 的
win_amd64 wheels）；import snappy 正常，snappy feature 可用。
"""

lim_en = """
### Update (T62): GAP dynamic loading infrastructure added

Windows LoadLibrary-based dynamic module loading is now implemented in GAP;
a compiled test module loads successfully.  Compiled GAP packages are still
limited because the shipped Windows GAP runtime contains Cygwin-built module
binaries; per-package MSVC rebuilds are needed (an orb rebuild attempt
crashed and was rolled back).
"""

lim_zh = """
### 更新（T62）：GAP 动态加载基础设施已实现

GAP 中已实现基于 Windows LoadLibrary 的动态模块加载，编译测试模块可成功
加载。编译型 GAP 包仍受限：官方 Windows GAP runtime 携带的是 Cygwin 构建的
模块二进制，需要逐包 MSVC 重建（orb 重编尝试崩溃，已回滚）。
"""

append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ENVIRONMENT.md", env_en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ENVIRONMENT.zh-CN.md", env_zh)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.md", lim_en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.zh-CN.md", lim_zh)
