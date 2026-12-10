p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\server.lisp"
t = open(p, encoding="latin-1").read()
old = """#+sbcl
(eval-when (:compile-toplevel :load-toplevel :execute)
  (require 'sb-posix)
  (require 'sb-bsd-sockets))"""
new = """#+(or ecl sbcl)
(eval-when (:compile-toplevel :load-toplevel :execute)
  #+sbcl (require 'sb-posix)
  (require 'sb-bsd-sockets))"""
if old in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("server.lisp reverted")
else:
    print("already original")
