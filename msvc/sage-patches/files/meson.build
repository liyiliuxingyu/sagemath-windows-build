# Compilers
cc = meson.get_compiler('c')
cpp = meson.get_compiler('cpp')
cython = meson.get_compiler('cython')

# Setup dependencies that are needed by many modules
numpy = dependency('numpy', required: false, version: '>=2.2.4')
if not numpy.found()
  # Older versions of numpy don't have a pkg-config file
  inc_numpy = run_command(
    py,
    [
      '-c',
      '''
from os.path import relpath
import numpy
path = numpy.get_include()
try:
  print(relpath(path))
except Exception:
  print(path)
      '''.strip(),
    ],
    check: true,
  ).stdout().strip()
  numpy = declare_dependency(include_directories: inc_numpy)
endif

inc_cysignals = run_command(
  py,
  [
    '-c',
    '''
from os.path import relpath
import cysignals
path = cysignals.__file__.replace('__init__.py', '')
try:
  print(relpath(path))
except Exception:
  print(path)
    '''.strip(),
  ],
  check: true,
).stdout().strip()
cysignals = declare_dependency(include_directories: inc_cysignals)

inc_gmpy2 = run_command(
  py,
  [
    '-c',
    '''
from os.path import relpath
import gmpy2
path = gmpy2.__file__.replace('__init__.py', '')
try:
  print(relpath(path))
except Exception:
  print(path)
    '''.strip(),
  ],
  check: true,
).stdout().strip()
gmpy2 = declare_dependency(include_directories: inc_gmpy2)
gmp = dependency('gmp')

if is_windows
  # [local native-Windows patch] PARI/cypari2 built with MSVC: enable them when
  # cypari2 is importable (libpari.dll is deployed next to python.exe).
  cypari2_available = run_command(py, '-c', 'import cypari2', check: false).returncode() == 0
  if cypari2_available
    inc_cypari2 = run_command(
      py,
      ['-c', 'from os.path import relpath; import cypari2; print(relpath(cypari2.__file__.replace("__init__.py", "")))'],
      check: true,
    ).stdout().strip()
    pari = cc.find_library('pari', required: false, dirs: ['D:/Users/liyi/Documents/deepseek-harness/sagemath/native/miniforge3/envs/sage-dev/Library/lib'])
    if pari.found()
      cypari2 = declare_dependency(
        include_directories: inc_cypari2,
        dependencies: pari,
        compile_args: ['/FI', 'D:/sn/pariport/pari_sage_preinc.h'],
      )
    else
      cypari2 = disabler()
    endif
  else
    cypari2 = disabler()
  endif
else
  inc_cypari2 = run_command(
    py,
    [
      '-c',
      '''
from os.path import relpath
import cypari2
path = cypari2.__file__.replace('__init__.py', '')
try:
  print(relpath(path))
except Exception:
  print(path)
      '''.strip(),
    ],
    check: true,
  ).stdout().strip()
  # Cannot be found via pkg-config
  # We need to link against libpari directly to avoid runtime issues, so use pari as dependency of cypari2
  pari = cc.find_library('pari', required: not is_windows, disabler: true)
  if pari.found() and not meson.is_cross_build()
    # Verify PARI version
    pari_version_code = '''
    #include <pari/pari.h>
    int main(void) {
      pari_init(1000000, 2);
      GEN v = pari_version(), M = gel(v,1), m = gel(v,2), p = gel(v,3);
      pari_printf("%ld.%ld.%ld", itos(M), itos(m), itos(p));
      pari_close();
      return 0;
    }
    '''
    pari_version = cc.run(
      pari_version_code,
      args: ['-v'],
      name: 'pari version',
      dependencies: [pari],
      required: true,
    ).stdout().strip()
    if pari_version.version_compare('<=2.17.0')
      message('PARI version > 2.17.0 required, found ' + pari_version)
      pari = disabler()
    endif
  endif
  cypari2 = declare_dependency(
    include_directories: inc_cypari2,
    dependencies: pari,
  )
