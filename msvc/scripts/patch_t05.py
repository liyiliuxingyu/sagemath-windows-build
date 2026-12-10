# 1) activate.d: add ecl prefix to PATH
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\etc\conda\activate.d\zz_offline_tools.bat"
t = open(p, encoding="latin-1").read()
if "winports\\ecl" not in t:
    t = t.rstrip() + chr(10) + 'set "PATH=D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\ecl;%PATH%"' + chr(10)
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("activate.d ecl PATH added")

# 2) libs/meson.build: Windows ecl dependency
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\meson.build"
t = open(p, encoding="utf-8").read()
old = """use_system_ecl = false
if is_windows
  ecl = disabler()
  conf_data.set('SAGE_ECL_CONFIG', '')
else
"""
new = """use_system_ecl = false
if is_windows
  # [local native-Windows patch] ECL 26.5.5 for MSVC is provided by the
  # unpacked conda-forge package in a standalone prefix
  # (D:/sn/winports/ecl, no conda installation).
  ecl = declare_dependency(
    compile_args: ['-I' + 'D:/sn/winports/ecl'],
    link_args: ['D:/sn/winports/ecl/ecl.lib'],
  )
  conf_data.set('SAGE_ECL_CONFIG', '')
else
"""
if "ECL 26.5.5 for MSVC" not in t:
    assert old in t, "ecl windows block not found"
    t = t.replace(old, new, 1)
    # do not require maxima for the ecl module on Windows
    old2 = """  if name == 'ecl'
    deps += [ecl, maxima]"""
    new2 = """  if name == 'ecl'
    if is_windows
      # maxima is not available on the native Windows port; the ECL binding
      # itself does not need it.
      deps += [ecl]
    else
      deps += [ecl, maxima]
    endif"""
    if old2 in t:
        t = t.replace(old2, new2, 1)
        print("ecl extension deps patched")
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("ecl meson patched")
else:
    print("already")
