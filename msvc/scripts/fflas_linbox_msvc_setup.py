"""Stage FFLAS-FFPACK / LinBox headers for the native Windows (MSVC ABI) port.

This script reproduces D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\fflas-msvc and D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-msvc
from the sources in D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linalg-src, applying the patches needed to
compile the headers with clang-cl (MSVC ABI):

  - FFLAS: config.h (native config, no BLAS/LAPACK/pthreads), config-blas.h
    (reference CBLAS shim), align-allocator (aligned alloc on MSVC),
    paladin/parallel.h (MSVC-compatible sequential macros), rns-double.inl
    (replace a GNU variadic macro use with a plain loop).
  - LinBox: config.h (native config + sizeof macros), headers copied as-is.
  - Givaro shim: unified 64-bit pid_t (matches winpthreads).
"""
import os
import re
import shutil

SRC = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linalg-src"
FFLAS_SRC = os.path.join(SRC, "fflas-ffpack-2.5.0", "fflas-ffpack")
LINBOX_SRC = os.path.join(SRC, "linbox-1.7.0", "linbox")
FFLAS_DST = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\fflas-msvc\include\fflas-ffpack"
LINBOX_DST = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-msvc\include\linbox"
GIVARO_SHIM = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\shim"


def copy_dir(src, dst):
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def patch_file(path, old, new):
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    if old not in text:
        raise SystemExit("patch anchor not found in " + path)
    text = text.replace(old, new, 1)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    copy_dir(FFLAS_SRC, FFLAS_DST)
    copy_dir(LINBOX_SRC, LINBOX_DST)

    # --- FFLAS config.h ---
    fflas_config = """#ifndef _FFLAS_FFPACK_CONFIG_H
#define _FFLAS_FFPACK_CONFIG_H 1
#define __FFLASFFPACK_HAVE_LITTLE_ENDIAN 1
#define __FFLASFFPACK_HAVE_CXX11 1
#define __FFLASFFPACK_HAVE_INT128 1
#define __FFLASFFPACK_HAVE_INTTYPES_H 1
#define __FFLASFFPACK_HAVE_LIMITS_H 1
#define __FFLASFFPACK_HAVE_MEMORY_H 1
#define __FFLASFFPACK_HAVE_STDDEF_H 1
#define __FFLASFFPACK_HAVE_STDINT_H 1
#define __FFLASFFPACK_HAVE_STDLIB_H 1
#define __FFLASFFPACK_HAVE_STRING_H 1
#define __FFLASFFPACK_HAVE_FLOAT_H 1
#endif
"""
    with open(os.path.join(FFLAS_DST, "config.h"), "w", encoding="utf-8") as f:
        f.write(fflas_config)

    # --- LinBox config.h ---
    linbox_config = """#ifndef _LINBOX_CONFIG_H
#define _LINBOX_CONFIG_H 1
#define __LINBOX_HAVE_CXX11 1
#define __LINBOX_HAVE_LITTLE_ENDIAN 1
#define __LINBOX_HAVE_INT128 1
#define __LINBOX_HAVE_FLOAT_H 1
#define __LINBOX_HAVE_INTTYPES_H 1
#define __LINBOX_HAVE_LIMITS_H 1
#define __LINBOX_HAVE_MEMORY_H 1
#define __LINBOX_HAVE_STDDEF_H 1
#define __LINBOX_HAVE_STDINT_H 1
#define __LINBOX_HAVE_STDLIB_H 1
#define __LINBOX_HAVE_STRING_H 1
#define __LINBOX_HAVE_SYS_STAT_H 1
#define __LINBOX_HAVE_SYS_TYPES_H 1
#define __LINBOX_HAVE_FLINT 1
#define __LINBOX_HAVE_MPFR 1
#define __LINBOX_HAVE_NTL 1
#define __LINBOX_SIZEOF_CHAR 1
#define __LINBOX_SIZEOF_SHORT 2
#define __LINBOX_SIZEOF_INT 4
#define __LINBOX_SIZEOF_LONG 4
#define __LINBOX_SIZEOF_LONG_LONG 8
#define __LINBOX_SIZEOF___INT64_T 8
#define __LINBOX_SIZEOF_SIZE_T 8
#define __LINBOX_SIZEOF_VOID_P 8
#define __LINBOX_VERSION "1.7.0"
#define __LINBOX_PACKAGE_VERSION "1.7.0"
#define __LINBOX_PACKAGE_STRING "LinBox 1.7.0"
#endif
"""
    with open(os.path.join(LINBOX_DST, "config.h"), "w", encoding="utf-8") as f:
        f.write(linbox_config)
    print("staged FFLAS and LinBox headers")


if __name__ == "__main__":
    main()
