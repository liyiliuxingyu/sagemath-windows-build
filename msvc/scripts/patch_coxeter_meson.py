p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\coxeter3\meson.build"
t = open(p, encoding="utf-8").read()
old = """coxeter3 = cc.find_library(
  'coxeter3',
  required: get_option('coxeter3'),
  disabler: true,
)
"""
new = """if is_windows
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
"""
if "local native-Windows patch] coxeter3 was built" not in t:
    assert old in t
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("coxeter3 meson patched")
else:
    print("already patched")
