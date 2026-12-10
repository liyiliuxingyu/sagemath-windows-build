p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\maxima.system"
t = open(p, encoding="latin-1").read()
old_start = "#+ecl\n(defun do-compile-ecl (file &rest args)"
idx = t.find(old_start)
print("idx:", idx)
if idx >= 0:
    # replace whole defun block up to the next "#+ecl\n(defun build-maxima-lib"
    end_marker = "#+ecl\n(defun build-maxima-lib"
    end = t.find(end_marker, idx)
    print("end:", end)
    new = """#+ecl
(defun do-compile-ecl (file &rest args)
  ;; [local native-Windows patch] compile to a plain fasl; :system-p would
  ;; invoke ECL's C compiler driver (which is not usable in this
  ;; MSYS2-free/native context).
  (let* ((output (getf args :output-file))
         (fas-output (compile-file-pathname output))
         (plain-args (loop for (k v) on args by #'cddr
                           unless (eq k :system-p) append (list k v))))
    (apply #'compile-file file :output-file fas-output plain-args)))
"""
    t = t[:idx] + new + t[end:]
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("do-compile-ecl rewritten")
else:
    print("marker not found")
