p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
bullet = '- **新残余任务板 T58–T70 + 双语文档（STATUS 106，新 goal 轮1）**：按 P0/P1/P2 建立 13 项任务（T58 doctest 失败修复、T59 全库基线、T60 factory 根治、T61 maxima、T62 GAP 动态模块、T63 linbox/givaro/fflas、T64 PDF 收尾、T65 小库、T66 打包、T67 性能、T68 重试/限制、T69 CI、T70 双语）。**双语文档体系已建成**：README/USAGE/ENVIRONMENT/LIMITATIONS/PORT_BUILD/BATCH_STRATEGY/HANDOFF/STATUS/TASKS_REMAINING/CAPABILITY_MATRIX 均有英文原版+中文翻译，索引 BILINGUAL_INDEX.md；规则：新增文档必须双语并登记。T59 已启动 batch3（src/sage/rings 372 文件，后台续跑）。'
if '新残余任务板 T58–T70' not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('HANDOFF updated')
else:
    print('already present')