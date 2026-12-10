import os

def append(path, text):
    cur = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    first = text.strip().split("\n")[0].strip()
    if first and first in cur:
        print("already:", os.path.basename(path))
        return
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write("\n" + text + "\n")
    print("appended:", os.path.basename(path))

env_en = """
### Japanese / Chinese PDF manuals (T64)

- TinyTeX 1 (Windows) is installed at D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\tinytex; tlmgr added
  platex, uplatex, jsclasses, collection-langjapanese, collection-langchinese,
  collection-xetex, and gnu-freefont (FreeSerif/FreeSans/FreeMono).
- latexmk_lite.py now supports pLaTeX/uLaTeX: with SAGE_LATEX_ENGINE=platex or
  uplatex it runs the engine passes and converts the DVI to PDF with dvipdfmx.
- The Windows LaTeX preamble injection in sage_docbuild/builders.py now guards
  the pdfTeX-only fontawesome map command with \\ifdefined\\pdfmapfile.
- Built successfully: ja/tutorial (244 KB, upLaTeX+dvipdfmx) and zh/tutorial
  (328 KB, XeLaTeX + xeCJK with gnu-freefont fonts).
- Chinese manuals need the gnu-freefont TeX Live package for the Sphinx default
  FreeSerif/FreeSans fonts; Japanese manuals need upLaTeX + jsclasses.
"""

env_zh = """
### 日语/中文 PDF 手册（T64）

- 已安装 TinyTeX 1（Windows）到 D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\tinytex；通过 tlmgr 安装 platex、
  uplatex、jsclasses、collection-langjapanese、collection-langchinese、
  collection-xetex、gnu-freefont（FreeSerif/FreeSans/FreeMono）。
- latexmk_lite.py 已支持 pLaTeX/uLaTeX：设置 SAGE_LATEX_ENGINE=platex 或 uplatex 时
  运行引擎多遍并用 dvipdfmx 把 DVI 转成 PDF。
- sage_docbuild/builders.py 的 Windows LaTeX 前导注入已用
  \\ifdefined\\pdfmapfile 保护 pdfTeX 专用的 fontawesome 映射命令。
- 已成功生成：ja/tutorial（244KB，upLaTeX+dvipdfmx）、zh/tutorial（328KB，
  XeLaTeX + xeCJK + gnu-freefont 字体）。
- 中文手册需要 TeX Live 的 gnu-freefont 包（Sphinx 默认 FreeSerif/FreeSans 字体）；
  日语手册需要 upLaTeX + jsclasses。
"""

lim_en = """
### Update (T64): Japanese and Chinese PDFs now build

The ports now build Japanese (upLaTeX + dvipdfmx) and Chinese (XeLaTeX/xeCJK +
gnu-freefont) PDF manuals with the bundled TinyTeX installation; see
ENVIRONMENT.md for the toolchain.  Building all manuals with plot directives
is still a machine-time intensive optional step.
"""

lim_zh = """
### 更新（T64）：日语和中文 PDF 已可构建

本 port 现在可以生成日语（upLaTeX + dvipdfmx）和中文（XeLaTeX/xeCJK +
gnu-freefont）PDF 手册，使用随附的 TinyTeX；工具链见 ENVIRONMENT.md。
带图指令的全部手册构建仍是机器时间密集的可选步骤。
"""

append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ENVIRONMENT.md", env_en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ENVIRONMENT.zh-CN.md", env_zh)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.md", lim_en)
append(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\LIMITATIONS.zh-CN.md", lim_zh)
