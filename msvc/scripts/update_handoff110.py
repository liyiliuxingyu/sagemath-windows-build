p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
bullet = '- **轮4（STATUS 110）**：T63 完成（linbox/givaro/fflas 源码下载+评估：autotools 无 MSVC，L+ 不移植，文档 LINBOX_PORT_ASSESSMENT）；T65 完成（SnapPy pip 安装成功；能力矩阵 **139/106/33/0**）；T66 完成（打包评估+portable_sage.bat）；T67 完成（run_verify 自动重打 editable-loader 补丁；doctest 驱动单实例锁防缓存竞态；CI 文件重定向）；T69 完成（ci_check.py/run_ci.bat，实测 CI PASS）。T64：TinyTeX 已解压，tlmgr 正在安装 platex/CJK 包（~1150/2535），latexmk_lite 已支持 platex→dvipdfmx。T59 batch3 继续后台。'
if '轮4（STATUS 110' not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('HANDOFF updated')
else:
    print('already present')