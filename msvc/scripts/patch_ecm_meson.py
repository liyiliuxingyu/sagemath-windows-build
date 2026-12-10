p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\meson.build"
t = open(p, encoding="utf-8").read()
old = "ecm = cc.find_library('ecm', required: false, disabler: true)"
new = """if is_windows
  # [local native-Windows patch] GMP-ECM 7.0.7 was built with MSVC from the
  # upstream source; headers and static library live in a standalone prefix
  # (D:/sn/winports/ecm, no conda installation).
  ecm = declare_dependency(
    compile_args: ['-I' + 'D:/sn/winports/ecm/include'],
    link_args: ['D:/sn/winports/ecm/lib/ecm.lib'],
  )
else
  ecm = cc.find_library('ecm', required: false, disabler: true)
endif"""
if "local native-Windows patch] GMP-ECM 7.0.7" not in t:
    assert old in t
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("meson ecm patched")
else:
    print("already")
