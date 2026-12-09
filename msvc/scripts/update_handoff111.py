p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
bullet = '- **轮6（STATUS 111）**：T64 完成——TinyTeX 安装 platex/uplatex/collection-langjapanese/chinese/xetex/gnu-freefont；latexmk_lite 支持 pLaTeX/uLaTeX（DVI→dvipdfmx），builders.py 的 `\pdfmapfile` 用 `\ifdefined` 保护；**ja/tutorial (244KB, upLaTeX) 与 zh/tutorial (328KB, XeLaTeX+xeCJK) PDF 均成功**。T68 完成（重试 24→8 + FLINT 回退，已验证 50/50 正确、p2 分解成功、gap.py 全过）。T59 batch3 继续后台。注意：文档构建必须串行（并发 Sage 会因 ~/.sage/cache 冲突崩溃）。'
if '轮6（STATUS 111' not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('HANDOFF updated')
else:
    print('already present')