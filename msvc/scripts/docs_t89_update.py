import os
def append(path, text):
    cur = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    first = text.strip().split("\n")[0].strip()
    if first and first in cur:
        print("already:", os.path.basename(path)); return
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write("\n" + text + "\n")
    print("appended:", os.path.basename(path))
en = """
### Update (T89): compiled GAP package modules

The MSVC-built gauss kernel extension loads but its compiled C function crashes
(kernel-macro/kernel-DLL mismatch with the official Windows GAP kernel).
The module is archived and the Gauss package runs through its own pure-GAP
fallback (LoadPackage works; core sparse-matrix operations verified).  Other
compiled GAP packages (orb used by atlasrep) remain unavailable for the same
reason; deepthought/hap also need external executables.
"""
zh = """
### 更新（T89）：GAP 编译型包模块

MSVC 构建的 gauss kernel 扩展可加载，但其编译 C 函数会崩溃（与官方 Windows GAP kernel 的
kernel 宏/DLL 失配）。该模块已归档，Gauss 包改用自带的纯 GAP 回退实现（LoadPackage 可用，
核心稀疏矩阵运算已验证）。其他编译型 GAP 包（atlasrep 依赖的 orb）因同类原因仍不可用；
deepthought/hap 还需要外部可执行程序。
"""
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.md", en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.zh-CN.md", zh)
