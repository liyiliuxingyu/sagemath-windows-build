p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\maxima.system"
t = open(p, encoding="latin-1").read()
if "ABSOLUTE-BINARY" not in t:
    old = """  #+ecl
  "binary-ecl"
"""
    new = """  #+ecl
  ;; [local native-Windows patch] ABSOLUTE-BINARY: keep the fasl directory
  ;; independent of the process working directory.
  "D:/sn/winports/pkgs/maxima/src/maxima-5.49.0/src/binary-ecl"
"""
    assert old in t, "binary pathname block not found"
    t = t.replace(old, new, 1)
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("absolute binary pathname set")
else:
    print("already")
