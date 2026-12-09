p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "原生 libgap 端到端可用" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 85，里程碑）**：原生 MSVC libgap 端到端可用——libgap.dll 成功 GAP_Initialize + GAP_EvalString（1+2/Factorial(10)/Length([1,2,3]) 均返回），gap.exe 可完整加载 GAP 库。关键修复：SIZEOF_LONG→4（LLP64，修 integer.c __builtin_clzl 截断导致的 GaloisField 无限递归）、popcountll、readline 空实现注册、sage.gaprc 禁用 autoload 包、/STACK:67108864。下一步重建 Sage 的 sage.libs.gap 扩展模块并跑 T02/T03，详见 STATUS §85。" + chr(10)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
