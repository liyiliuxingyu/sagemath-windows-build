p = r'D:\sn\singular-port\HANDOFF.md'
t = open(p, encoding='utf-8').read()

# 1) add completed bullets at end of section 四
anchor = '- **全量文档构建完成**'
i = t.find(anchor)
assert i > 0
j = t.find('\n\n', i)
assert j > i
extra = '''
- **第二批收尾（STATUS 40–41，2026-12-05）**：
  - **graphviz dot**：从 conda-forge 解包（不装 conda 环境）到 D:\\sn\\winports\\graphviz，PATH 由 activate.d\\zz_offline_tools.bat 提供；dot/SVG/PNG/PDF 渲染正常，sage.features.graphviz.dot() = True。
  - **本地 MathJax**：MathJax 3 资源（PyPI sphinx-mathjax-offline wheel）装到 <env>\\share\\mathjax，offline_mathjax.py 把 1402 个 HTML 页面改为相对本地路径，0 个页面再引用 CDN。
  - **最小 LaTeX / PDF**：conda-forge miktex 24.4 portable 解包到 D:\\sn\\winports\\tex-alt（pdflatex/lualatex/dvipng/bibtex/makeindex），latexmk/xindy 用 Python 版 latexmk_lite.py 替代并给 builders.pdf 打补丁；en/faq PDF 构建成功（pdf\\en\\faq\\faq.pdf，351 KB）。
  - **Windows doctest**：sage -t 走进程内串行 forker（forker.dispatch 在 win32 强制 serial、cli.py 增加 -t 入口、__main__.py 的 HOME 回退、external.py 的 sys 导入修复）；doctest_demo.py 3 测试全过，真实模块可跑（GAP 缺失导致的 18 个失败是已知限制）。
  - **glucose-syrup**：pthreads-win32 解包到 D:\\sn\\winports\\pthreads；修补 rlimit/getrusage 后 MSVC 构建 glucose-syrup.exe 并安装到 env\\Library\\bin，SAT/UNSAT 与 Sage GlucoseSyrup 均验证通过。
  - **4d reflexive polytopes**：从 mirrors.aliyun.com 镜像下载 polytopes_db_4d-1.0.spkg（9.24GB），解压后把 Hodge4d 装到 <env>\\share\\reflexive_polytopes；polytopes_db_4d feature = True，Reflexive4dHodge(1,101) 可用（palp_database 增加 win32 terminate 补丁）。'''
t = t[:j] + '\n' + extra.rstrip('\n') + t[j:]

# 2) rewrite section 五
start = t.find('## 五、遗留问题 / 下阶段目标')
end = t.find('## 六、')
assert start > 0 and end > start
new5 = '''## 五、遗留问题 / 下阶段目标
1. GAP 仍缺失：sage.libs.gap / sage.groups.perm_gps.permgroup 导入失败，依赖置换群的 doctest 与功能不可用（这是本 port 的已知限制，不是 doctest runner 的问题）。
2. 可选：把 sage/all.py 逐步换回上游版本；sage.interfaces.process（POSIX-only Cython）未构建（PALP 已用本地 terminate 补丁绕过）；可继续补其他可选组件 stub。
3. doctest：Windows 上只有串行 forker（无并行、无 per-file timeout）；sage -t 可用了，但全量 sage -t src/sage 运行时间会很长。
4. PDF 文档目前只构建了 en/faq；其余手册可用 build_docs_batch.py pdf <manual> 逐本构建。laTeX 索引由 makeindex 生成（无 xindy）。
5. HTML 文档重建后需要重跑 offline_mathjax.py（build_docs_batch.py 仍带 --use-cdns）。
6. 备注：I.groebner_basis(proof=False) 不是 Sage 支持的调用（无算法接受 proof 参数），与 Windows 移植无关。
7. 已装 4d polytopes 数据约 10.8GB 在 <env>\\share\\reflexive_polytopes\\Hodge4d，注意磁盘占用。

'''
t = t[:start] + new5 + t[end:]

# 3) add pitfalls in section 六
anchor2 = '- **文档工具链 Windows 修复**（STATUS 32）'
assert anchor2 in t
pit = '''- **第二批工具链经验（STATUS 40–41）**：conda-forge 包可用 `conda_fetch.py` 递归解析依赖后解包到独立目录（graphviz/pthreads-win32/miktex/perl）；MathJax 用 PyPI sphinx-mathjax-offline wheel；MiKTeX portable 的 lualatex 在本包集合里会遇到 polyglossia/babel 版本不匹配 → 用 pdflatex；latexmk/xindy 是 Perl 脚本，用 Python 版 latexmk_lite.py（多次 pdflatex + makeindex）替代；sage -t 在 Windows 用进程内串行 dispatcher（无 fork），需要 cli -t 入口与 forker.dispatch 的 win32 强制 serial；pthreads 用 conda-forge pthreads-win32（MSVC 兼容）；4d spkg 用 mirrors.aliyun.com（~6-7 MB/s）而不是 ftp.sparcs.org。\n'''
t = t.replace(anchor2, pit + anchor2, 1)

# 4) rewrite prompt section 七 body
old_prompt_start = t.find('## 七、新会话首次提示词（直接粘贴）')
old_prompt_end = t.find('## 八、')
assert old_prompt_start > 0 and old_prompt_end > old_prompt_start
new7 = '''## 七、新会话首次提示词（直接粘贴）
    项目交接：请先读 D:\\sn\\singular-port\\HANDOFF.md 与 D:\\sn\\singular-port\\STATUS.md（尤其 34–41 节）。
    P0–P2、Singular CLI/pexpect、TOPCOM、全量 HTML 文档、离线工具链（graphviz/MathJax/MiKTeX PDF）、Windows sage -t 串行 forker、
    glucose-syrup、4d reflexive polytopes 均已完成；验证用 cmd /c D:\\sn\\singular-port\\run_final_verify.bat（当前 ALL CHECKS PASSED）。
    剩余可选事项：GAP 缺失导致置换群不可用、sage/all.py 回归上游、全量 PDF 文档、并行 doctest。
    沿用现有流程：run_fullbuild.bat 增量构建、D:\\sn\\winports\\build 原生库、msvc_compat.h 兼容头；禁止用 mamba/conda 安装依赖。

'''
t = t[:old_prompt_start] + new7 + t[old_prompt_end:]

# 5) add verification commands section 八
anchor3 = 'cmd /c D:\\sn\\singular-port\\build_docs_tutorial.bat   :: 构建 en/tutorial 文档'
assert anchor3 in t
extra_cmds = '''python -c \"from sage.features.graphviz import dot; print(dot().is_present())\"
    python -c \"from sage.features.databases import DatabaseReflexivePolytopes as D; print(bool(D('polytopes_db_4d').is_present()))\"
    python D:\\sn\\singular-port\\offline_mathjax.py        :: 文档重建后恢复本地 MathJax
    python D:\\sn\\singular-port\\build_docs_batch.py pdf en/faq   :: 构建 PDF（需 MiKTeX）
    sage -t D:\\sn\\singular-port\\doctest_demo.py          :: Windows doctest 冒烟测试
    '''
t = t.replace(anchor3, anchor3 + '\n    ' + extra_cmds.rstrip('\n'), 1)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('HANDOFF updated; lines:', t.count(chr(10)) + 1)
