## 36. Full documentation build - RUNNING (2026-12-05, state record)

Started: 2026-12-05 09:1x (job pwsh-5b3f12d4519a4fab).
Script: cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_docs_full.bat
Detail/progress: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_build\PROGRESS.md and
D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_build\full2.log.

Batched driver: build_docs_batch.py builds up to 40 documents per Python
process (one Sage import per chunk), build_docs_master.py runs the chunks;
tools/bootstrap-docs.py generates the documentation sources once; each
document is built by the official src/build-docs.py driver with
--use-cdns --no-prune-empty-dirs --no-plot --keep-going.
Order: inventory for reference sub-manuals (81), inventory for main
documents (31), HTML for reference, HTML for main.
Output: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc\{inventory,html}.

Early progress: reference/references, reference/spkg, reference/manifolds
(with --no-plot), reference/algebras inventories OK (~60-90 s each after
the first).  This section is to be replaced by the final statistics when the
build finishes.
