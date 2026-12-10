## 51. Task-board execution: T12c libecm / GMP-ECM port (2026-12-05)

### GMP-ECM 7.0.7 built with MSVC
- Source: https://gitlab.inria.fr/-/project/24244/uploads/.../ecm-7.0.7.tar.gz
  (download works), unpacked to D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\ecm\src, copied to the
  build tree D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\ecm.
- No autotools: config.h was written by hand (ECM_VERSION, PACKAGE*, HAVE_*
  for the C headers available on Windows, HAVE_SYS_TIME_H, HAVE_GMP_H,
  HAVE_APRCL, HAVE_PTHREAD, PRIdSIZE/PRIuSIZE, SIZEOF_*, ATTRIBUTE_HOT empty),
  plus msvc_compat_ecm.h (WIN32_LEAN_AND_MEAN to avoid the winsock timeval
  clash, ssize_t, strdup/strcasecmp/unlink/access/isatty/fileno aliases,
  getrusage stub, htole32/le32toh/htole64/le64toh little-endian identity
  macros).
- Include order matters: pthreads-win32 headers must come before the 4ti2
  compat headers (its pthread.h stub lacks pthread_key_t).
- Compile: cl /c /O2 /MD /DNDEBUG /D_CRT_SECURE_NO_WARNINGS
  /D_CRT_NONSTDC_NO_DEPRECATE /DHAVE_CONFIG_H /FImsvc_compat_ecm.h,
  /Foobjlib\; ecm program objects with -DOUTSIDE_LIBECM into /Foobjecm\.
  Link: link /OUT:ecm.exe objlib\*.obj objecm\*.obj gmp.lib pthread.lib
  advapi32.lib.
- Results: ecm.exe (1.8 MB) runs: "GMP-ECM 7.0.7 [configured with GMP 6.3.0]",
  and ecm -c 20 2000 on 2^67-1 finds the factor 193707721 in step 1.
  ecm.exe was installed into <env>\Library\bin (pthreadVSE2.dll too).
- Static libecm prefix: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecm with include/ecm.h and
  lib/ecm.lib (built from objlib); src/meson.build has a Windows branch for
  the ecm dependency (include + ecm.lib + pthread.lib).
- libecm.cp312-win_amd64.pyd was built; verification:
  Ecm().is_present() -> True and
  sage.libs.libecm.ecmfactor(999, 0.00) -> (True, 27, sigma).

### Follow-up fix: config.py.in path escaping
- Once ecm was found, meson wrote
  SAGE_ECMBIN = "D:\Users\..." with single backslashes into the generated
  sage/config.py, which is a SyntaxError.  src/sage/config.py.in now uses a
  raw string (r"@SAGE_ECMBIN@"), which fixes the generated file.

### lcalc
- The lcalc 2.1.0 source is reachable (gitlab.com upload link) but its
  libLfunction is C++ on top of NTL/MPFR C++ (mpreal.h); the port was not
  attempted in this round and is recorded in T13.

### T20 / task board
- T20 PDF driver was paused for the builds and restarted afterwards.
- Completed: T06, T07, T10, T11, T12a, T12b, T12c, T16, T17, T20, T22, T23,
  T24, T27, T29, T30, T31 (17 of 34).
- Remaining: T01/T02/T03 (GAP), T04/T05 (Maxima/ECL), T08, T12d, T13-T15,
  T18, T21, T25/T26, T28, T32.
