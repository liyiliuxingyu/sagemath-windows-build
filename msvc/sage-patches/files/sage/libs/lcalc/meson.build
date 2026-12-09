if is_windows
  # [local native-Windows patch] lcalc 2.1.0 (libLfunction) was built with MSVC
  # from the upstream tarball; headers and static library live in a standalone
  # prefix (D:/sn/winports/lcalc, no conda installation).
  lcalc = declare_dependency(
    compile_args: ['-I' + 'D:/sn/winports/lcalc/include', '-DPRECISION_DOUBLE', '-D__restrict__=__restrict'],
    link_args: [
      'D:/sn/winports/lcalc/lib/lcalc.lib',
      'D:/Users/liyi/Documents/deepseek-harness/sagemath/native/miniforge3/envs/sage-dev/Library/lib/mpfr.lib',
      'D:/Users/liyi/Documents/deepseek-harness/sagemath/native/miniforge3/envs/sage-dev/Library/lib/gmp.lib',
    ],
  )
else
  lcalc = dependency(
    'lcalc',
    version: '>= 2.0.0',
    required: false,
    disabler: true,
  )
endif

py.install_sources(
  '__init__.py',
  'lcalc_Lfunction.pxd',
  'lcalc_Lfunction.pyx',
  'lcalc_sage.h',
  subdir: 'sage/libs/lcalc',
)

extension_data_cpp = {'lcalc_Lfunction': files('lcalc_Lfunction.pyx')}

foreach name, pyx : extension_data_cpp
  py.extension_module(
    name,
    sources: pyx,
    subdir: 'sage/libs/lcalc',
    install: true,
    override_options: ['cython_language=cpp'],
    include_directories: [inc_cpython, inc_rings],
    dependencies: [py_dep, cypari2, cysignals, gmp, lcalc, m, mpfr, ntl],
  )
endforeach

