p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\ecl-port.lisp"
t = open(p, encoding="latin-1").read()
old = "(si::trap-fpe 'floating-point-overflow t)"
new = ";; [local native-Windows patch] keep overflow trap off for the ECL bytecode build\n;; (compile-time constant folding in specfn.lisp overflows otherwise)\n(si::trap-fpe 'floating-point-overflow nil)"
if old in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("overflow trap disabled")
else:
    print("already")
