p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\maxima.system"
t = open(p, encoding="latin-1").read()
old = """#+ecl
(defun do-compile-ecl (file &rest args)
  ;; Not sure about this.  Compile twice.  The first produces a .o
  ;; file.  The second produces the .fas file to keep defsystem happy
  ;; because defsystem needs to load the files while compiling so
  ;; macros and such are defined.
  (let* ((output (getf args :output-file))
	 (object-output (compile-file-pathname output :system-p t)))
    (and (apply #'compile-file file :output-file object-output args)
	 (c:build-fasl output :lisp-files (list object-output)))))
"""
new = """#+ecl
(defun do-compile-ecl (file &rest args)
  ;; [local native-Windows patch] this ECL build (conda-forge) does not
  ;; provide c:build-fasl; compile-file produces a loadable .fas directly.
  (let* ((output (getf args :output-file))
	 (fas-output (compile-file-pathname output)))
    (apply #'compile-file file :output-file fas-output args)))
"""
if "conda-forge" not in t:
    assert old in t, "do-compile-ecl block not found"
    t = t.replace(old, new, 1)
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("maxima do-compile-ecl patched")
else:
    print("already patched")
