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
### Update (T86): Givaro core library integrated

The Givaro 4.2.0 core library built natively in T76 is now linked into Sage:
element_givaro and hom_finite_field_givaro build, and GF(p^n,
implementation='givaro') works.  The givaro doctest files pass.  FFLAS-FFPACK
and LinBox remain unbuilt (matrix code continues to use the FLINT
implementations, sage.libs.linbox is still absent).
"""

lim_zh = """
### 更新（T86）：Givaro 核心库已接入

T76 原生构建的 Givaro 4.2.0 核心库现已链接进 Sage：element_givaro 与
hom_finite_field_givaro 构建成功，GF(p^n, implementation='givaro') 可用，
givaro 相关 doctest 文件全部通过。FFLAS-FFPACK 与 LinBox 仍未构建（矩阵代码
继续使用 FLINT 实现，sage.libs.linbox 仍 absent）。
"""
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.md", lim_en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.zh-CN.md", lim_zh)
