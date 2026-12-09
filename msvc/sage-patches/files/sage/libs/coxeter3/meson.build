if is_windows
  # [local native-Windows patch] coxeter3 was built with MSVC from the
  # coxeter3-1.1.spkg source; headers and static library live in a standalone
  # prefix (D:/sn/winports/coxeter3, no conda installation).
  coxeter3 = declare_dependency(
    compile_args: ['-I' + 'D:/sn/winports/coxeter3/include'],
    link_args: ['D:/sn/winports/coxeter3/lib/coxeter3.lib'],
  )
else
  coxeter3 = cc.find_library(
    'coxeter3',
    required: get_option('coxeter3'),
    disabler: true,
  )
endif
py.install_sources(
  '__init__.py',
  'coxeter.pxd',
  'coxeter.pyx',
  'coxeter_group.py',
  'decl.pxd',
  subdir: 'sage/libs/coxeter3',
)

extension_data_cpp = {'coxeter': files('coxeter.pyx')}

foreach name, pyx : extension_data_cpp
  py.extension_module(
    name,
    sources: pyx,
    subdir: 'sage/libs/coxeter3',
    install: true,
    override_options: ['cython_language=cpp'],
    include_directories: [inc_cpython],
    dependencies: [py_dep, cysignals, coxeter3],
  )
endforeach

# Record in the config file whether or not optional packages were
# found, so that we don't have to look for them at runtime.
conf_data.set10('COXETER3_ENABLED', coxeter3.found())
