status = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\STATUS.md"
text = open(status, encoding="utf-8").read()
add = open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\status136.md", encoding="utf-8").read()
if "## 136. T92:" not in text:
    open(status, "w", encoding="utf-8", newline="\n").write(text.rstrip() + "\n\n" + add)
    print("STATUS 136 appended")
else:
    print("STATUS 136 already present")

idx = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\BILINGUAL_INDEX.md"
it = open(idx, encoding="utf-8").read()
row = "| T92 | [T92_FFLAS_LINBOX_MODULES.md](T92_FFLAS_LINBOX_MODULES.md) | [T92_FFLAS_LINBOX_MODULES.zh-CN.md](T92_FFLAS_LINBOX_MODULES.zh-CN.md) | 原生 FFLAS/LinBox 模块完成 / native FFLAS/LinBox modules completed |"
if "T92_FFLAS_LINBOX_MODULES" not in it:
    open(idx, "w", encoding="utf-8", newline="\n").write(it.rstrip() + "\n" + row + "\n")
    print("index updated")
else:
    print("index already")

h = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\HANDOFF.md"
ht = open(h, encoding="utf-8").read()
bullet = "- **T92 完成（STATUS 136，原生 FFLAS/LinBox 模块）**：FFLAS-FFPACK 2.5.0 header-only 树 + LinBox 1.7.0 头文件与 liblinbox.lib（5 源文件）用 clang-cl 原生构建；手工构建并注册 `matrix_modn_dense_float`（35 doctest 全过）、`matrix_modn_dense_double`（41 全过）、`matrix_rational_sparse`（102 全过）；恢复 `matrix_space.py` 上游 LinBox 实现选择与默认 Z/N 选择（仅剩 3 个既有 m4rie/gf2e 失败），`matrix0._change_implementation` 通过；CI PASS（check_final 93.4s）。可复现脚本 build_linbox_native.bat / patch_install_plan_linbox.py / fflas_linbox_msvc_setup.py，run_verify.bat 自动重注册。任务板 **94/94**。"
if "T92 完成（STATUS 136" not in ht:
    open(h, "w", encoding="utf-8", newline="\n").write(ht.rstrip() + "\n" + bullet + "\n")
    print("HANDOFF updated")
else:
    print("HANDOFF already")