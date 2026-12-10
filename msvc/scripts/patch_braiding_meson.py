# patch libs meson braiding dep
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\meson.build"
t = open(p, encoding="utf-8").read()
old = """braiding = dependency(
  'libbraiding',
  version: '>=1.3.1',
  required: get_option('libbraiding'),
  disabler: true,
)
"""
new = """if is_windows
  # [local native-Windows patch] libbraiding 1.3.2 was built with MSVC from
  # the upstream tarball; headers and static library live in a standalone
  # prefix (D:/sn/winports/braiding, no conda installation).
  braiding = declare_dependency(
    compile_args: ['-I' + 'D:/sn/winports/braiding/include'],
    link_args: ['D:/sn/winports/braiding/lib/braiding.lib'],
  )
else
  braiding = dependency(
    'libbraiding',
    version: '>=1.3.1',
    required: get_option('libbraiding'),
    disabler: true,
  )
endif
"""
if "libbraiding 1.3.2 was built with MSVC" not in t:
    assert old in t
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("braiding dep patched")
else:
    print("already")
