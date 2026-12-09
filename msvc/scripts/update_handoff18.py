p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 56）**") and not done:
        out.append("- **任务板执行（STATUS 57）**：T14 外围组件（ffmpeg=imageio-ffmpeg 静态版、imagemagick、jmol、graph_genus、phitigra、dot2tex 均 True；kenzo/rubiks/khoca/info 记录原因）；T15 数据/大库（database_cubic_hecke pip 后 True；sloane_database/regina/snappy 记录不可行）。")
        done = True
t = chr(10).join(out)
anchor = "- **lcalc（STATUS 56）**"
pit = ("- **ffmpeg（STATUS 57）**：conda-forge 的 ffmpeg DLL 版在此机器上 0xC0000135（libmp3lame 依赖 mpg123.dll，而 conda mpg123 提供 libmpg123-0.dll，改名后仍有其它传递依赖），改用 imageio-ffmpeg wheel 里的静态 ffmpeg 9.0.2（单文件）即可。" + chr(10)
       + "- **jmol/imagemagick（STATUS 57）**：jmol 设 JMOL_DIR=<prefix>\\Library\\share\\jmol；imagemagick 把 <prefix>\\Library\\bin 加 PATH；activate.d 已统一处理。" + chr(10))
if anchor in t and "ffmpeg（STATUS 57）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfalls added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
