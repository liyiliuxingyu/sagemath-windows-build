p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\lcalc\meson.build"
t = open(p, encoding="utf-8").read()
old = """lcalc = dependency(
  'lcalc',
  version: '>= 2.0.0',
  required: false,
  disabler: true,
)
"""
new = """if is_windows
  # [local native-Windows patch] lcalc 2.1.0 (libLfunction) was built with MSVC
  # from the upstream tarball; headers and static library live in a standalone
  # prefix (D:/sn/winports/lcalc, no conda installation).
  lcalc = declare_dependency(
    compile_args: ['-I' + 'D:/sn/winports/lcalc/include'],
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
"""
if "libLfunction) was built with MSVC" not in t:
    assert old in t
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("lcalc meson patched")
else:
    print("already")
