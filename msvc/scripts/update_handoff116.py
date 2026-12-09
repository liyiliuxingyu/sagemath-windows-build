p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
bullet = "- **轮11（STATUS 116）**：T80 完成（子代理 packager）——portable/setup_portable.py（generate/stage/inspect/manifest/verify）、portable_sage.bat 重写（BUNDLE_ROOT 推导 + python -m sage.cli 绕过 console-script shebang）、PORTABLE_BUNDLE.md 与中文版、manifest（373 conda + 265 pip）、模拟包搬移验证 PASS；env ~11.84GB、搬移后不支持 meson 重建、勿带 layout.local.txt。T84 回归进行中（derivations/derivations_polymod 已转 ok）；T85 cparent 补丁已打，待 T84 结束重编验证。"
if "轮11（STATUS 116" not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("HANDOFF updated")
else:
    print("already present")
