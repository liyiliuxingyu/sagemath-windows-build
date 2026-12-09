p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 50）**") and not done:
        out.append("- **任务板执行（STATUS 51）**：T12c GMP-ECM 7.0.7 用 MSVC 移植完成（ecm.exe + ecm.lib + libecm.pyd；Ecm feature=True，ecmfactor(999,0)=(True,27,...)；顺带修复 config.py.in 的 SAGE_ECMBIN raw 字符串）。lcalc 转 T13。")
        done = True
t = chr(10).join(out)
anchor = "- **coxeter3（STATUS 50）**"
pit = "- **GMP-ECM（STATUS 51）**：手写 config.h + msvc_compat_ecm.h；WIN32_LEAN_AND_MEAN 避免 winsock 的 timeval 与 sys/time.h 冲突；pthreads-win32 头必须排在 4ti2 compat 之前；auxlib.c 需要 HAVE_SYS_TIME_H 才会 include sys/time.h；静态库 ecm.lib 要额外链接 pthread.lib；config.py.in 里的 Windows 路径必须 raw 字符串。" + chr(10)
if anchor in t and "GMP-ECM（STATUS 51）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfall added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
