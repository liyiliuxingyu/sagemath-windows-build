p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\ecl-port.lisp"
t = open(p, encoding="latin-1").read()
if "ffi::c-inline" in t:
    old1 = """	       (ffi::c-inline (s) (:object) :object
		     "(#0)->symbol.stype &= ~stp_special;"
		     :one-liner nil)
"""
    new1 = """	       ;; [local native-Windows patch] ffi::c-inline is only
	       ;; available for ECL native (C) compilation; for the bytecode
	       ;; build simply skip the optimisation.
	       nil
"""
    old2 = """      (ffi::c-inline (s) (:object) :object
		     "(#0)->symbol.stype &= ~stp_special;"
		     :one-liner nil)
"""
    new2 = """      ;; [local native-Windows patch] see above (bytecode build)
      nil
"""
    n1 = t.count(old1)
    n2 = t.count(old2)
    print("counts:", n1, n2)
    t = t.replace(old1, new1).replace(old2, new2)
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("ecl-port c-inline removed")
else:
    print("already")
