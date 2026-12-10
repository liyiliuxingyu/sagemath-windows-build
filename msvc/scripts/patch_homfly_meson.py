p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\meson.build"
t = open(p, encoding="utf-8").read()
anchor = """if not homfly.found() and not get_option('libhomfly').disabled()
  # fallback for older versions without pkg-config
  homfly = cc.find_library(
    'homfly',
    has_headers: ['homfly.h'],
    required: get_option('libhomfly'),
    disabler: true,
  )
endif
"""
add = """if is_windows and not homfly.found()
  # [local native-Windows patch] libhomfly built for MSVC is provided as a
  # standalone prefix (conda-forge package unpacked, no conda installation).
  homfly = declare_dependency(
    compile_args: ['-I' + 'D:/sn/winports/homfly/Library/include'],
    link_args: ['D:/sn/winports/homfly/Library/lib/homfly.lib'],
  )
endif
"""
if "local native-Windows patch] libhomfly built for MSVC" not in t:
    assert anchor in t
    t = t.replace(anchor, anchor + add, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("meson homfly branch added")
else:
    print("already present")
