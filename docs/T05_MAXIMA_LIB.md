# T05 - ECL/maxima_lib on native Windows: DONE

Date: 2026-12-06

## Result

- Maxima 5.49.0 compiled with the conda ECL (bytecode): 181 .fasc files in
  src/maxima-5.49.0/src/binary-ecl (see STATUS 69 for the build patch list).
- A loader D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\maxima_loader.lisp loads defsystem + the maxima
  system, publishes the system and installs the Macsyma readtable.
- Environment (activate.d zz_offline_tools.bat):
    MAXIMA_PREFIX=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0
    MAXIMA_FAS=D:/sn/winports/maxima_loader.lisp
    MAXIMA_USERDIR=D:/sn/winports/maxima/userdir
    MAXIMA_LAYOUT_AUTOTOOLS=false
- sage/interfaces/maxima_lib.py got a small win32 patch: after
  (in-package :maxima) it calls (set-readtable-for-macsyma), because the
  bytecode Maxima load does not install the #$...$ reader by itself.

## Evidence (test_maxima_lib.log)

    import sage.all
    from sage.interfaces.maxima_lib import maxima
    maxima(1+1)                         -> 2
    maxima("factor(x^2-1)")             -> (x - 1) (x + 1)
    maxima("simplify(...)")             -> returns an expression
    MAXIMA_T05_OK

So sage.libs.ecl imports and maxima_lib is functional: T05 acceptance met.

## Notes
- The maxima_lib import must happen after "import sage.all" in this port
  (the module references sage.functions at import time).
- A placeholder sb-bsd-sockets package is installed by the loader because
  Maxima's server.lisp requires it under #+(or ecl sbcl) even though it is an
  SBCL library.
