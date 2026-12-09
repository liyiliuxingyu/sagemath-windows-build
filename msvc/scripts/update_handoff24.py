p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 62）**") and not done:
        out.append("- **任务板执行（STATUS 63）**：T01 GAP 可行性完成——官方 GAP 4.16.1 Windows 安装包经 gh-proxy.com 代理下载（820MB），静默安装到 C:\\Program Files\\GAP-4.16.1（自带 MSYS2 runtime），已复制到 D:\\sn\\winports\\gap；加 runtime\\bin 到 PATH 后 libgap.dll 可加载、gap.exe 可用；方案见 T01_GAP_PLAN.md（T02 计划：dumpbin 导出生成 libgap.lib、gap/ 头文件布局、meson Windows 依赖）。T05 maxima_lib 仍被 ECL 编译控制台错误阻塞。")
        done = True
t = chr(10).join(out)
anchor = "- **timeit（STATUS 62）**"
pit = ("- **GAP Windows（STATUS 63）**：官方安装包是 Inno Setup 6.7.1，7-Zip 打不开、innoextract 1.9 不支持（loader revision 2）；直接 /VERYSILENT 静默安装即可（/DIR 会被忽略，自带 MSYS2 runtime）。使用前把 <install>\\runtime\\bin 与 ...\\runtime\\opt\\gap-4.16.1\\bin 加入 PATH，libgap.dll/gap.exe 才可用。GitHub 直连不可达时可用 https://gh-proxy.com/ 前缀下载 release 资源。" + chr(10)
       + "- **工具（STATUS 63）**：7-Zip 在 D:\\sn\\winports\\7zip\\bin\\7z.exe；innoextract 1.9 在 D:\\sn\\winports\\innoextract（对新版 Inno 无效）。" + chr(10))
if anchor in t and "GAP Windows（STATUS 63）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfalls added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
