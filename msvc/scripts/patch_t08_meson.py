p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\meson.build"
t = open(p, encoding="utf-8").read()
add = """
if is_windows
  # [local native-Windows patch] sagespawn.pyx needs POSIX pseudo-terminals;
  # the pure-Python sagespawn.py fallback is installed instead.
  py.install_sources('sagespawn.py', subdir: 'sage/interfaces')
endif
"""
anchor = "extension_data = {"
if "sagespawn.py fallback" not in t:
    t = t.replace(anchor, add + chr(10) + anchor, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("meson patched")
else:
    print("already")
