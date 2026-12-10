import re

# 1) generate libgap.def from dumpbin output
txt = open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libgap_exports.txt", encoding="utf-8", errors="replace").read()
names = []
for line in txt.split(chr(10)):
    m = re.match(r"\s+\d+\s+[0-9A-Fa-f]+\s+[0-9A-Fa-f]+\s+(\S+)\s*$", line)
    if m:
        names.append(m.group(1))
print("export names:", len(names))
with open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\lib\libgap.def", "w", encoding="ascii", newline=chr(10)) as f:
    f.write("LIBRARY libgap.dll" + chr(10) + "EXPORTS" + chr(10))
    for n in names:
        f.write("  " + n + chr(10))
print("def written")

# 2) activate.d env vars for GAP
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\etc\conda\activate.d\zz_offline_tools.bat"
t = open(p, encoding="latin-1").read()
if "GAP_RUNTIME_BIN" not in t:
    add = '@REM [STATUS 64] GAP 4.16.1 (official Windows build, includes MSYS2 runtime)' + chr(10)
    add += 'set "GAP_PREFIX=D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\gap\\runtime\\opt\\gap-4.16.1"' + chr(10)
    add += 'set "GAP_RUNTIME_BIN=D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\gap\\runtime\\bin"' + chr(10)
    add += 'set "PATH=%GAP_PREFIX%\\bin;%GAP_RUNTIME_BIN%;%PATH%"' + chr(10)
    t = t.rstrip() + chr(10) + add
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("activate.d GAP env added")
else:
    print("activate.d already")

# 3) meson: Windows gap dependency
p2 = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\meson.build"
t2 = open(p2, encoding="utf-8").read()
old = """gap = dependency('libgap', version: '>=4.13.0', required: false)
if not gap.found()
  # Fallback in case pkg-config info is not available
  # Test for common.h header that was added in 4.12 as a indirect version check
  gap = cc.find_library(
    'gap',
    has_headers: ['gap/common.h'],
    required: not is_windows,
    disabler: true,
  )
endif
"""
new = """if is_windows
  # [local native-Windows patch] GAP 4.16.1 official Windows build: the
  # import library was generated from libgap.dll exports and the headers were
  # copied into gap/include/gap (no pkg-config).
  gap = declare_dependency(
    compile_args: [
      '-I' + 'D:/sn/winports/gap/include',
      '-I' + 'D:/sn/winports/gap/include/gap',
    ],
    link_args: ['D:/sn/winports/gap/lib/libgap.lib'],
  )
else
  gap = dependency('libgap', version: '>=4.13.0', required: false)
  if not gap.found()
    # Fallback in case pkg-config info is not available
    # Test for common.h header that was added in 4.12 as a indirect version check
    gap = cc.find_library(
      'gap',
      has_headers: ['gap/common.h'],
      required: not is_windows,
      disabler: true,
    )
  endif
endif
"""
if "libgap.dll exports" not in t2:
    assert old in t2, "gap meson block not found"
    t2 = t2.replace(old, new, 1)
    open(p2, "w", encoding="utf-8", newline=chr(10)).write(t2)
    print("meson gap dep patched")
else:
    print("meson already")