endif


mpfr = dependency('mpfr')

# [native Windows build patch] enable FLINT from conda-forge instead of disabling it on Windows
flint = dependency('flint', version: '>=3.0.0')
if flint.version().version_compare('<3.1')
  flint = cc.find_library('flint')
endif

blas_order = []
if host_machine.system() == 'darwin'
  blas_order += 'accelerate'
endif
if host_machine.cpu_family() == 'x86_64'
  blas_order += 'mkl'
endif
# pkg-config uses a lower-case name while CMake uses a capitalized name, so try
# that too to make the fallback detection with CMake work
blas_order += ['cblas', 'openblas', 'OpenBLAS', 'flexiblas', 'blis', 'blas']
blas = dependency(blas_order)
if is_windows
  # pkg-config file is wrong on Windows (https://github.com/conda-forge/gsl-feedstock/issues/63)
  gsl = cc.find_library('gsl', required: false, disabler: true)
else
  gsl = dependency('gsl', version: '>=2.5')
endif
gd = dependency('gdlib', required: false, version: '>=2.1')
if not gd.found()
  # Doesn't have a pkg-config file on some systems (https://github.com/conda-forge/libgd-feedstock/issues/55)
  gd = cc.find_library('gd', required: not is_windows, disabler: true)
endif
# Only some platforms have a standalone math library (https://mesonbuild.com/howtox.html#add-math-library-lm-portably)
m = cc.find_library('m', required: false)
m4ri = dependency('m4ri', version: '>=20250128', required: false)
if not m4ri.found()
  # Older versions of m4ri are declaring "@SIMD_CFLAGS@" as compile_args
  # which breaks the build. So we exclude these compile args.
  # https://github.com/malb/m4ri/commit/3197be5f7d3c67e8f13e32516557f35cbf4ff6ce
  m4ri = dependency('m4ri', version: '>=20140914').partial_dependency(
    includes: true,
    link_args: true,
    links: true,
    sources: true,
  )
endif
# [local native-Windows patch] m4rie: vendored sources are compiled directly
# into the matrix_gf2e_dense extension module.
m4rie = declare_dependency(
  include_directories: include_directories(
    'sage/libs/m4rie_src',
    'sage/libs/m4rie_src/m4rie',
  ),
  dependencies: [m4ri],
)
# [local native-Windows patch] MeatAxe: prebuilt native libmtx + headers
mtx = declare_dependency(
  include_directories: include_directories('D:/sn/winports/build/meataxe/include'),
  compile_args: ['/DMTX_ZZZ=0'],
  link_args: ['D:/sn/winports/build/meataxe/libmtx.lib'],
)
png = dependency(['libpng', 'png', 'png16'], version: '>=1.2')
zlib = dependency('zlib', version: '>=1.2.11')
# We actually want >= 20250122, but the version number is not updated in the pkgconfig
# https://github.com/conda-forge/eclib-feedstock/issues/48
# To old versions of eclib don't ship a pkg-config file, so this should be rather safe
# [local native-Windows patch] eclib: prebuilt native libec (MSVC)
ec = declare_dependency(
  include_directories: [
    include_directories('D:/sn/winports/src/eclib-src/eclib-20250627/libsrc'),
    include_directories('D:/sn/winports/build/eclib/compat'),
  ],
  compile_args: ['/DNOMINMAX'],
  link_args: ['D:/sn/winports/build/eclib/libec.lib', 'D:/Users/liyi/Documents/deepseek-harness/sagemath/native/miniforge3/envs/sage-dev/Library/lib/pari.lib', 'D:/Users/liyi/Documents/deepseek-harness/sagemath/native/miniforge3/envs/sage-dev/Library/lib/libpari.lib', 'D:/sn/winports/build/eclib/pari_extra.lib', 'D:/Users/liyi/Documents/deepseek-harness/sagemath/native/miniforge3/envs/sage-dev/Library/lib/flint.lib', 'D:/Users/liyi/Documents/deepseek-harness/sagemath/native/miniforge3/envs/sage-dev/Library/lib/mpfr.lib', 'D:/Users/liyi/Documents/deepseek-harness/sagemath/native/miniforge3/envs/sage-dev/Library/lib/ntl.lib', 'D:/Users/liyi/Documents/deepseek-harness/sagemath/native/miniforge3/envs/sage-dev/Library/lib/gmp.lib'],
)
if is_windows
  # [local native-Windows patch] GMP-ECM 7.0.7 was built with MSVC from the
  # upstream source; headers and static library live in a standalone prefix
  # (D:/sn/winports/ecm, no conda installation).
  ecm = declare_dependency(
    compile_args: ['-I' + 'D:/sn/winports/ecm/include'],
    link_args: ['D:/sn/winports/ecm/lib/ecm.lib', 'D:/sn/winports/pthreads/Library/lib/pthread.lib'],
  )
