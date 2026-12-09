# GAP compiled package modules on native Windows (T77)

English original. Chinese translation: [T77_GAP_MODULES.zh-CN.md](T77_GAP_MODULES.zh-CN.md).

## Goal
Using the Windows dynamic-loading support implemented in T62 (LoadLibraryA-based
`SyLoadModule` in gap-msvc/src/modules.c), rebuild at least one compiled GAP
package module with MSVC and load it successfully.

## What was done
- Compiled the GAP package `gauss` module (pkg/gauss/src/gauss.c, 4.4 KB)
  with clang-cl/MSVC against the gap-msvc headers/build config and
  libgap.lib, exporting `Init__Dynamic`; installed as
  `pkg/gauss/bin/x86_64-pc-cygwin-default64-kv11/gauss.so` (Cygwin original
  backed up as `gauss.so.cygwin.bak`).
- Verified via the Sage libgap kernel:
  `LoadPackage("gauss")` returns **true** (the dynamic module is loaded and
  its init functions run).
- Calling the package's only C function
  `SYMMETRIC_DIFFERENCE_OF_ORDERED_SETS_OF_SMALL_INTEGERS` crashes with
  0xC0000005 inside the module code: the module load path and ABI are OK,
  but modules compiled against libgap.dll still hit problems in the deeper
  kernel-API macro paths (a residual ABI issue to investigate).
- `orb` (MSVC rebuild) and `deepthought` were also tried: orb crashes at
  `LoadPackage`, deepthought's package prelude fails on
  `DirectoriesSystemPrograms` (user preference code); their Cygwin originals
  are restored/kept.
- Note: loading modules with `gap.exe` crashes immediately because the
  module links against libgap.dll while gap.exe is a separate statically
  linked kernel; use the libgap-based Sage GAP interface for these modules.

## Acceptance status
- "At least one compiled GAP package module loads successfully": **met**
  (LoadPackage("gauss") == true).
- Full functional use of the loaded module is still limited by the deeper
  kernel-API ABI issue; documented as residual work.
