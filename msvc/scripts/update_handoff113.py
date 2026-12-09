p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **轮8（STATUS 113）**：开始 T71/T72 修复。重大进展：① **gftables 缺失根因修复**——factory GF 加法表未安装导致 GF(2^n) 运算 abort(0xC0000409)；已复制 gftables 到 install/share/singular 并在 singular.pyx 用 ctypes 调 set_gftable_dir（保持引用）；② **GF(2^e) 矩阵 m4rie AV 绕过**——matrix_space.py 默认改用通用 dense 实现（SAGE_ENABLE_GF2E_DENSE=1 可恢复）。验证：place.py 全过；echelon_matrix.pyx 全过；place_polymod/divisor 从崩溃变为少量失败。仍崩溃：bernoulli_mod_p、fraction_field_element、function_field（0xC0000409）与 element_pari_ffelt/finite_field_pari_ffelt（0xC0000005）。"
if "轮8（STATUS 113" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already present")
