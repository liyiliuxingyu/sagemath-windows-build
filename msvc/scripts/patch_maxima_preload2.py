p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\maxima.system"
t = open(p, encoding="latin-1").read()
old = """    ;; [local native-Windows patch] load the source first so that functions
    ;; used by macros in the same file are available at compile time.
    (format t "~&DCE-LOAD file=~a~%" file)
    (load file :verbose nil)
"""
new = """    ;; [local native-Windows patch] for a few files, load the source first so
    ;; that helper functions used by macros in the same file are available at
    ;; compile time.  Do NOT do this generally: some files register macro
    ;; state on the property list while being compiled, and loading them twice
    ;; produces duplicated bindings.
    (when (member (file-namestring file) '("defmfun-check.lisp") :test #'string=)
      (format t "~&DCE-LOAD file=~a~%" file)
      (load file :verbose nil))
"""
if old in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("conditional pre-load added")
else:
    print("pattern not found")
