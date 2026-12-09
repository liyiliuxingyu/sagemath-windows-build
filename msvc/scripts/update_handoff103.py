p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
bullet = '- **轮3（STATUS 103）**：T52 完成（MiKTeX hyph-utf8 + french.ldf 回退 → fr/tutorial、fr/a_tour_of_sage PDF；en/constructions SAGE_DOCS_PLOTS=1 带图 PDF 验证；ja/zh 需 pLaTeX/MiKTeX 无此引擎，记录限制）；T53 完成（GAP 动态模块不支持：无 dynl.c/HAVE_DLOPEN；纯 GAP 包可 LoadPackage，atlasrep 报 no support for dynamic loading）；T54 完成（linbox/givaro/fflas 无 win-64 conda 包、无源码，L 级不移植）；T55 完成（**lrslib 移植成功**：conda-forge win-64 解包 lrs.exe/libLRS，feature lrslib=True）；T57 完成（新增 ENVIRONMENT.md 关键补丁清单 + run_verify.bat 一键验证；并发 Sage 进程会竞争 ~/.sage/cache，重任务需串行）。T51 doctest 批次 1 仍在跑。'
if 'STATUS 103' not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('HANDOFF updated')
else:
    print('already present')