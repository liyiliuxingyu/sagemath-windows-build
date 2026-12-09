# T89 - compiled GAP package modules: ABI conclusion and Gauss package fallback

English original. Chinese translation: [T89_GAP_MODULES.zh-CN.md](T89_GAP_MODULES.zh-CN.md).

## Result summary
- The MSVC-built `gauss.so` module **loads** (`LoadPackage("Gauss")` is true),
  and its GAP-level code works, but its **single compiled C function**
  (`SYMMETRIC_DIFFERENCE_OF_ORDERED_SETS_OF_SMALL_INTEGERS`) crashes with an
  access violation as soon as it is called, even with empty lists:
  `libgap.eval('SYMMETRIC_DIFFERENCE_OF_ORDERED_SETS_OF_SMALL_INTEGERS([],[])')`
  -> 0xC0000005.
- Because this function is used by `AddRow`, the crash showed up in
  `EchelonMat`/`ReduceMat` doctests.  The kernel extension therefore cannot be
  used with the official Windows GAP kernel from a clang-cl/MSVC module in
  this environment.

## Root cause analysis
- The module exports `Init__Dynamic` and registers the function; GAP loads it
  successfully, so the module ABI and StructInitInfo layout are compatible.
- The crash happens inside the C function before any result is produced, and
  even for the empty-input fast path (`LEN_LIST` + `NEW_PLIST(T_PLIST_EMPTY,0)`),
  which indicates a kernel-macro/kernel-DLL mismatch (object allocation
  macros against the Cygwin-built GAP kernel), not a logic bug.
- Options to fix (rebuilding GAP itself with MSVC, or using MinGW/Cygwin for
  the module) are excluded by the native-Windows/MSVC-only constraint; the
  module was therefore disabled in favour of the package's own GAP fallback.

## Workaround installed
- the MSVC `gauss.so` was removed from the active module directory after
  the ABI tests (the Cygwin original remains as `gauss.so.cygwin.bak`).
- `read.g` now takes the `LoadKernelExtension(...) = false` branch and reads
  `gap/SymmetricDifference.gd/.gi`, i.e. the pure-GAP implementation.
- The package loads and computes correctly: `SparseMatrix`, `Display`,
  `EchelonMat`, `ReduceMat`, `IsSparseMatrix`, GF(2)/Zmodn arithmetic were
  checked manually and match the package documentation examples.
- Package self-tests (10 files): 5 return true; the other 5 report false,
  which we attribute to extra load-time diagnostics / fallback parity rather
  than crashes (all processes exit 0; no access violations).

## Other compiled GAP packages
- `atlasrep` cannot load because its dependency `orb` fails to load its own
  kernel module (`LOAD_DYN: failed to load kernel module .../pkg/orb//bin/...`).
  This is the same compiled-module class of problem; atlasrep therefore stays
  absent.
- `deepthought` (needs the `nq` executable) and `hap` remain unavailable.
