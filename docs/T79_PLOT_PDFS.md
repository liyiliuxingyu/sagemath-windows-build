# T79 - plot-enabled English manual PDFs

English original. Chinese translation: [T79_PLOT_PDFS.zh-CN.md](T79_PLOT_PDFS.zh-CN.md).

`run_t79_build.bat` rebuilt all buildable English manuals with
`SAGE_DOCS_PLOTS=1` and `SAGE_DOCBUILD_SKIP_SOURCES=1` (serial, one Sage
process).  Result: **BATCH_FAILURES 0 []**, T79_DONE.

## Built manuals (PDF evidence)
| manual | PDF | size |
|---|---|---|
| en/a_tour_of_sage | a_tour_of_sage.pdf | 134,912 B |
| en/constructions | constructions.pdf (+ calculus-1.pdf) | 559,183 B |
| en/developer | developer.pdf | 1,188,528 B |
| en/faq | faq.pdf | 247,256 B |
| en/installation | installation.pdf | 340,141 B |
| en/prep | prep_tutorials.pdf | 989,598 B |
| en/reference | reference.pdf (+ spkg.pdf) | 60,991 B / 3,876,455 B |
| en/thematic_tutorials | thematic_tutorials.pdf (+ 6 generated plot PDFs) | 4,591,544 B |
| en/tutorial | sage_tutorial.pdf | 644,678 B |

## Image embedding evidence (\sphinxincludegraphics in generated LaTeX)
| manual | occurrences |
|---|---|
| a_tour_of_sage | 2 |
| constructions | 1 (calculus-1 plot) |
| developer | 2 |
| prep | 18 |
| thematic_tutorials | 68 |
| faq / installation / reference / tutorial / website | 0 (no plot directives in those manuals) |

## Notes
- Plot-enabled builds need external tools (graphviz, ffmpeg, imagemagick,
  pdftocairo, etc.) which are provided by the port's winports tree.
- Ja/zh tutorials were built earlier (T64): tutorial-jp.pdf 244,882 B,
  sage_tutorial.pdf 328,549 B.
- Log: t79_build.log
