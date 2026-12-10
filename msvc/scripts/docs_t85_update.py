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
### Update (T72/T85): 32-bit limb limit for large moduli / characteristics

On native Windows the C unsigned long is 32 bits (LLP64).  The FLINT-based
univariate polynomial ring over Z/nZ stores the modulus in a cdef unsigned
long, so the FLINT path only supports moduli below 2^32; larger moduli fall
back to the NTL implementation, whose large-modulus ZZ_p path crashes in this
build's NTL library.  Consequently polynomial rings and finite fields with
large characteristic (for example GF((2^128+51)^2) used by some pari_ffelt
doctests) are not supported on this port; this is recorded in
doctest_baseline_expected.json for the affected files.  Small-characteristic
use (e.g. GF(p^2) for p < 2^32) works.

### Update (T78): optional libraries added

benzene, buckygen, plantri, rubiks (MSVC builds of upstream sources), the
Sloane OEIS database files, rpy2, Mathics3 and kenzo were installed and their
feature probes report present; see T78_OPTIONAL_LIBS.md for the full table and
caveats.
"""

lim_zh = """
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
"""
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.md", lim_en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.zh-CN.md", lim_zh)
