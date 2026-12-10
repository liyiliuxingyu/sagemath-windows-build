status = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\STATUS.md"
text = open(status, encoding="utf-8").read()
add = open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\status135.md", encoding="utf-8").read()
if "## 135. FFLAS-FFPACK / LinBox native port" not in text:
    open(status, "w", encoding="utf-8", newline="\n").write(text.rstrip() + "\n\n" + add)
    print("STATUS 135 appended")
else:
    print("STATUS 135 already present")

idx = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\BILINGUAL_INDEX.md"
it = open(idx, encoding="utf-8").read()
row = "| fflas-linbox | [FFLAS_LINBOX_PORT_PROGRESS.md](FFLAS_LINBOX_PORT_PROGRESS.md) | [FFLAS_LINBOX_PORT_PROGRESS.zh-CN.md](FFLAS_LINBOX_PORT_PROGRESS.zh-CN.md) | FFLAS/LinBox 原生移植进展（头文件 clang-cl 编译通过） / FFLAS/LinBox native port progress |"
if "FFLAS_LINBOX_PORT_PROGRESS" not in it:
    open(idx, "w", encoding="utf-8", newline="\n").write(it.rstrip() + "\n" + row + "\n")
    print("index updated")
else:
    print("index already")

h = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\HANDOFF.md"
ht = open(h, encoding="utf-8").read()
bullet = "- **FFLAS/LinBox 原生移植（STATUS 135，选项C）**：发现 FFLAS-FFPACK 除测试外为 header-only、LinBox 1.7 仅 5 个 .C 需编译；已把两者头文件 stage 到 `D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\fflas-msvc` / `linbox-msvc` 并打补丁（FFLAS: 原生 config、参考 CBLAS shim、MSVC parallel 宏、rns-double 循环化、_aligned_malloc；Givaro: recint MG_DEFAULT、modular-implem include givcategory、shim pid_t 统一 __int64；LinBox: 原生 config+sizeof 宏）。结果：**clang-cl 编译 FFLAS 全头文件与 LinBox smoke 测试均 0 错误**；MSVC cl 无法编译 LinBox 头（alternative token/模板偏特化）。下一步：clang-cl 编 5 个 LinBox 源成 liblinbox、手工构建 sage.libs.linbox 绑定与 matrix_rational_sparse/matrix_modn_dense_double（T77 式手工 pyd），再重启用并跑 doctest。可复现脚本 `fflas_linbox_msvc_setup.py`，双语报告 FFLAS_LINBOX_PORT_PROGRESS.md/.zh-CN.md。"
if "FFLAS/LinBox 原生移植（STATUS 135" not in ht:
    open(h, "w", encoding="utf-8", newline="\n").write(ht.rstrip() + "\n" + bullet + "\n")
    print("HANDOFF updated")
else:
    print("HANDOFF already")