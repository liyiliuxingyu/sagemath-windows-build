import os

def append(path, text):
    cur = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    first = text.strip().split(chr(10))[0].strip()
    if first and first in cur:
        print("already:", os.path.basename(path)); return
    with open(path, "a", encoding="utf-8", newline=chr(10)) as fh:
        fh.write(chr(10) + text + chr(10))
    print("appended:", os.path.basename(path))

en = """
### Update (T90): portable bundle verification

The launcher resolves relocated trees correctly from a new bundle root
(junctions) and the new portable/verify_bundle.bat integrates gftables checks
and ci_check (RESULT: PASS).  A real Sage launch from the moved root is
currently blocked by a GAP/libgap import crash (0xC0000005) that also occurs
in the developer checkout; this is tracked as task T91.  The core CI remains
PASS.
"""

zh = """
### 更新（T90）：可搬移打包验证

launcher 能从新的 bundle 根（junction）正确解析迁移后的目录树；新增的
portable/verify_bundle.bat 集成 gftables 检查与 ci_check（RESULT: PASS）。
从迁移根真实启动 Sage 目前被 GAP/libgap 导入崩溃（0xC0000005）阻塞，该问题在
开发 checkout 中同样出现，已作为 T91 任务跟踪。核心 CI 仍 PASS。
"""

append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.md", en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.zh-CN.md", zh)
