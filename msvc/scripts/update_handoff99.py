p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
bullet = '- **残余任务板（STATUS 99，goal 轮1）**：新建 T49–T59 九项残余任务并开始执行。T49 check_final 重写（逐项超时/增量输出/结果 JSON/内存守卫，原挂起=无超时+内存 0.2-1.3GB 压力下 Sage 导入 25-130s，symbolic/special_functions/matrix_zz 出现 0xC0000409）；T50 根因——factory 用 /DHAVE_NTL 构建而 libpolys/clapsing、Singular、kernel 等消费者未定义 HAVE_NTL/HAVE_FLINT，直接 C++ 测试（无 HAVE_NTL）对 A*B^2 返回不可约；改 clapsing 后 factorize 变为 >14min 未完成且 import sage.all 崩溃 0xC0000409，已用备份恢复 DLL 并验证环境正常，下一步需全消费者一致重编或反向一致；T51 doctest 基线驱动 run_doctest_baseline.py 写好并在 prandom.py 验证通过，发现 python -m sage.doctest 用 PIPE 输出会 0xC0000409，改文件重定向绕过。**'
if 'STATUS 99' not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('HANDOFF updated')
else:
    print('already present')