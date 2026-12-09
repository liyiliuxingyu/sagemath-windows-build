p = r'D:\\sn\\singular-port\\HANDOFF.md'.replace(chr(92)*2, chr(92))
lines = open(p, encoding='utf-8').read().split(chr(10))
out = []
added = 0
for line in lines:
    out.append(line)
    if line.startswith('- **任务板执行（STATUS 45）**') and added == 0:
        out.append('- **任务板执行（STATUS 46）**：修复 MESONPY_EDITABLE_SKIP（activate.d）避免 editable finder 自动跑 meson compile 卡死导入；T11 结论——6 个 matrix 变体/峰模块均依赖 linbox/fflas/givaro（matrix_cyclo_dense FLINT-only 能编译但 import 仍经 misc.pyx 需要 matrix_rational_sparse），并入 T13；T20 PDF 改为 CHUNK=1 重启。')
        added += 1
t = chr(10).join(out)

# add item 8 in section 五 before section 六
anchor = '## 六、重要移植经验/踩坑'
if anchor in t:
    item = '8. 可选库栈：matrix_modn_dense_float/double、matrix_rational_sparse、matrix_cyclo_dense、polynomial_zz_pex、padic_relaxed_element 均阻塞在 linbox/fflas-ffpack/givaro（T13）；matrix_cyclo_dense 已用 FLINT-only deps 编译出 pyd，但 import 链仍需 matrix_rational_sparse。' + chr(10) + chr(10)
    t = t.replace(anchor, item + anchor, 1)
    print('section 5 item 8 added')

# pitfall about MESONPY_EDITABLE_SKIP
anchor2 = '- **meson-python editable 新增 .py 模块**'
if anchor2 in t:
    pit = '- **editable finder 自动重建要禁用**：meson-python 的 path hook 会自动跑 meson compile（即使已构建完），在 4GB 机器上可能卡死导入；activate.d 已设 MESONPY_EDITABLE_SKIP=D:\\\\sn\\\\sage-10.10\\\\build\\\\cp312，重建统一走 run_fullbuild.bat/reconfigure.bat。' + chr(10)
    t = t.replace(anchor2, pit + anchor2, 1)
    print('pitfall added')
open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
print('HANDOFF updated; added:', added)
