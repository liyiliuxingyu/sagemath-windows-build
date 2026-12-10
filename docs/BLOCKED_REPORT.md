# Blocked tasks report: T02 / T03 / T28 (native-Windows port)

Date: 2026-12-06
Status: 31 of 34 board tasks completed.  T02, T03 and T28 remain blocked by
the same root cause.

## Root cause

The official GAP Windows distribution (gap-4.16.1-x86_64.exe, installed under
C:\Program Files\GAP-4.16.1 and copied to D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap) is built on
MSYS2/Cygwin.  dumpbin shows:

    libgap.dll dependencies: cygwin1.dll, cyggmp-10.dll, cygreadline8.dll,
                             cygz.dll, cyggcc_s-seh-1.dll, KERNEL32.dll
    gap.exe     dependencies: libgap.dll, cygwin1.dll, KERNEL32.dll

Loading libgap.dll into the native MSVC Python process succeeds (imports and
symbol resolution work; sage.libs.gap.element imports in ~48 s), but the first
libgap call spins forever inside GAP_Initialize (faulthandler dump shows the
Python thread stuck in the C call).  Importing sage.all while the GAP .pyd
modules are installed crashes with 0xC0000005.  Cygwin DLLs are not supported
inside a native (non-Cygwin) process, which explains both symptoms.

## T02: GAP Cython bindings

- Build phase COMPLETED: import library generated from the 1598 libgap.dll
  exports, GAP headers adapted (MSVC stack-frame branch in libgap-api.h,
  /FI gap_msvc_compat.h with GCC attribute/endianness/posix-signal shims,
  dlfcn/unistd shims), meson Windows gap dependency wired in.
  Artifacts built: element/libgap/util.pyd, libgap_wrapper.pyd,
  group_element_gap.pyd, matrix_gap.pyd.
- Runtime phase BLOCKED: GAP_Initialize hangs in-process (see above).
  The .pyd files were moved to D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap_built_pyd so that the
  normal Sage build keeps working.
- Acceptance ("modules import successfully") is therefore not met in the
  sense that matters (functional import); the import itself works only up to
  the first libgap call.

## T03: permutation groups

Depends on T02.  Sage's permutation-group subsystem wraps libgap objects, so
it cannot be restored without a working libgap.

## T28: upstream sage/all.py

Depends on T02: upstream all.py star-imports the permutation-group modules and
other GAP-dependent modules.  With the GAP extension modules disabled the
upstream all.py cannot be imported; the current (custom) all.py remains in
place.

## Possible future work

1. Build a native MSVC libgap from the GAP sources (the installer ships the
   GAP source tree under runtime\opt\gap-4.16.1\src).  This is a large
   project (GAP kernel is POSIX-oriented; configure-generated headers).
2. Run GAP as a gap.exe subprocess (Sage's sage.interfaces.gap pexpect path,
   with the ConPTY/WindowsSpawn infrastructure from T08/T09).  This can give a
   working "gap" command interface but cannot restore in-process libgap (and
   hence not T03 or T28).
3. Ask upstream GAP for a native Windows libgap build, or use a Cygwin-hosted
   Python/Sage (different architecture).

## Evidence files

- STATUS 63 (GAP installer acquisition & prototype)
- STATUS 64 (T02 build; libgap.lib; runtime hang)
- STATUS 67 (gap .pyd backed up; sage.all restored)
- libgap_deps.log (dumpbin output)
- T01_GAP_PLAN.md
