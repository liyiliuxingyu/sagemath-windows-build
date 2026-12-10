p = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\HANDOFF.md'
t = open(p, encoding='utf-8').read()
old1 = '# 3) 测试：写 py 脚本 + bat 激活环境运行（sage -t 在 Windows 不可用，见下）'
new1 = '# 3) 测试：写 py 脚本 + bat 激活环境运行；sage -t 现已支持串行模式（见下面说明）'
assert old1 in t
t = t.replace(old1, new1, 1)
old2 = '- **sage -t 不可用**（doctest forker 依赖 os.fork）：验证一律用自定义 Python 脚本（D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\singular-port\\test_*.py、final_verify.py）。'
new2 = '- **sage -t**：并行 forker 依赖 os.fork，Windows 上已改为进程内串行 forker（见 STATUS 40.4）；日常验证仍可用自定义 Python 脚本（test_*.py、final_verify.py）。'
if old2 in t:
    t = t.replace(old2, new2, 1)
    print('updated doctest pitfall line')
else:
    print('doctest pitfall line not found (pattern mismatch)')
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('done')
