# T79 - 带图英文手册 PDF

中文翻译版。英文原版：[T79_PLOT_PDFS.md](T79_PLOT_PDFS.md)。

`run_t79_build.bat` 以 `SAGE_DOCS_PLOTS=1` 与 `SAGE_DOCBUILD_SKIP_SOURCES=1` 串行
重建全部可构建的英文手册（单个 Sage 进程）。结果：**BATCH_FAILURES 0 []**、T79_DONE。

## 已构建手册（PDF 证据）
| 手册 | PDF | 大小 |
|---|---|---|
| en/a_tour_of_sage | a_tour_of_sage.pdf | 134,912 B |
| en/constructions | constructions.pdf（+ calculus-1.pdf） | 559,183 B |
| en/developer | developer.pdf | 1,188,528 B |
| en/faq | faq.pdf | 247,256 B |
| en/installation | installation.pdf | 340,141 B |
| en/prep | prep_tutorials.pdf | 989,598 B |
| en/reference | reference.pdf（+ spkg.pdf） | 60,991 B / 3,876,455 B |
| en/thematic_tutorials | thematic_tutorials.pdf（+ 6 个生成图 PDF） | 4,591,544 B |
| en/tutorial | sage_tutorial.pdf | 644,678 B |

## 图片嵌入证据（生成 LaTeX 中 \sphinxincludegraphics 次数）
| 手册 | 次数 |
|---|---|
| a_tour_of_sage | 2 |
| constructions | 1（calculus-1 图） |
| developer | 2 |
| prep | 18 |
| thematic_tutorials | 68 |
| faq / installation / reference / tutorial / website | 0（这些手册本身没有绘图指令） |

## 说明
- 带图构建需要外部工具（graphviz、ffmpeg、imagemagick、pdftocairo 等），由 port 的 winports 目录提供。
- ja/zh tutorial 已在 T64 构建：tutorial-jp.pdf 244,882 B、sage_tutorial.pdf 328,549 B。
- 日志：t79_build.log
