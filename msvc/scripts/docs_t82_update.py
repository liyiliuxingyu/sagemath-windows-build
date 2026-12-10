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

lim_en = """
### Update (T82): m4rie-based GF(2^e) matrices - final ABI conclusion

The vendored m4rie sources were upgraded to Sage's expected m4rie 20250128
release and recompiled, but rank/multiplication/echelon_form on
Matrix_gf2e_dense still crash with 0xC0000005.  m4ri_init(), symbol/data-import
checks and a version swap were all ruled out; the remaining incompatibility is
between the MSVC-compiled m4rie code and the conda-forge MinGW-built m4ri DLL
(ABI/CRT/data-symbol handling).  The port therefore keeps the generic dense
matrix implementation for GF(2^e) by default (SAGE_ENABLE_GF2E_DENSE=1 opts
back in); functionality is correct, only performance differs.
"""

lim_zh = """
### 更新（T82）：m4rie GF(2^e) 矩阵的最终 ABI 结论

已将内置 m4rie 源码升级到 Sage 期望的 m4rie 20250128 版本并重编，但
Matrix_gf2e_dense 的 rank/乘法/echelon_form 仍以 0xC0000005 崩溃。已排除
m4ri_init() 调用、符号/数据导入和版本问题；剩余的 ABI/CRT/数据符号不兼容发生
在 MSVC 编译的 m4rie 代码与 conda-forge MinGW 构建的 m4ri DLL 之间。因此本 port
默认对 GF(2^e) 使用通用 dense 矩阵实现（SAGE_ENABLE_GF2E_DENSE=1 可切回）；
功能正确，仅性能不同。
"""
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.md", lim_en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.zh-CN.md", lim_zh)
