import io

status = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\STATUS.md"
text = open(status, encoding="utf-8").read()
add = open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\status133.md", encoding="utf-8").read()
if "## 133. T91 fixed" not in text:
    open(status, "w", encoding="utf-8", newline="\n").write(text.rstrip() + "\n\n" + add)
    print("STATUS 133 appended")
else:
    print("STATUS 133 already present")

idx = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\BILINGUAL_INDEX.md"
it = open(idx, encoding="utf-8").read()
row = "| T91 | [T91_GAP_FIX.md](T91_GAP_FIX.md) | [T91_GAP_FIX.zh-CN.md](T91_GAP_FIX.zh-CN.md) | GAP/libgap 初始化崩溃修复 / GAP/libgap init crash fix |"
if "T91_GAP_FIX" not in it:
    it = it.rstrip() + "\n" + row + "\n"
    open(idx, "w", encoding="utf-8", newline="\n").write(it)
    print("BILINGUAL_INDEX updated")
else:
    print("BILINGUAL_INDEX already has T91")

h = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\HANDOFF.md"
ht = open(h, encoding="utf-8").read()
bullet = "- **新目标轮10（STATUS 133，T91 fixed）**：GAP 初始化崩溃根因 = GAP_Initialize 期间 UCRT 非法参数条件使默认处理器 abort（0xC0000409）。修复：①libs/gap/__init__.py 安装良性 UCRT invalid-parameter handler（win32）；②保留 lazy GAP init；③GAP runtime streams.gi 加 dummy UNIXSelect 绑定（patch_gap_runtime.py）消除语法警告；④staged 头改 MSVC config.h、kernel 重建、gap 依赖扩展全部重编。验证：libgap eval 10/10、GAP 三文件 doctest 全过、T89 Gauss libgap 测试通过、permgroup_element doctest 全过、CI PASS（check_final 93.6s）、bundle verify PASS、capability 139/114/25/0。任务板 **93/93**，目标完成。"
if "T91 fixed" not in ht:
    ht = ht.rstrip() + "\n" + bullet + "\n"
    open(h, "w", encoding="utf-8", newline="\n").write(ht)
    print("HANDOFF updated")
else:
    print("HANDOFF already updated")