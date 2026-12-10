p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\server.lisp"
t = open(p, encoding="latin-1").read()
old = "#+ecl (ext:set-signal-handler EXT:+SIGPIPE+ 'ext:quit)"
new = "#+(and ecl (not windows)) (ext:set-signal-handler EXT:+SIGPIPE+ 'ext:quit)"
if old in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("server.lisp patched")
else:
    print("already or not found")
