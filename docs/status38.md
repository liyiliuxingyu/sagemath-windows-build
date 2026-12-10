## 38. Documentation build pipeline + progress (2026-12-05, running)

### Pipeline
The full docs build runs the official sage_docbuild driver in batched Python
processes (one Sage import per chunk) instead of invoking one Meson target per
document (~2-4 min Sage import each):
- build_docs_batch.py builds a chunk of documents (one process),
- build_docs_master.py runs chunks of a document list,
- build_docs_full.bat: bootstrap-docs.py once, then inventory for the 81
  reference sub-manuals, inventory for the 31 main documents, then HTML for
  both groups (chunk sizes 40 for inventory, 20 for HTML).
Flags per document: --use-cdns --no-prune-empty-dirs --no-plot --keep-going.
Logs and resume instructions: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_build\PROGRESS.md,
full2.log, inventory_batch.log, html_batch.log. Output:
D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc\{inventory,html}.

### Windows portability patches needed by the docs build
- sage_docbuild/builders.py get_module_docstring_title: some modules on this
  port expose a callable/None 'doc' attribute instead of a str docstring
  (e.g. under sage.combinat), which crashed the inventory builder with
  'function' object has no attribute 'find'; now falls back to an empty title.
- sage/parallel/map_reduce.py: module-level multiprocessing context was always
  'fork' (POSIX-only); on Windows use 'spawn' (at least importable).
- sage/doctest/external.py, sage/doctest/forker.py: module-level
  multiprocessing.set_start_method('fork', force=True) raises ValueError on
  Windows; guarded with sys.platform != 'win32' (doctest modules can be
  imported, which the reference/doctest docs need; doctesting itself remains
  unsupported on Windows).

### Progress at 2026-12-05 10:35
- reference inventories: chunk 1/3 finished 40/40 (3 failures to rerun:
  reference/combinat, reference/parallel, reference/doctest - all three are
  fixed by the patches above and will be rebuilt in the failure pass),
  chunk 2/3 in progress (reference/groups needed 390 s, interfaces next).
- Early failures observed and their status:
  * reference/combinat - fixed (builders.py), rerun needed
  * reference/parallel - fixed (map_reduce.py), rerun needed
  * reference/doctest - fixed (doctest/external.py+forker.py), rerun needed
  * reference/interfaces - sage.libs.ecl is not available in this build
    (GAP/Maxima stubs); expected limitation of the docs, to be recorded.
- reference/manifolds and other plot-heavy manuals build fine with --no-plot.
- Memory: the docs process grows to ~0.8-1.8 GB per 40-document chunk and is
  restarted for every chunk; the machine is otherwise tight (4 GB total), so
  other Sage-heavy work should not run while the doc build is active.

### Next
Continue the running build (inventory reference chunk 2/3, chunk 3/3, main
inventory, then HTML). Afterwards rebuild the failed documents in a separate
pass, collect final statistics and replace this section.
