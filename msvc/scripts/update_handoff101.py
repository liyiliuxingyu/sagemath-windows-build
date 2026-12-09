p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
bullet = '- **重要性能修复（STATUS 101，goal 轮2）**：meson-python editable loader 在 skip-rebuild 路径每次 import 重读/解析 install plan（~170ms/模块），导致 `import sage.all` ~250s、doctest/PDF 奇慢并出现 0xC0000409 超时假象；已在 `_sagemath_editable_loader.py` 加 `_skip_rebuild_tree()` lru_cache，`import sage.all` 降到 **7s**；补丁脚本 `D:\\sn\\singular-port\\patch_editable_loader.py`（重装 editable hook 后需重跑）。**T49/T56 完成**：check_final 30/31 通过、118.6s（唯一失败=缺外部 maxima 程序）；T56 压测 50 轮 symbolic+maxima_lib 稳定，无 ECL abort。T51 doctest 基线批次运行中；T52 法语 PDF 安装 hyph-utf8 后重建中。'
if 'STATUS 101' not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('HANDOFF updated')
else:
    print('already present')