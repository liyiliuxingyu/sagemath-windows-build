p = r"D:\sn\singular-port\HANDOFF.md"
t = open(p, encoding="utf-8").read()
if "STATUS 84" not in t:
    t = t.rstrip() + chr(10) + "- **任务板执行（STATUS 84）**：原生 GAP 启动修复两大 bug——(1) blister.c 的 COUNT_TRUES_BLOCK 在 LLP64 下用 popcountl（long=32 位）截断 64 位 flags，改用 popcountll 后越过 lib/type.g 的失败；(2) sysfiles.c 增加无 readline 时的 BINDKEYSTOGAPHANDLER/READLINEINITLINE/BINDKEYSTOMACRO 空实现并注册。原生 gap.exe 现已能深度加载 GAP 库，最后以 0xC00000FD（栈溢出）退出，下一轮继续排查；调试插桩（plist/opers/error/type.g）待清理，详见 STATUS §84。"
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("bullet appended")
else:
    print("already")
