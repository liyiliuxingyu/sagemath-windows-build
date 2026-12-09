p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **轮3（STATUS 119）**：T84 完成——回归后 282 runs：**ok 218**（+22）、expected 15、crash-stack **2**（原 19）、crash-av 10、timeout 7、aborted 7、test-fail 23；能力矩阵 **139/114/25/0**（验证 T78 的 8 项新 feature）。T81 完成——expected JSON 31→21，修复 sageinspect/edit_module/package_dir/lazy_import_cache/sage_object/coerce_actions/factorint_pari/misc_c 等 10 个文件（含 rpy2 feature 需 R）。T71 完成——0xC0000409 从 19→2（bernoulli_mod_p、fraction_field_element 残留并记录）。T74 超时分诊 7 文件后台运行（900s）。剩余任务：T73(rc=3)、T74、T75(断言差异)、T79(带图 PDF)。"
if "轮3（STATUS 119" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already")
