p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 63）**") and not done:
        out.append("- **任务板执行（STATUS 64）**：T02 GAP 绑定构建成功——libgap.lib 由 dumpbin 导出生成，GAP 头文件+MSVC 桩（dlfcn/unistd/libgap-api.h 栈帧、sigaction/SIGALRM）就绪，meson win32 gap 依赖接入；FULLBUILD=0（libgap/element/util/libgap_wrapper/matrix_gap 全链接）。构建环境修两坑：flang LDFLAGS 的 -Wl 混入 meson、conda GNU link.exe 遮蔽 MSVC link。运行时 libgap 初始化在 Cygwin/MSYS2 runtime 里高 CPU 自旋（native Python 进程内不兼容），待改用 gap.exe 子进程或 MSVC libgap 方案。")
        done = True
t = chr(10).join(out)
anchor = "- **GAP Windows（STATUS 63）**"
pit = ("- **构建环境（STATUS 64）**：activate 的 flang hook 会把 -Wl,-defaultlib:...clang_rt.builtins... 写进 LDFLAGS，meson 会把它当 c_link_args 传给 MSVC link（报 unknown option -- W）→ 构建脚本需 set LDFLAGS= 并用 meson configure -Dc_link_args= -Dcpp_link_args= 清缓存；activate 后 conda 的 GNU link.exe 会遮蔽 MSVC link.exe → 需在 activate 后再次调用 vcvars64。" + chr(10)
       + "- **GAP libgap（STATUS 64）**：官方 Windows 构建是 MSYS2（Cygwin runtime），把 libgap.dll 加载进原生 Python 进程后 GAP 初始化会高 CPU 自旋；kernel_info 用 gap.exe --systemfile 可得 4.16.1 / x86_64-pc-cygwin-default64-kv11。后续优先尝试 gap.exe 子进程接口或 MSVC 版 libgap。" + chr(10))
if anchor in t and "构建环境（STATUS 64）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfalls added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