else
  ecm = cc.find_library('ecm', required: false, disabler: true)
endif
if is_windows
  # [local native-Windows patch] gmpxx provided by MPIR's C++ interface library
  gmpxx = cc.find_library('gmpxx', required: false, dirs: ['D:/Users/liyi/Documents/deepseek-harness/sagemath/native/miniforge3/envs/sage-dev/Library/lib'], disabler: true)
else
  gmpxx = dependency('gmpxx', required: not is_windows, disabler: true)
endif
fflas = dependency(
  'fflas-ffpack',
  required: not is_windows,
  disabler: true,
  version: '>=2.5.0',
)
if is_windows
  # [local native-Windows patch] Givaro 4.2.0 core was built natively with
  # clang-cl/MSVC (T76, D:/sn/winports/givaro-msvc).  Expose it as a dependency
  # for element_givaro / hom_finite_field_givaro.
  givaro = declare_dependency(
    compile_args: [
      '-I' + 'D:/sn/winports/givaro-msvc/include',
      '-I' + 'D:/sn/winports/givaro-msvc/shim',
      '/FID:/sn/winports/givaro-msvc/shim/msvc_prelude_sage.h',
      '-D__GIVARO_GMP_NO_CXX',
    ],
    link_args: ['D:/sn/winports/givaro-msvc/givaro.lib'],
  )
else
  givaro = dependency(
    'givaro',
    required: true,
    version: '>=4.2.0',
  )
endif
linbox = dependency('linbox', required: false, version: '>=1.7.0')
if not linbox.found()
  linbox = cc.find_library('linbox', required: not is_windows, disabler: true)
endif
mpc = cc.find_library('mpc', required: not is_windows, disabler: true)
mpfi = cc.find_library('mpfi', required: false)
if not mpfi.found()
  mpfi_proj = subproject('mpfi')
  mpfi = mpfi_proj.get_variable('mpfi_dep')
endif

if is_windows
  # [local native-Windows patch] GAP 4.16.1 official Windows build: the
  # import library was generated from libgap.dll exports and the headers were
  # copied into gap/include/gap (no pkg-config).
  gap = declare_dependency(
    compile_args: [
      '-I' + 'D:/sn/winports/gap/include',
      '-I' + 'D:/sn/winports/gap/include/gap',
      '/FID:/sn/singular-port/gap_msvc_compat.h',
      '-DGAP_USE_DLL_IMPORTS',
    ],
    link_args: ['D:/sn/winports/gap-msvc/libgap.lib'],
  )
else
  gap = dependency('libgap', version: '>=4.13.0', required: false)
  if not gap.found()
    # Fallback in case pkg-config info is not available
    # Test for common.h header that was added in 4.12 as a indirect version check
    gap = cc.find_library(
      'gap',
      has_headers: ['gap/common.h'],
      required: not is_windows,
      disabler: true,
    )
  endif
endif
singular = dependency('Singular', required: not is_windows, disabler: true)

