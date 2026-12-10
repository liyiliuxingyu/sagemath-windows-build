p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\meson.build"
t = open(p, encoding="utf-8").read()
old = """sirocco = dependency('libsirocco', required: false, disabler: true)
if not sirocco.found()
  # fallback for older versions without pkg-config
  sirocco = cc.find_library(
    'sirocco',
    required: get_option('sirocco'),
    disabler: true,
  )
endif
"""
new = """if is_windows
  # [local native-Windows patch] libsirocco 2.1.1 was built with MSVC from the
  # upstream tarball; headers and static library live in a standalone prefix
  # (D:/sn/winports/sirocco, no conda installation).
  sirocco = declare_dependency(
    compile_args: ['-I' + 'D:/sn/winports/sirocco/include'],
    link_args: [
      'D:/sn/winports/sirocco/lib/sirocco.lib',
      'D:/Users/liyi/Documents/deepseek-harness/sagemath/native/miniforge3/envs/sage-dev/Library/lib/mpfr.lib',
      'D:/Users/liyi/Documents/deepseek-harness/sagemath/native/miniforge3/envs/sage-dev/Library/lib/gmp.lib',
    ],
  )
else
  sirocco = dependency('libsirocco', required: false, disabler: true)
  if not sirocco.found()
    # fallback for older versions without pkg-config
    sirocco = cc.find_library(
      'sirocco',
      required: get_option('sirocco'),
      disabler: true,
    )
  endif
endif
"""
if "libsirocco 2.1.1 was built with MSVC" not in t:
    assert old in t
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("sirocco meson patched")
else:
    print("already")
