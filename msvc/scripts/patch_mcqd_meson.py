p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\graphs\meson.build"
t = open(p, encoding="utf-8").read()
old = """mcqd = disabler()
mcqd = dependency('Mcqd', method: 'cmake', required: false, disabler: true)
if not mcqd.found()
  if cc.has_header('mcqd.h', required: get_option('mcqd'))
    # mcqd is a header-only library
    mcqd = declare_dependency()
  endif
endif
"""
new = """if is_windows
  # [local native-Windows patch] mcqd is a header-only library; the header is
  # in a standalone prefix (D:/sn/winports/mcqd, no conda installation).
  mcqd = declare_dependency(
    compile_args: ['-I' + 'D:/sn/winports/mcqd/include'],
  )
else
  mcqd = disabler()
  mcqd = dependency('Mcqd', method: 'cmake', required: false, disabler: true)
  if not mcqd.found()
    if cc.has_header('mcqd.h', required: get_option('mcqd'))
      # mcqd is a header-only library
      mcqd = declare_dependency()
    endif
  endif
endif
"""
if "local native-Windows patch] mcqd is a header-only" not in t:
    assert old in t
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("mcqd meson patched")
else:
    print("already")
