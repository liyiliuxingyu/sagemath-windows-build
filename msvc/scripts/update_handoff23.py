p = r"D:\sn\singular-port\HANDOFF.md"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
done = False
for line in lines:
    out.append(line)
    if line.startswith("- **任务板执行（STATUS 61）**") and not done:
        out.append("- **任务板执行（STATUS 62）**：T18 分批 doctest 回归完成——T18_REGRESSION.md（核心 14 文件 4232 tests/64 failures，失败分类已归档）；为使回归可用修复 forker StringIO、timeit os.devnull、cython() MSVC 链路（LIB/INCLUDE、ec.lib、dummy m.lib、短 TMP），cython() 实测可用。")
        done = True
t = chr(10).join(out)
anchor = "- **SageSpoofInOut（STATUS 61）**"
pit = ("- **cython()（STATUS 62）**：MSVC 链路需要 env LIB/INCLUDE 指向 <env>\\Library\\{lib,include}，ec.lib 安装到 Library\\lib，创建 dummy m.lib（-lm），并把 TMP/TEMP 缩短到 D:\\t 以免 distutils 嵌套路径超长。" + chr(10)
       + "- **timeit（STATUS 62）**：sage_timeit.py 原用 open('/dev/null')，Windows 上会失败并在 finally 里 close 掉 doctest 的 stdout 捕获；已改 os.devnull。" + chr(10))
if anchor in t and "cython()（STATUS 62）" not in t:
    t = t.replace(anchor, pit + anchor, 1)
    print("pitfalls added")
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("HANDOFF updated, bullet:", done)
