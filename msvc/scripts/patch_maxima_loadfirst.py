p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\maxima.system"
t = open(p, encoding="latin-1").read()
if "(load file)" not in t:
    old = "    (format t \"~&DCE file=~a fas=~a~%\" file fas-output)"
    new = ("    ;; [local native-Windows patch] load the source first so that functions\n"
           "    ;; used by macros in the same file are available at compile time.\n"
           "    (format t \"~&DCE-LOAD file=~a~%\" file)\n"
           "    (load file :verbose nil)\n"
           "    (format t \"~&DCE file=~a fas=~a~%\" file fas-output)")
    if old in t:
        t = t.replace(old, new, 1)
        open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
        print("load-before-compile added")
    else:
        print("marker not found")
else:
    print("already")
