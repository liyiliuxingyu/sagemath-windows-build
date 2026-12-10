## 67. T20 driver fix; T02 runtime blocked & disabled (2026-12-06)

### T20 PDF driver
- t20_pdf_all.py used to loop forever on the first failing manual (ca/intro
  crashes with 0xC0000005). It now records a failed set, skips failing docs
  and continues; at the end it logs the FAILED DOCS list.
- A path bug introduced while patching (a literal backspace in
  "\build_docs_batch.py") was fixed by using a forward-slash path
  ("D:/sn/singular-port/build_docs_batch.py").
- Driver restarted: it skips broken manuals (currently only 2/111 PDFs exist;
  ca/intro and friends crash in the PDF build, to be investigated later),
  records them as failed and keeps going.

### T02 GAP runtime: root cause confirmed, build disabled for now
- libgap import works (element import takes ~48 s), but calling
  libgap(1+2) hangs forever inside GAP_Initialize (faulthandler dump shows the
  call stuck in C); importing sage.all then crashed with 0xC0000005 because
  the GAP extension modules load libgap.dll.  Confirmed root cause: the
  official GAP 4.16.1 Windows build is MSYS2/Cygwin-based and cannot be
  initialized inside a native MSVC Python process.
- To protect the working Sage build, the GAP .pyd files built in STATUS 64
  (element, libgap, util, libgap_wrapper, group_element_gap, matrix_gap) were
  moved out of build/cp312 into D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap_built_pyd (backup of
  the artifacts).  sage.all imports again (about 240 s, slower than before
  because several imports now pass through failed optional imports).
- T02 therefore stays open with build artifacts ready; the runtime needs
  either a gap.exe subprocess interface (possible next step) or a native MSVC
  libgap built from GAP source (big project).

### Task board
- 29 of 34 completed.  Remaining: T02/T03 (GAP runtime), T05 (ECL broken),
  T28, T32 (both depend on the above).

### Next
- Investigate the T20 PDF failure for ca/intro (could recover most manuals).
- Try the gap.exe subprocess route for a minimal T02/T03 story, or evaluate an
  MSVC ECL rebuild from source for T05.
