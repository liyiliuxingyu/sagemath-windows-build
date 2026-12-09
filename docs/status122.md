## 122. Round 6: T79 complete - all English manuals rebuilt with plots

- run_t79_build.bat rebuilt all buildable English manuals with
  SAGE_DOCS_PLOTS=1: a_tour_of_sage, constructions, developer, faq,
  installation, prep, reference, thematic_tutorials, tutorial
  (BATCH_FAILURES 0 []).
- Plot embedding verified in the generated LaTeX sources:
  thematic_tutorials 68, prep 18, developer 2, a_tour_of_sage 2,
  constructions 1 (calculus-1 plot); faq/installation/reference/tutorial have
  no plot directives.
- PDF sizes: a_tour_of_sage 134,912 B; constructions 559,183 B (+ calculus-1);
  developer 1,188,528 B; faq 247,256 B; installation 340,141 B;
  prep_tutorials 989,598 B; reference 60,991 B (+ spkg 3,876,455 B);
  thematic_tutorials 4,591,544 B (+ 6 generated plot PDFs); tutorial
  644,678 B.
- Bilingual report T79_PLOT_PDFS.md / .zh-CN.md (indexed).
- With this the task board is **87/87 complete** for T51-T85.