# [local native-Windows patch] prebuilt Singular 4.4 port (clang-cl static libs)
if is_windows and not singular.found()
  _sing_root = 'D:/sn/singular-port/install'
  _sing_libdir = _sing_root + '/lib'
  _sing_incdirs = include_directories(
    _sing_root + '/include',
    _sing_root + '/include/singular',
    _sing_root + '/include/compat_shim',
  )
  _sing_deps = []
  # [local native-Windows patch] single shared libSingular.dll keeps interpreter state global
  _sing_deps += cc.find_library('libSingular', required: false, dirs: [_sing_libdir])
  foreach _l : ['gmp', 'ntl', 'flint', 'mpfr', 'gf2x']
    _sing_deps += cc.find_library(_l, required: false)
  endforeach
  singular = declare_dependency(
    include_directories: _sing_incdirs,
    compile_args: ['/FI', 'compat.h', '-DSINGULAR_DLL_IMPORT'],
    dependencies: _sing_deps,
  )
endif

singular_factory = disabler()
if singular.found()
  singular_factory = singular
else
  singular_proj = subproject('singular')
  singular_factory = singular_proj.get_variable('factory_dep')
endif
# Cannot be found via pkg-config
# [local native-Windows patch] conda-forge NTL needs gf2x at link time
ntl = cc.find_library('ntl', required: false)
if ntl.found()
  gf2x = cc.find_library('gf2x', required: false)
  ntl = declare_dependency(dependencies: [ntl, gf2x])
else
  ntl = disabler()
endif

boost_cpp17_compatible = false
boost = dependency(
  'boost',
  version: '>=1.83.0',
  required: false,
  modules: ['graph'],
)
if boost.found()
  # Need at least v1.83.0 (https://github.com/boostorg/functional/commit/6a573e4b8333ee63ee62ce95558c3667348db233)
  # for C++17 compatibility.
  boost_cpp17_compatible = true
else
  boost = dependency(
    'boost',
    version: '>=1.66.0',
    required: false,
    modules: ['graph'],
  )
endif


# Meson currently ignores include_directories for Cython modules, so we
# have to add them manually.
# https://github.com/mesonbuild/meson/issues/9562
add_project_arguments('-I', meson.current_source_dir(), language: 'cython')
add_project_arguments('-I', meson.current_build_dir(), language: 'cython')

# [native Windows build patch] MSVC 19.29 has no C11 <stdatomic.h>; Cython then uses its MSVC intrinsics code path
add_project_arguments('-D__STDC_NO_ATOMICS__', language: 'c')

# Add global compiler flags
add_project_arguments('-X auto_pickle=False', language: 'cython')
add_project_arguments('-X autotestdict=False', language: 'cython')
add_project_arguments('-X binding=True', language: 'cython')
add_project_arguments('-X c_api_binop_methods=True', language: 'cython')
add_project_arguments('-X cdivision=True', language: 'cython')
add_project_arguments('-X cpow=True', language: 'cython')
add_project_arguments('-X embedsignature=True', language: 'cython')
add_project_arguments('--embed-positions', language: 'cython')
add_project_arguments('-X fast_getattr=True', language: 'cython')
#add_project_arguments('-X language_level="3"', language : 'cython')
add_project_arguments('-X legacy_implicit_noexcept=True', language: 'cython')
add_project_arguments(
  '-X preliminary_late_includes_cy28=True',
  language: 'cython',
)

inc_cpython = include_directories('sage/cpython')
inc_rings = include_directories('sage/rings')
inc_rings_finite = include_directories('sage/rings/finite_rings')
inc_flint = include_directories('sage/libs/flint')
inc_gsl = include_directories('sage/libs/gsl')
inc_ntl = include_directories('sage/libs/ntl')
inc_arb = include_directories('sage/libs/arb')
inc_data_structures = include_directories('sage/data_structures')
inc_ext = include_directories('sage/ext')
inc_partn_ref2 = include_directories('sage/groups/perm_gps/partn_ref2')
inc_src = include_directories('.')

src = meson.current_source_dir()

# Submodules
subdir('sage')
subdir('doc')
