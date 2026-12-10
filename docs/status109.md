## 109. Round 3: GAP dynamic modules implemented; SnapPy added; TeX Live in progress

### T62 GAP dynamic loading (implemented, limited by package binaries)
- GAP 4.16.1 source downloaded from GitHub (606 MB release tarball) to
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gsrc\gap-4.16.1`.
- Patched `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\modules.c`: `SyLoadModule` now has a
  `_WIN32` branch using `LoadLibraryA` + `GetProcAddress('Init__Dynamic')`;
  the `HAVE_DLOPEN` guards in `FuncIS_LOADABLE_DYN`, `FuncLOAD_DYN` and the
  workspace loader also accept `_WIN32`.
- Rebuilt `obj\modules.clang.obj` and re-linked `libgap.dll` + `gap.exe`
  (gap-msvc); the new `libgap.dll` (2087936 bytes) was copied over the stale
  copies next to every GAP-dependent pyd (old copies backed up as `.bak`).
- Verified: `LoadDynamicModule('.../hello_win.dll')` succeeds
  (`IsBound(HELLO_WORLD)` becomes true, the function executes), and normal
  GAP operations still work (Size(SymmetricGroup(5)) = 120).
- `LoadPackage('atlasrep')` now reaches the module loader
  (`LOAD_DYN: failed to load kernel module ... orb.so, LoadLibrary failed`
  instead of 'no support for dynamic loading'): the GAP Windows runtime
  ships Cygwin-built `.so` modules, which cannot be loaded by LoadLibrary.
- Attempted to rebuild the `orb` package module with MSVC from
  `gsrc/gap-4.16.1/pkg/orb/src/orb.c` (built `orb.so`, 30 KB) but loading
  it crashed GAP (0xC0000005) - package modules need per-package ABI work.
  The experimental module was renamed to `orb.so.msvc-crash` and the Cygwin
  original restored.
- Conclusion: dynamic-loading infrastructure is in place and verified on a
  compiled test module; compiled GAP *packages* still require MSVC rebuilds
  of each package module (documented limitation, future work).

### T65 SnapPy (snappy feature)
- pip (aliyun mirror) installed SnapPy 3.3.2 with win_amd64 cp312 wheels:
  `snappy`, `spherogram`, `FXrays`, `plink`, `snappy_manifolds`; `import
  snappy` succeeds.

### T64 TeX Live (in progress)
- Downloaded `install-tl-windows.exe` from the aliyun CTAN mirror; the
  installer is running in the background with a scheme-basic + langjapanese
  + langchinese profile (for pLaTeX/CJK PDF support).  No files installed
  yet at the time of writing.

### T59 baseline
- batch3 resumed and running in the background (resumable, latest todo 313
  for src/sage/rings).
