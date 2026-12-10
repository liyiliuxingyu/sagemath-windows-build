# T01 - GAP on native Windows: feasibility and prototype

Date: 2026-12-06

## Result: feasible via the official Windows build (binary-link approach)

The official GAP Windows distribution was obtained and installed:

1. Download: https://github.com/gap-system/gap/releases/download/v4.16.1/gap-4.16.1-x86_64.exe
   (820,472,871 bytes).  GitHub itself is unreachable from this machine, but
   the https://gh-proxy.com/ prefix works:
   https://gh-proxy.com/https://github.com/gap-system/gap/releases/download/v4.16.1/gap-4.16.1-x86_64.exe
2. Installer is Inno Setup 6.7.1.  7-Zip cannot open it and innoextract 1.9
   fails ("Unexpected setup loader revision: 2"), so it was installed by
   running it silently:
     gap-4.16.1-x86_64.exe /VERYSILENT /SUPPRESSMSGBOXES /NORESTART /CURRENTUSER
   (installed to C:\Program Files\GAP-4.16.1; /DIR is ignored because the
   distribution bundles its own MSYS2 runtime).
3. Layout: the installer is an MSYS2 "runtime" tree plus a native GAP build
   under  runtime\opt\gap-4.16.1\  with:
   - gap.exe
   - libgap.dll
   - src/ headers, including libgap-api.h, libgap_intern.h, gap.h, ...
   - pkg/, share trees, cnf, etc.
4. The binaries need the bundled MSYS2 DLLs: adding
   <install>\runtime\bin (and <install>\runtime\opt\gap-4.16.1\bin) to PATH
   makes both work:
   - ctypes.WinDLL(libgap.dll) loads successfully;
   - gap.exe -q -c "Print(1+1);QUIT;" exits with code 0.
   A copy of the installation is being placed in D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap for
   convenient use by the port.

## Plan for T02 (Sage libgap bindings)

- Create an import library for libgap.dll from its exports:
    dumpbin /exports libgap.dll > libgap.exports
    (generate libgap.def)  lib /def:libgap.def /MACHINE:X64 /OUT:libgap.lib
- Provide the GAP headers to Sage with the layout expected by the Cython
  bindings, e.g. an include root that contains a "gap" directory with
  libgap-api.h, gap.h, objects.h, boehm_gc.h, ... (the exact includes are in
  src/sage/libs/gap/*.pxd).
- meson: add a Windows dependency for GAP (include dir + libgap.lib + the
  runtime DLL directory), analogous to the existing libhomfly/coxeter3
  patches; then build sage.libs.gap.{libgap,element,util} and
  groups/libgap_wrapper, matrix/matrix_gap.
- Risks: version mismatch (Sage 10.10 expects GAP 4.15.1, the installer has
  4.16.1), GCC-built DLL + MSVC caller (C ABI should be compatible; watch
  stdcall/cdecl and libgcc), and the MSYS2 runtime DLLs must be on PATH for
  every Sage process.

## Evidence files
- dl_gap.log / dl_gap2.log (download via proxy, 820,472,871 bytes)
- gap_install.log (silent install, Inno Setup 6.7.1)
- test_gap_bins2.log (libgap.dll loads OK; gap.exe exit 0 with runtime\bin
  added to PATH)
